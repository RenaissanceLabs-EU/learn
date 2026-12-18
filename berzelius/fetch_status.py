#!/usr/bin/env python3
"""Fetch and parse public NSC operational status for Berzelius (Ampere & Hopper).

Public-only & safe by design:
- Reads the public HTML page https://www.nsc.liu.se/systemstatus/ (and its Last-Modified header)
- Optionally performs unauthenticated TCP + SSH-2.0 banner probes on public login nodes (port 22)
- Uses Python standard library only (zero third-party dependencies)
- Requires zero credentials, SSH keys, or cluster queries
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import email.utils
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import socket
import sys
from typing import Any
import urllib.request

NSC_STATUS_URL = "https://www.nsc.liu.se/systemstatus/"
USER_AGENT = "berzelius-status-page/1.1 (+https://learn.renaissancelabs.eu/berzelius/)"

SSH_ENDPOINTS: dict[str, list[str]] = {
    "ampere": [
        "berzelius.nsc.liu.se",
        "berzelius1.nsc.liu.se",
        "berzelius2.nsc.liu.se",
    ],
    "hopper": [
        "berzelius-hopper.nsc.liu.se",
        "berzelius-hopper1.nsc.liu.se",
        "berzelius-hopper2.nsc.liu.se",
        "berzelius-hopper3.nsc.liu.se",
        "berzelius-hopper4.nsc.liu.se",
        "berzelius-hopper5.nsc.liu.se",
        "berzelius-hopper6.nsc.liu.se",
        "berzelius-hopper-thinlinc.nsc.liu.se",
    ],
}

RESOLVED_RE = re.compile(
    r"\b(available\s+again|back\s+online|back\s+to\s+normal|now\s+available|now\s+open|reopened|resolved|restored|normal\s+operation)\b",
    re.IGNORECASE,
)
STILL_AFFECTED_RE = re.compile(
    r"\b(still\s+(closed|down|unavailable|offline|degraded)|remains?\s+(closed|down|unavailable|offline|degraded))\b",
    re.IGNORECASE,
)
DOWN_RE = re.compile(
    r"\b(closed|down|unavailable|outage|offline|inaccessible|stopped|emergency\s+stop)\b",
    re.IGNORECASE,
)
DEGRADED_RE = re.compile(
    r"\b(degraded|issue|issues|problem|problems|slow|limited|restart|reboot|maintenance|disabled|disruption|upgrade)\b",
    re.IGNORECASE,
)
OTHER_ONLY_RE = re.compile(r"\b(sigma|freja|tetralith|arrhenius|bianca|snowy|rackham|pelle)\b", re.IGNORECASE)
TS_HEADING_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[T\s]\d{2}:\d{2})?(?:\s*[-–—].*)?$")


def clean_ws(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()


def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def iso_utc(ts: dt.datetime | None = None) -> str:
    t = ts or now_utc()
    return t.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def extract_article_html(full_html: str) -> str:
    """Isolate the main `<div class="row article">` block to avoid footer duplicates."""
    m = re.search(r'<div\s+class="[^"]*\brow\s+article\b[^"]*">', full_html, re.IGNORECASE)
    if not m:
        return full_html
    start = m.start()
    end_marker = full_html.find('id="customers-area"', start)
    return full_html[start:end_marker] if end_marker != -1 else full_html[start:]


class NSCArticleParser(HTMLParser):
    """Structured parser for NSC's /systemstatus/ article content."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.alerts: list[dict[str, Any]] = []
        self.sections: dict[str, list[str]] = {}

        self._in_alert = False
        self._alert_depth = 0
        self._alert_class = ""
        self._alert_blocks: list[tuple[str, str]] = []

        self._cur_tag: str | None = None
        self._cur_buf: list[str] = []

        self._cur_section: str | None = None
        self._in_h2_section = False
        self._h2_id = ""
        self._h2_buf: list[str] = []

        self._in_li = False
        self._li_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if t == "div":
            cls = attr_map.get("class", "")
            if not self._in_alert and "alert" in cls.split():
                self._in_alert = True
                self._alert_depth = 1
                self._alert_class = cls
                self._alert_blocks = []
                return
            if self._in_alert:
                self._alert_depth += 1
                return

        if self._in_alert:
            if t in ("h2", "h3", "h4", "p", "li"):
                self._cur_tag = t
                self._cur_buf = []
            return

        if t == "h2":
            self._in_h2_section = True
            self._h2_id = attr_map.get("id", "").strip().lower()
            self._h2_buf = []
        elif t == "li" and self._cur_section:
            self._in_li = True
            self._li_buf = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()

        if self._in_alert:
            if t == "div":
                self._alert_depth -= 1
                if self._alert_depth <= 0:
                    self._finalize_alert()
                    self._in_alert = False
                    self._alert_depth = 0
                return
            if self._cur_tag == t:
                txt = clean_ws("".join(self._cur_buf))
                if txt:
                    self._alert_blocks.append((t, txt))
                self._cur_tag = None
                self._cur_buf = []
            return

        if t == "h2" and self._in_h2_section:
            heading = clean_ws("".join(self._h2_buf))
            key = self._h2_id or re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
            self._cur_section = key
            self.sections.setdefault(key, [])
            self._in_h2_section = False
            self._h2_buf = []
        elif t == "li" and self._in_li:
            txt = clean_ws("".join(self._li_buf))
            if txt and self._cur_section:
                self.sections.setdefault(self._cur_section, []).append(txt)
            self._in_li = False
            self._li_buf = []

    def handle_data(self, data: str) -> None:
        if self._in_alert and self._cur_tag:
            self._cur_buf.append(data)
        elif self._in_h2_section:
            self._h2_buf.append(data)
        elif self._in_li:
            self._li_buf.append(data)

    def _finalize_alert(self) -> None:
        blocks = self._alert_blocks
        i = 0
        while i < len(blocks):
            tag, text = blocks[i]
            if tag in ("h2", "h3", "h4"):
                when = ""
                title = text
                if TS_HEADING_RE.match(text):
                    when = text
                    if i + 1 < len(blocks) and blocks[i + 1][0] in ("h2", "h3", "h4"):
                        title = blocks[i + 1][1]
                        i += 1
                    else:
                        title = text
                details: list[str] = []
                while i + 1 < len(blocks) and blocks[i + 1][0] in ("p", "li"):
                    i += 1
                    details.append(blocks[i][1])
                self.alerts.append(
                    {
                        "when": when,
                        "title": title,
                        "details": " ".join(details),
                        "alert_class": self._alert_class,
                    }
                )
            elif tag == "p":
                self.alerts.append(
                    {
                        "when": "",
                        "title": text,
                        "details": "",
                        "alert_class": self._alert_class,
                    }
                )
            i += 1


def is_berzelius_text(text: str) -> bool:
    return "berzelius" in (text or "").lower()


def is_berzelius_or_general_nsc(text: str) -> bool:
    low = (text or "").lower()
    if "berzelius" in low:
        return True
    # Include NSC-wide security updates that don't exclusively name another cluster
    if not OTHER_ONLY_RE.search(low) and any(k in low for k in ("all system", "all cluster", "login- and system", "kernel security")):
        return True
    return False


def affected_partitions(text: str) -> list[str]:
    low = (text or "").lower()
    has_ampere = "ampere" in low
    has_hopper = "hopper" in low
    if has_ampere and not has_hopper:
        return ["ampere"]
    if has_hopper and not has_ampere:
        return ["hopper"]
    return ["ampere", "hopper"]


def classify_severity(title: str, details: str) -> str:
    combined = f"{title} {details}"
    if RESOLVED_RE.search(combined) and not STILL_AFFECTED_RE.search(combined):
        return "operational"
    if DOWN_RE.search(combined):
        return "down"
    if DEGRADED_RE.search(combined):
        return "degraded"
    return "degraded"


def probe_ssh_host(host: str, port: int = 22, timeout_s: float = 4.0) -> dict[str, Any]:
    """Unauthenticated TCP + SSH-2.0 banner check (zero login/auth packets)."""
    try:
        with socket.create_connection((host, port), timeout=timeout_s) as sock:
            sock.settimeout(min(2.5, timeout_s))
            raw = sock.recv(128)
        line = raw.decode("utf-8", errors="replace").splitlines()[0].strip() if raw else ""
        if line.startswith("SSH-"):
            return {"host": host, "reachable": True, "banner": line}
        return {"host": host, "reachable": False, "banner": None, "error": "no SSH banner"}
    except Exception as exc:
        return {"host": host, "reachable": False, "banner": None, "error": type(exc).__name__}


def probe_ssh_partitions(timeout_s: float = 4.0) -> dict[str, Any]:
    """Probe all public Ampere & Hopper login nodes concurrently."""
    all_hosts = [(part, host) for part, hosts in SSH_ENDPOINTS.items() for host in hosts]
    results_by_part: dict[str, list[dict[str, Any]]] = {p: [] for p in SSH_ENDPOINTS}

    with ThreadPoolExecutor(max_workers=len(all_hosts)) as pool:
        futs = [(part, host, pool.submit(probe_ssh_host, host, 22, timeout_s)) for part, host in all_hosts]
        for part, _host, fut in futs:
            results_by_part[part].append(fut.result())

    summary: dict[str, Any] = {
        "enabled": True,
        "method": "Unauthenticated TCP + SSH-2.0 banner check on port 22 (zero credentials or login attempts).",
        "caveat": "Confirms login hosts and sshd are reachable; cannot detect /etc/nologin or paused Slurm.",
    }
    for part, nodes in results_by_part.items():
        reachable = sum(1 for n in nodes if n["reachable"])
        total = len(nodes)
        if reachable == total:
            p_status = "up"
        elif reachable > 0:
            p_status = "partial"
        else:
            p_status = "down"
        summary[part] = {
            "reachable": reachable,
            "total": total,
            "status": p_status,
            "nodes": nodes,
        }
    return summary


def combine_partition_status(nsc_status: str, probe_status: str | None) -> str:
    """Combine official NSC notice status with live SSH probe reachability."""
    if not probe_status:
        return nsc_status
    if nsc_status == "down":
        # NSC still lists a closure, but login nodes are answering on SSH -> amber/degraded
        return "degraded" if probe_status in ("up", "partial") else "down"
    if nsc_status == "degraded":
        return "down" if probe_status == "down" else "degraded"
    # nsc_status == "operational"
    if probe_status == "up":
        return "operational"
    if probe_status == "partial":
        return "degraded"
    return "down"


def parse_nsc_status(
    html: str,
    nsc_last_modified: str | None = None,
    ssh_probes: dict[str, Any] | None = None,
) -> dict[str, Any]:
    article = extract_article_html(html)
    parser = NSCArticleParser()
    parser.feed(article)

    berzelius_alerts: list[dict[str, Any]] = []
    recovery_notices: list[dict[str, Any]] = []
    other_nsc_alerts: list[dict[str, Any]] = []
    for a in parser.alerts:
        combined = f"{a['when']} {a['title']} {a['details']}"
        if is_berzelius_text(combined):
            sev = classify_severity(a["title"], a["details"])
            entry = {
                "when": a["when"],
                "title": a["title"],
                "details": a["details"],
                "severity": sev,
                "partitions": affected_partitions(combined),
            }
            if sev == "operational":
                recovery_notices.append(entry)
            else:
                berzelius_alerts.append(entry)
        else:
            other_nsc_alerts.append({"when": a["when"], "title": a["title"], "details": a["details"]})

    ongoing_berzelius = [x for x in parser.sections.get("ongoing", []) if is_berzelius_text(x)]
    planned_all = parser.sections.get("future-planned-maintenance", [])
    planned_berzelius = [x for x in planned_all if is_berzelius_text(x)]

    resolved_all = parser.sections.get("recently-resolved-problems-and-planned-maintenance", [])
    resolved_berzelius = [x for x in resolved_all if is_berzelius_or_general_nsc(x)]
    # Show newest first
    resolved_berzelius = list(reversed(resolved_berzelius))

    # Determine official NSC status per partition
    nsc_part_status = {"ampere": "operational", "hopper": "operational"}
    rank = {"operational": 0, "degraded": 1, "down": 2}
    for alert in berzelius_alerts:
        sev = alert["severity"]
        for p in alert["partitions"]:
            if rank[sev] > rank[nsc_part_status[p]]:
                nsc_part_status[p] = sev

    for note in ongoing_berzelius:
        sev = classify_severity(note, "")
        for p in affected_partitions(note):
            if rank[sev] > rank[nsc_part_status[p]]:
                nsc_part_status[p] = sev

    nsc_overall = "operational"
    for p_st in nsc_part_status.values():
        if rank[p_st] > rank[nsc_overall]:
            nsc_overall = p_st

    # Combine with live SSH probes when enabled
    probes_enabled = bool(ssh_probes and ssh_probes.get("enabled"))
    part_status: dict[str, str] = {}
    for p in ("ampere", "hopper"):
        p_probe = (ssh_probes or {}).get(p, {}).get("status") if probes_enabled else None
        part_status[p] = combine_partition_status(nsc_part_status[p], p_probe)

    overall = "operational"
    for p_st in part_status.values():
        if rank[p_st] > rank[overall]:
            overall = p_st

    amp_probe = (ssh_probes or {}).get("ampere") if probes_enabled else None
    hop_probe = (ssh_probes or {}).get("hopper") if probes_enabled else None
    amp_up = bool(amp_probe and amp_probe.get("reachable", 0) > 0)
    hop_up = bool(hop_probe and hop_probe.get("reachable", 0) > 0)

    status_note = ""
    if probes_enabled and nsc_overall == "down" and (amp_up or hop_up):
        headline = "Login nodes reachable · NSC closure notice unresolved"
        mod_hint = f" (last updated {nsc_last_modified[:16].replace('T', ' ')} UTC)" if nsc_last_modified else ""
        status_note = (
            f"Live SSH banner probes succeeded on Ampere ({amp_probe['reachable']}/{amp_probe['total']}) "
            f"and Hopper ({hop_probe['reachable']}/{hop_probe['total']}), though nsc.liu.se/systemstatus "
            f"still lists a closure alert{mod_hint}."
        )
    elif probes_enabled and nsc_overall == "operational" and overall == "down":
        headline = "Berzelius login nodes unreachable"
        status_note = (
            f"No active outage is listed on nsc.liu.se/systemstatus, but SSH login probes failed "
            f"(Ampere {amp_probe['reachable']}/{amp_probe['total']}, Hopper {hop_probe['reachable']}/{hop_probe['total']})."
        )
    elif probes_enabled and nsc_overall == "operational" and overall == "degraded":
        headline = "Some Berzelius login nodes unreachable"
        status_note = (
            f"No active outage is listed on nsc.liu.se/systemstatus, but only Ampere "
            f"{amp_probe['reachable']}/{amp_probe['total']} and Hopper {hop_probe['reachable']}/{hop_probe['total']} "
            f"login nodes responded on SSH."
        )
    elif overall == "down":
        headline = berzelius_alerts[0]["title"] if berzelius_alerts else "Berzelius unavailable"
    elif overall == "degraded":
        headline = berzelius_alerts[0]["title"] if berzelius_alerts else "Ongoing Berzelius notice"
    else:
        headline = "All Berzelius systems operational"
        if recovery_notices and recovery_notices[0].get("details"):
            status_note = recovery_notices[0]["details"]
            if probes_enabled and amp_probe and hop_probe:
                status_note += f" All login nodes responding on SSH (Ampere {amp_probe['reachable']}/{amp_probe['total']}, Hopper {hop_probe['reachable']}/{hop_probe['total']})."
        elif probes_enabled and amp_probe and hop_probe:
            status_note = (
                f"No active outages on nsc.liu.se/systemstatus. All login nodes responding on SSH "
                f"(Ampere {amp_probe['reachable']}/{amp_probe['total']}, Hopper {hop_probe['reachable']}/{hop_probe['total']})."
            )

    def _part_entry(key: str, label: str) -> dict[str, Any]:
        entry: dict[str, Any] = {
            "label": label,
            "status": part_status[key],
            "nsc_status": nsc_part_status[key],
        }
        if probes_enabled and ssh_probes and key in ssh_probes:
            entry["ssh_reachable"] = ssh_probes[key]["reachable"]
            entry["ssh_total"] = ssh_probes[key]["total"]
            entry["ssh_status"] = ssh_probes[key]["status"]
        return entry

    return {
        "cluster": "Berzelius",
        "provider": "NSC / NAISS",
        "source_url": NSC_STATUS_URL,
        "mode": "public-only",
        "status": overall,
        "nsc_status": nsc_overall,
        "nsc_last_modified": nsc_last_modified,
        "headline": headline,
        "status_note": status_note,
        "partitions": {
            "ampere": _part_entry("ampere", "Berzelius Ampere (A100)"),
            "hopper": _part_entry("hopper", "Berzelius Hopper (H100)"),
        },
        "ssh_probes": ssh_probes or {"enabled": False},
        "busyness": {
            "available": False,
            "reason": (
                "NSC does not publish public GPU utilization or Slurm queue metrics for Berzelius. "
                "For safety and privacy, this page uses zero SSH keys or private cluster queries."
            ),
        },
        "active_alerts": berzelius_alerts,
        "recovery_notices": recovery_notices,
        "ongoing_notes": ongoing_berzelius,
        "planned_maintenance": planned_berzelius,
        "recent_resolved": resolved_berzelius[:12],
        "other_nsc_alerts_count": len(other_nsc_alerts),
    }


def fetch_html(url: str = NSC_STATUS_URL, timeout_s: float = 20.0) -> tuple[str, str | None]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        raw_lm = resp.headers.get("Last-Modified")
        lm_iso: str | None = None
        if raw_lm:
            try:
                lm_dt = email.utils.parsedate_to_datetime(raw_lm).astimezone(dt.timezone.utc)
                lm_iso = iso_utc(lm_dt)
            except Exception:
                lm_iso = None
        return resp.read().decode("utf-8", errors="replace"), lm_iso


def semantic_fingerprint(payload: dict[str, Any]) -> dict[str, Any]:
    """Return all fields except volatile timestamps/history for change detection."""
    return {k: v for k, v in payload.items() if k not in ("checked_at", "last_changed_at", "history")}


def parse_iso(ts: str) -> dt.datetime | None:
    if not ts:
        return None
    try:
        return dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description="Fetch public NSC Berzelius operational status into JSON.")
    ap.add_argument("--output", type=Path, default=Path("berzelius/status.json"))
    ap.add_argument("--input-html", type=Path, default=None, help="Optional local HTML file for offline parsing/testing.")
    ap.add_argument("--skip-probes", action="store_true", help="Skip live unauthenticated SSH port-22 probes.")
    ap.add_argument("--probe-timeout", type=float, default=4.0, help="Per-host TCP/SSH probe timeout in seconds.")
    ap.add_argument(
        "--heartbeat-hours",
        type=float,
        default=6.0,
        help="Skip rewriting unchanged JSON if last checked_at is newer than this many hours (0 = always write).",
    )
    args = ap.parse_args()

    now = now_utc()
    now_str = iso_utc(now)

    existing: dict[str, Any] = {}
    if args.output.exists():
        try:
            existing = json.loads(args.output.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    if args.input_html is not None:
        html = args.input_html.read_text(encoding="utf-8", errors="replace")
        nsc_last_modified = None
        ssh_probes = {"enabled": False}
    else:
        html, nsc_last_modified = fetch_html(NSC_STATUS_URL)
        ssh_probes = {"enabled": False} if args.skip_probes else probe_ssh_partitions(timeout_s=args.probe_timeout)

    parsed = parse_nsc_status(html, nsc_last_modified=nsc_last_modified, ssh_probes=ssh_probes)

    changed = semantic_fingerprint(parsed) != semantic_fingerprint(existing) if existing else True
    prev_checked = parse_iso(str(existing.get("checked_at", "")))
    heartbeat_due = (
        args.heartbeat_hours <= 0
        or prev_checked is None
        or (now - prev_checked).total_seconds() >= args.heartbeat_hours * 3600.0
    )

    if not changed and not heartbeat_due:
        print(f"[berzelius] Unchanged ({parsed['status']}); heartbeat not due yet — skipping write.")
        return 0

    history: list[dict[str, str]] = list(existing.get("history") or [])
    if not history or history[0].get("status") != parsed["status"] or history[0].get("headline") != parsed["headline"]:
        history.insert(0, {"at": now_str, "status": parsed["status"], "headline": parsed["headline"]})
        history = history[:30]

    parsed["checked_at"] = now_str
    parsed["last_changed_at"] = now_str if changed or not existing.get("last_changed_at") else existing["last_changed_at"]
    parsed["history"] = history

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(parsed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[berzelius] Wrote {args.output} (status={parsed['status']}, changed={changed})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
