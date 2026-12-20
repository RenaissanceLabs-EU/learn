// The catalogue only carries source names. Load reviewed results with the selected brief.
const measurements = JSON.parse(document.querySelector('#evidence-index').textContent)
const evidenceCache = new Map()
const evidenceVersion = new URL(document.currentScript.src).search

async function loadEvidence(batch){
  if(!evidenceCache.has(batch)){
    if(evidenceCache.size>=6)evidenceCache.delete(evidenceCache.keys().next().value)
    evidenceCache.set(batch,fetch('briefs/evidence-'+batch+'.json'+evidenceVersion).then(r=>{
      if(!r.ok)throw Error('Missing evidence')
      return r.json()
    }).catch(error=>{evidenceCache.delete(batch);throw error}))
  }
  return evidenceCache.get(batch)
}

function showResults(parent,q,batch){
  const block=html(parent,'section','study')
  const tabs=html(block,'div','studyTabs')
  const measured=html(tabs,'button','','Reported results')
  const example=html(tabs,'button','','Practice exercise')
  const panel=html(block,'div','')
  const practice=html(block,'div','')
  function view(show){
    measured.setAttribute('aria-pressed',show)
    example.setAttribute('aria-pressed',!show)
    panel.hidden=!show
    practice.hidden=show
    if(!show&&!practice.firstChild)experiment(practice,q)
  }
  measured.onclick=()=>view(true)
  example.onclick=()=>view(false)
  view(true)
  async function populate(){
    panel.textContent='Loading reported results…'
    try{
      const items=(await loadEvidence(batch))[q.id]
      if(!block.isConnected)return
      panel.replaceChildren()
      const fig=html(panel,'figure','experiment observed')
      const pick=html(fig,'div','pick')
      const src=html(pick,'select','')
      src.setAttribute('aria-label','Study or run')
      items.forEach((s,i)=>src.add(new Option(s.source+(s.related?' · Related':''),i)))
      if(items.length===1){src.hidden=true;html(pick,'strong','',items[0].source)}
      const body=html(fig,'div','')
      src.onchange=()=>renderStudy(body,items[+src.value])
      src.onchange()
    }catch{
      panel.replaceChildren()
      html(panel,'button','copy','Unable to load reported results. Retry').onclick=populate
    }
  }
  populate()
}

function renderStudy(parent,study){
  parent.replaceChildren()
  if(study.related)html(parent,'strong','scopeNote','Related evidence · covers part of this question')
  html(parent,'p','method',study.design)
  const select=html(parent,'select','metricPick')
  select.setAttribute('aria-label','Measure or condition')
  study.charts.forEach((chart,i)=>select.add(new Option(chart.metric,i)))
  if(study.charts.length===1){select.hidden=true;html(parent,'b','measureName',study.charts[0].metric)}
  const chart=html(parent,'div','reportedChart')
  html(parent,'figcaption','',study.limit)
  const links=html(parent,'div','studyLinks')
  html(links,'a','',study.url.endsWith('.py')?'Experiment code ↗':'View source ↗').href=study.url
  if(study.raw)html(links,'a','','Source data ↗').href=study.raw
  const csv=html(links,'a','','Download CSV ↓')
  select.onchange=()=>{
    const item=study.charts[+select.value]
    chart.replaceChildren()
    if(item.steps)plotSteps(chart,item)
    else plotBars(chart,item)
    const rows=[['Source','URL','Measure','Condition','Value','Unit','Reported CI low','Reported CI high','Standard error','Setup','Limitations','Scope'],...item.labels.map((x,i)=>
      [study.source,new URL(item.files?.[i]||study.url,location.origin).href,item.metric,x,item.values[i],item.unit,...(item.intervals?.[i]||['','']),item.se?.[i]??'',study.design,study.limit,study.related?'Related evidence':'Reported results'])]
    csv.href='data:text/csv;charset=utf-8,'+encodeURIComponent(rows.map(row=>row.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n'))
    csv.download=selected+'-'+study.source.toLowerCase().replace(/[^a-z0-9]+/g,'-')+'-'+select.value+'.csv'
  }
  select.onchange()
}

function plotBars(parent,{labels,values,unit,intervals,se}){
  const max=unit==='%'?100:(Math.max(...values)||1)
  const buttons=labels.map((name,i)=>{
    const row=html(parent,'button','dataBar')
    html(row,'span','',name)
    const track=html(row,'span','trackBar')
    html(track,'i','').style.width=values[i]*100/max+'%'
    html(row,'strong','',values[i]+unit)
    row.onclick=()=>compare(i)
    return row
  })
  const note=html(parent,'div','compare')
  note.setAttribute('aria-live','polite')
  function compare(i){
    const j=i===0?1:0
    buttons.forEach((b,k)=>b.setAttribute('aria-pressed',k===i))
    const delta=+(values[i]-values[j]).toFixed(5)
    const interval=intervals?'Reported interval '+intervals[i].join('–')+unit+' for '+labels[i]+'. ':se?'Standard error for '+labels[i]+' is '+se[i]+' points. ':''
    note.textContent=interval+labels[i]+' vs '+labels[j]+'  ·  '+(delta>0?'+':'')+delta+(unit==='%'?' percentage points':'')+'  ·  Select a row to compare.'
  }
  compare(values.length-1)
}

function plotSteps(parent,{labels,values,unit,files}){
  const svg=draw(parent,'svg',{viewBox:'0 0 480 148',role:'img','aria-label':'Recorded values by training step. Use the slider to inspect each observation.'})
  const min=Math.min(...values),max=Math.max(...values)
  const x=i=>58+396*(labels[i]-labels[0])/(labels.at(-1)-labels[0])
  const y=v=>115-98*(v-min)/(max-min||1)
  for(const v of [min,max]){
    draw(svg,'path',{d:'M55 '+y(v)+'H465',stroke:'#d6cdb9'})
    draw(svg,'text',{x:0,y:y(v)+4}).textContent=v+unit
  }
  for(const i of [0,labels.length-1])draw(svg,'text',{x:x(i),y:139,'text-anchor':'middle'}).textContent=labels[i]
  draw(svg,'polyline',{points:values.map((v,i)=>[x(i),y(v)].join(',')).join(' '),fill:'none',stroke:'#234762','stroke-width':2})
  values.forEach((v,i)=>draw(svg,'circle',{cx:x(i),cy:y(v),r:values.length>30?1.8:4,fill:'#234762'}))
  const marker=draw(svg,'circle',{r:6,fill:'#a1681c',stroke:'#fff','stroke-width':2})
  const label=html(parent,'label','stepControl')
  const output=html(label,'output','')
  const slider=html(label,'input','')
  Object.assign(slider,{type:'range',min:0,max:values.length-1,value:values.length-1})
  slider.setAttribute('aria-label','Recorded training step')
  const log=files&&html(html(parent,'div','studyLinks'),'a','','View checkpoint log ↗')
  slider.oninput=()=>{
    const i=+slider.value
    if(log)log.href=files[i]
    marker.setAttribute('cx',x(i));marker.setAttribute('cy',y(values[i]))
    output.textContent='Step '+labels[i]+'  ·  '+values[i]+unit+'   ('+(i+1)+' of '+values.length+' observations)'
    slider.setAttribute('aria-valuetext',output.textContent)
  }
  slider.oninput()
}
