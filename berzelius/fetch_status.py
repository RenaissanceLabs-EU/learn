#!/usr/bin/env python3
"""Fetch and parse public NSC operational status for Berzelius (Ampere & Hopper).

Public-only & safe by design:
- Reads only the public HTML page https://www.nsc.liu.se/systemstatus/
- Uses Python standard library only (zero third-party dependencies)
- Requires zero credentials, SSH keys, or cluster queries
"""
from __future__ import annotations

import argparse
import datetime as dt
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from typing import Any
import urllib.request

NSC_STATUS_URL = "https://www.nsc.liu.se/systemstatus/"
USER_AGENT = "berzelius-status-page/1.0 (+https://learn.renaissancelabs.eu/berzelius/)"

DOWN_RE = re.compile(
    r"\b(closed|down|unavailable|outage|offline|inaccessible|stopped|emergency\s+stop)\b",
    re.IGNORECASE,
)
DEGRADED_RE = re.compile(
    r"\b(degraded|issue|issues|problem|problems|slow|limited|restart|reboot|maintenance|disabled|disruption|upgrade)\b",
    re.IGNORECASE,
)
OTHER_ONLY_RE = re.compile(r"\b(sigma|freja|tetralith|arrhenius|bianca|snowy|rackham|pelle)\b", re.IGNORECASE)
TS_HEADING_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[T\s]\d{2}:\d{2})?\s*[-–—]")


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
    if DOWN_RE.search(combined):
        return "down"
    if DEGRADED_RE.search(combined):
        return "degraded"
    return "degraded"


def parse_nsc_status(html: str) -> dict[str, Any]:
    article = extract_article_html(html)
    parser = NSCArticleParser()
    parser.feed(article)

    berzelius_alerts: list[dict[str, Any]] = []
    other_nsc_alerts: list[dict[str, Any]] = []
    for a in parser.alerts:
        combined = f"{a['when']} {a['title']} {a['details']}"
        if is_berzelius_text(combined):
            berzelius_alerts.append(
                {
                    "when": a["when"],
                    "title": a["title"],
                    "details": a["details"],
                    "severity": classify_severity(a["title"], a["details"]),
                    "partitions": affected_partitions(combined),
                }
            )
        else:
            other_nsc_alerts.append({"when": a["when"], "title": a["title"], "details": a["details"]})

    ongoing_berzelius = [x for x in parser.sections.get("ongoing", []) if is_berzelius_text(x)]
    planned_all = parser.sections.get("future-planned-maintenance", [])
    planned_berzelius = [x for x in planned_all if is_berzelius_text(x)]

    resolved_all = parser.sections.get("recently-resolved-problems-and-planned-maintenance", [])
    resolved_berzelius = [x for x in resolved_all if is_berzelius_or_general_nsc(x)]
    # Show newest first
    resolved_berzelius = list(reversed(resolved_berzelius))

    # Determine overall + per-partition status
    part_status = {"ampere": "operational", "hopper": "operational"}
    rank = {"operational": 0, "degraded": 1, "down": 2}
    for alert in berzelius_alerts:
        sev = alert["severity"]
        for p in alert["partitions"]:
            if rank[sev] > rank[part_status[p]]:
                part_status[p] = sev

    for note in ongoing_berzelius:
        sev = classify_severity(note, "")
        for p in affected_partitions(note):
            if rank[sev] > rank[part_status[p]]:
                part_status[p] = sev

    overall = "operational"
    for p_st in part_status.values():
        if rank[p_st] > rank[overall]:
            overall = p_st

    if overall == "down":
        headline = berzelius_alerts[0]["title"] if berzelius_alerts else "Berzelius unavailable"
    elif overall == "degraded":
        headline = berzelius_alerts[0]["title"] if berzelius_alerts else "Ongoing Berzelius notice"
    else:
        headline = "No active Berzelius outages reported by NSC"

    return {
        "cluster": "Berzelius",
        "provider": "NSC / NAISS",
        "source_url": NSC_STATUS_URL,
        "mode": "public-only",
        "status": overall,
        "headline": headline,
        "partitions": {
            "ampere": {"label": "Berzelius Ampere (A100)", "status": part_status["ampere"]},
            "hopper": {"label": "Berzelius Hopper (H100)", "status": part_status["hopper"]},
        },
        "busyness": {
            "available": False,
            "reason": (
                "NSC does not publish public GPU utilization or Slurm queue metrics for Berzelius. "
                "For safety and privacy, this page uses zero SSH keys or private cluster queries."
            ),
        },
        "active_alerts": berzelius_alerts,
        "ongoing_notes": ongoing_berzelius,
        "planned_maintenance": planned_berzelius,
        "recent_resolved": resolved_berzelius[:12],
        "other_nsc_alerts_count": len(other_nsc_alerts),
    }


def fetch_html(url: str = NSC_STATUS_URL, timeout_s: float = 20.0) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        return resp.read().decode("utf-8", errors="replace")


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
    else:
        html = fetch_html(NSC_STATUS_URL)

    parsed = parse_nsc_status(html)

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
