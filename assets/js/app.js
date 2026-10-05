
(function(){
  const DATA = JSON.parse(document.getElementById('curriculum-data').textContent);
  const CONCEPTS = JSON.parse(document.getElementById('concepts-data').textContent);
  const LS='sapient-edge-atlas-v2';
  const state={track:'shared', query:'', mode:'track', progress:load(), quiz:{}};
  const HERO = {
    shared: "<svg class=\"svg-hero\" viewBox=\"0 0 480 180\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Track illustration\">\n  <defs>\n    <linearGradient id=\"gshared\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop stop-color=\"#5eb0ff\"/><stop offset=\"1\" stop-color=\"#a78bfa\"/></linearGradient>\n    <filter id=\"glowshared\"><feGaussianBlur stdDeviation=\"2.5\" result=\"b\"/><feMerge><feMergeNode in=\"b\"/><feMergeNode in=\"SourceGraphic\"/></feMerge></filter>\n  </defs>\n  <rect width=\"480\" height=\"180\" fill=\"transparent\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"46\" fill=\"none\" stroke=\"url(#gshared)\" stroke-width=\"3\" opacity=\".9\" filter=\"url(#glowshared)\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"22\" fill=\"url(#gshared)\" opacity=\".35\"/>\n  <path d=\"M160 110 C210 40, 270 40, 320 110 S430 160, 460 90\" fill=\"none\" stroke=\"url(#gshared)\" stroke-width=\"3\" opacity=\".85\"/>\n  <g fill=\"#5eb0ff\">\n    <circle cx=\"200\" cy=\"70\" r=\"5\"/><circle cx=\"260\" cy=\"58\" r=\"4\"/><circle cx=\"330\" cy=\"95\" r=\"6\"/><circle cx=\"400\" cy=\"120\" r=\"4\"/>\n  </g>\n  <g stroke=\"#a78bfa\" stroke-width=\"2\" opacity=\".7\">\n    <path d=\"M200 70 L260 58 L330 95 L400 120\"/>\n  </g>\n  <text x=\"160\" y=\"150\" fill=\"#8b9cb3\" font-size=\"12\" font-family=\"Inter,sans-serif\">Sapient Edge \u00b7 learn by building</text>\n</svg>",
    architect: "<svg class=\"svg-hero\" viewBox=\"0 0 480 180\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Track illustration\">\n  <defs>\n    <linearGradient id=\"garchitect\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop stop-color=\"#5eb0ff\"/><stop offset=\"1\" stop-color=\"#38bdf8\"/></linearGradient>\n    <filter id=\"glowarchitect\"><feGaussianBlur stdDeviation=\"2.5\" result=\"b\"/><feMerge><feMergeNode in=\"b\"/><feMergeNode in=\"SourceGraphic\"/></feMerge></filter>\n  </defs>\n  <rect width=\"480\" height=\"180\" fill=\"transparent\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"46\" fill=\"none\" stroke=\"url(#garchitect)\" stroke-width=\"3\" opacity=\".9\" filter=\"url(#glowarchitect)\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"22\" fill=\"url(#garchitect)\" opacity=\".35\"/>\n  <path d=\"M160 110 C210 40, 270 40, 320 110 S430 160, 460 90\" fill=\"none\" stroke=\"url(#garchitect)\" stroke-width=\"3\" opacity=\".85\"/>\n  <g fill=\"#5eb0ff\">\n    <circle cx=\"200\" cy=\"70\" r=\"5\"/><circle cx=\"260\" cy=\"58\" r=\"4\"/><circle cx=\"330\" cy=\"95\" r=\"6\"/><circle cx=\"400\" cy=\"120\" r=\"4\"/>\n  </g>\n  <g stroke=\"#38bdf8\" stroke-width=\"2\" opacity=\".7\">\n    <path d=\"M200 70 L260 58 L330 95 L400 120\"/>\n  </g>\n  <text x=\"160\" y=\"150\" fill=\"#8b9cb3\" font-size=\"12\" font-family=\"Inter,sans-serif\">Sapient Edge \u00b7 learn by building</text>\n</svg>",
    engineer: "<svg class=\"svg-hero\" viewBox=\"0 0 480 180\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Track illustration\">\n  <defs>\n    <linearGradient id=\"gengineer\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop stop-color=\"#34d399\"/><stop offset=\"1\" stop-color=\"#5eb0ff\"/></linearGradient>\n    <filter id=\"glowengineer\"><feGaussianBlur stdDeviation=\"2.5\" result=\"b\"/><feMerge><feMergeNode in=\"b\"/><feMergeNode in=\"SourceGraphic\"/></feMerge></filter>\n  </defs>\n  <rect width=\"480\" height=\"180\" fill=\"transparent\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"46\" fill=\"none\" stroke=\"url(#gengineer)\" stroke-width=\"3\" opacity=\".9\" filter=\"url(#glowengineer)\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"22\" fill=\"url(#gengineer)\" opacity=\".35\"/>\n  <path d=\"M160 110 C210 40, 270 40, 320 110 S430 160, 460 90\" fill=\"none\" stroke=\"url(#gengineer)\" stroke-width=\"3\" opacity=\".85\"/>\n  <g fill=\"#34d399\">\n    <circle cx=\"200\" cy=\"70\" r=\"5\"/><circle cx=\"260\" cy=\"58\" r=\"4\"/><circle cx=\"330\" cy=\"95\" r=\"6\"/><circle cx=\"400\" cy=\"120\" r=\"4\"/>\n  </g>\n  <g stroke=\"#5eb0ff\" stroke-width=\"2\" opacity=\".7\">\n    <path d=\"M200 70 L260 58 L330 95 L400 120\"/>\n  </g>\n  <text x=\"160\" y=\"150\" fill=\"#8b9cb3\" font-size=\"12\" font-family=\"Inter,sans-serif\">Sapient Edge \u00b7 learn by building</text>\n</svg>",
    inference: "<svg class=\"svg-hero\" viewBox=\"0 0 480 180\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Track illustration\">\n  <defs>\n    <linearGradient id=\"ginference\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop stop-color=\"#fbbf24\"/><stop offset=\"1\" stop-color=\"#fb7185\"/></linearGradient>\n    <filter id=\"glowinference\"><feGaussianBlur stdDeviation=\"2.5\" result=\"b\"/><feMerge><feMergeNode in=\"b\"/><feMergeNode in=\"SourceGraphic\"/></feMerge></filter>\n  </defs>\n  <rect width=\"480\" height=\"180\" fill=\"transparent\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"46\" fill=\"none\" stroke=\"url(#ginference)\" stroke-width=\"3\" opacity=\".9\" filter=\"url(#glowinference)\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"22\" fill=\"url(#ginference)\" opacity=\".35\"/>\n  <path d=\"M160 110 C210 40, 270 40, 320 110 S430 160, 460 90\" fill=\"none\" stroke=\"url(#ginference)\" stroke-width=\"3\" opacity=\".85\"/>\n  <g fill=\"#fbbf24\">\n    <circle cx=\"200\" cy=\"70\" r=\"5\"/><circle cx=\"260\" cy=\"58\" r=\"4\"/><circle cx=\"330\" cy=\"95\" r=\"6\"/><circle cx=\"400\" cy=\"120\" r=\"4\"/>\n  </g>\n  <g stroke=\"#fb7185\" stroke-width=\"2\" opacity=\".7\">\n    <path d=\"M200 70 L260 58 L330 95 L400 120\"/>\n  </g>\n  <text x=\"160\" y=\"150\" fill=\"#8b9cb3\" font-size=\"12\" font-family=\"Inter,sans-serif\">Sapient Edge \u00b7 learn by building</text>\n</svg>",
    infra: "<svg class=\"svg-hero\" viewBox=\"0 0 480 180\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Track illustration\">\n  <defs>\n    <linearGradient id=\"ginfra\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop stop-color=\"#fb7185\"/><stop offset=\"1\" stop-color=\"#a78bfa\"/></linearGradient>\n    <filter id=\"glowinfra\"><feGaussianBlur stdDeviation=\"2.5\" result=\"b\"/><feMerge><feMergeNode in=\"b\"/><feMergeNode in=\"SourceGraphic\"/></feMerge></filter>\n  </defs>\n  <rect width=\"480\" height=\"180\" fill=\"transparent\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"46\" fill=\"none\" stroke=\"url(#ginfra)\" stroke-width=\"3\" opacity=\".9\" filter=\"url(#glowinfra)\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"22\" fill=\"url(#ginfra)\" opacity=\".35\"/>\n  <path d=\"M160 110 C210 40, 270 40, 320 110 S430 160, 460 90\" fill=\"none\" stroke=\"url(#ginfra)\" stroke-width=\"3\" opacity=\".85\"/>\n  <g fill=\"#fb7185\">\n    <circle cx=\"200\" cy=\"70\" r=\"5\"/><circle cx=\"260\" cy=\"58\" r=\"4\"/><circle cx=\"330\" cy=\"95\" r=\"6\"/><circle cx=\"400\" cy=\"120\" r=\"4\"/>\n  </g>\n  <g stroke=\"#a78bfa\" stroke-width=\"2\" opacity=\".7\">\n    <path d=\"M200 70 L260 58 L330 95 L400 120\"/>\n  </g>\n  <text x=\"160\" y=\"150\" fill=\"#8b9cb3\" font-size=\"12\" font-family=\"Inter,sans-serif\">Sapient Edge \u00b7 learn by building</text>\n</svg>",
    agentic: "<svg class=\"svg-hero\" viewBox=\"0 0 480 180\" xmlns=\"http://www.w3.org/2000/svg\" role=\"img\" aria-label=\"Track illustration\">\n  <defs>\n    <linearGradient id=\"gagentic\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop stop-color=\"#a78bfa\"/><stop offset=\"1\" stop-color=\"#34d399\"/></linearGradient>\n    <filter id=\"glowagentic\"><feGaussianBlur stdDeviation=\"2.5\" result=\"b\"/><feMerge><feMergeNode in=\"b\"/><feMergeNode in=\"SourceGraphic\"/></feMerge></filter>\n  </defs>\n  <rect width=\"480\" height=\"180\" fill=\"transparent\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"46\" fill=\"none\" stroke=\"url(#gagentic)\" stroke-width=\"3\" opacity=\".9\" filter=\"url(#glowagentic)\"/>\n  <circle cx=\"90\" cy=\"90\" r=\"22\" fill=\"url(#gagentic)\" opacity=\".35\"/>\n  <path d=\"M160 110 C210 40, 270 40, 320 110 S430 160, 460 90\" fill=\"none\" stroke=\"url(#gagentic)\" stroke-width=\"3\" opacity=\".85\"/>\n  <g fill=\"#a78bfa\">\n    <circle cx=\"200\" cy=\"70\" r=\"5\"/><circle cx=\"260\" cy=\"58\" r=\"4\"/><circle cx=\"330\" cy=\"95\" r=\"6\"/><circle cx=\"400\" cy=\"120\" r=\"4\"/>\n  </g>\n  <g stroke=\"#34d399\" stroke-width=\"2\" opacity=\".7\">\n    <path d=\"M200 70 L260 58 L330 95 L400 120\"/>\n  </g>\n  <text x=\"160\" y=\"150\" fill=\"#8b9cb3\" font-size=\"12\" font-family=\"Inter,sans-serif\">Sapient Edge \u00b7 learn by building</text>\n</svg>",
  };
  const ICONS={shared:'◎',architect:'✦',engineer:'⚒',inference:'⚡',infra:'▣',agentic:'✶'};

  function load(){try{return JSON.parse(localStorage.getItem(LS)||'{"done":{},"xp":0,"streak":0,"last":null}');}catch(e){return {done:{},xp:0,streak:0,last:null};}}
  function save(){localStorage.setItem(LS,JSON.stringify(state.progress));}
  function isDone(id){return !!state.progress.done[id];}
  function setDone(id,v){
    const was=isDone(id);
    if(v) state.progress.done[id]=1; else delete state.progress.done[id];
    if(v && !was){ state.progress.xp=(state.progress.xp||0)+10; bumpStreak(); }
    if(!v && was){ state.progress.xp=Math.max(0,(state.progress.xp||0)-10); }
    save();
  }
  function bumpStreak(){
    const today=new Date().toISOString().slice(0,10);
    if(state.progress.last===today) return;
    const y=new Date(Date.now()-864e5).toISOString().slice(0,10);
    state.progress.streak=(state.progress.last===y)?(state.progress.streak||0)+1:1;
    state.progress.last=today;
  }
  function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
  function highlight(text){
    const q = state.query.trim();
    const e = esc(text);
    if (!q) return e;
    try {
      const safe = q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      return e.replace(new RegExp('(' + safe + ')', 'ig'), '<span class="hit">$1</span>');
    } catch (err) { return e; }
  }
  function allIds(trackId){
    const ids=[];
    if(trackId==='shared'){
      for(const s of DATA.shared_core.subjects) for(const t of s.topics) for(const st of t.subtopics) ids.push(st.id);
      return ids;
    }
    const tr=DATA.tracks.find(t=>t.id===trackId);
    for(const l of tr.levels) for(const s of l.subjects) for(const t of s.topics) for(const st of t.subtopics) ids.push(st.id);
    return ids;
  }
  function stats(trackId){const ids=allIds(trackId); const done=ids.filter(isDone).length; return {done,total:ids.length,pct:ids.length?Math.round(100*done/ids.length):0};}
  function subStats(subject){const ids=subject.topics.flatMap(t=>t.subtopics.map(s=>s.id)); const done=ids.filter(isDone).length; return {done,total:ids.length,pct:ids.length?Math.round(100*done/ids.length):0};}
  function levelStats(level){const ids=level.subjects.flatMap(s=>s.topics.flatMap(t=>t.subtopics.map(x=>x.id))); const done=ids.filter(isDone).length; return {done,total:ids.length,pct:ids.length?Math.round(100*done/ids.length):0};}
  function matches(subject){
    const q=state.query.trim().toLowerCase(); if(!q) return true;
    const blob=[subject.title,subject.why,subject.explainer,subject.project,...(subject.resources||[]).map(r=>r.title+' '+r.url),...subject.topics.flatMap(t=>[t.title,...t.subtopics.map(s=>s.title)])].join('\\n').toLowerCase();
    return blob.includes(q);
  }
  function nextSuggestion(trackId){
    const ids=allIds(trackId);
    for(const id of ids){ if(!isDone(id)){
      // find title
      const walk=(subjects)=>{for(const s of subjects) for(const t of s.topics) for(const st of t.subtopics) if(st.id===id) return s.title+': '+st.title;};
      if(trackId==='shared') return walk(DATA.shared_core.subjects);
      for(const l of DATA.tracks.find(t=>t.id===trackId).levels){const r=walk(l.subjects); if(r) return r;}
    }}
    return 'Track complete — pick another path or review concept cards.';
  }

  const sidebar=document.getElementById('sidebar');
  const content=document.getElementById('content');

  function renderSidebar(){
    const items=[{id:'shared',name:'Shared Core'},...DATA.tracks.map(t=>({id:t.id,name:t.name}))];
    let h=`<div class="brand"><h1>${esc(DATA.meta.title)}</h1><p>${esc(DATA.meta.subtitle)} · ${esc(DATA.meta.as_of)}</p>
      <div class="xp"><div class="row"><span>XP ${(state.progress.xp||0)}</span><span>🔥 streak ${state.progress.streak||0}d</span></div><div class="bar"><i style="width:${Math.min(100,(state.progress.xp||0)/10)}%"></i></div></div></div>
      <div class="nav-label">Tracks</div>`;
    for(const it of items){
      const st=stats(it.id);
      h+=`<button type="button" class="nav-btn ${state.track===it.id&&state.mode==='track'?'active':''}" data-track="${it.id}"><span class="mascot">${ICONS[it.id]||'•'}</span><span style="flex:1;min-width:0"><div>${esc(it.name)}</div><div class="mini"><i style="width:${st.pct}%"></i></div></span><span class="meta">${st.pct}%</span></button>`;
    }
    h+=`<div class="side-actions"><button type="button" id="btnConcepts">Concept cards (${CONCEPTS.length})</button><button type="button" id="exportProg">Export progress</button><button type="button" id="importProg">Import progress</button></div>`;
    sidebar.innerHTML=h;
    sidebar.querySelectorAll('[data-track]').forEach(b=>b.onclick=()=>{state.track=b.dataset.track;state.mode='track';closeMobile();render();});
    document.getElementById('btnConcepts').onclick=()=>{state.mode='concepts';closeMobile();render();};
    document.getElementById('exportProg').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(state.progress,null,2)],{type:'application/json'}));a.download='atlas-progress.json';a.click();};
    document.getElementById('importProg').onclick=()=>{const i=document.createElement('input');i.type='file';i.accept='.json,application/json';i.onchange=async()=>{try{state.progress=JSON.parse(await i.files[0].text());save();render();}catch(e){alert(e.message);}};i.click();};
  }

  function resourcesHtml(resources){
    return `<ul>${(resources||[]).map(r=>`<li><a href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">${highlight(r.title)}</a></li>`).join('')}</ul>`;
  }
  function quizHtml(subject){
    if(!subject.quiz||!subject.quiz.length) return '';
    let h=`<div class="quiz"><h4>Self-check</h4>`;
    subject.quiz.forEach((qz,qi)=>{
      const key=subject.id+':'+qi;
      h+=`<div class="qitem" data-qk="${esc(key)}"><p>${esc(qz.q)}</p>`;
      qz.choices.forEach((c,ci)=>{h+=`<label><input type="radio" name="${esc(key)}" value="${ci}"/> ${esc(c)}</label>`;});
      h+=`<button type="button" data-check="${esc(key)}" data-ans="${qz.answer}" data-why="${esc(qz.why)}">Check</button><div class="qresult"></div></div>`;
    });
    return h+`</div>`;
  }
  function renderSubject(subject, forceOpen){
    if(!matches(subject)) return '';
    const st=subStats(subject); const open=forceOpen||!!state.query;
    let h=`<div class="subject ${open?'open':''}"><button type="button" class="subject-h" data-toggle="subject"><span class="chev">▶</span><span><strong>${highlight(subject.title)}</strong></span><span class="sp">${st.done}/${st.total}</span></button><div class="subject-body">`;
    h+=`<p class="why"><strong>Why it matters:</strong> ${highlight(subject.why)}</p>`;
    if(subject.explainer) h+=`<div class="explainer">${highlight(subject.explainer)}</div>`;
    h+=`<div class="meta-box"><div class="card"><h4>Resources</h4>${resourcesHtml(subject.resources)}</div><div class="card"><h4>Hands-on lab</h4><p>${highlight(subject.project)}</p></div></div>`;
    if(subject.conceptIds&&subject.conceptIds.length){
      h+=`<p style="font-size:.8rem;color:var(--muted)">Deep dives: ${subject.conceptIds.map(id=>`<a href="#" data-jump-concept="${id}">${esc(id)}</a>`).join(' · ')}</p>`;
    }
    for(const topic of subject.topics){
      h+=`<div class="topic ${open?'open':''}"><button type="button" class="topic-h" data-toggle="topic"><span class="chev">▶</span>${highlight(topic.title)}</button><div class="topic-body">`;
      for(const sub of topic.subtopics){
        const done=isDone(sub.id);
        h+=`<div class="sub ${done?'done':''}"><input type="checkbox" id="${esc(sub.id)}" data-sub="${esc(sub.id)}" ${done?'checked':''}/><label for="${esc(sub.id)}">${highlight(sub.title)}</label></div>`;
      }
      h+=`</div></div>`;
    }
    h+=quizHtml(subject);
    return h+`</div></div>`;
  }

  function renderTrack(){
    const force=!!state.query;
    if(state.track==='shared'){
      const sc=DATA.shared_core; const st=stats('shared');
      let h=`<section class="hero"><div class="hero-grid"><div><h2>${esc(sc.title)} <span class="badge">cross-track</span></h2><p class="role">${esc(sc.blurb)}</p><div class="bar"><i style="width:${st.pct}%"></i></div><p style="font-size:.8rem;color:var(--muted);margin:.35rem 0 0">${st.pct}% · ${st.done}/${st.total}</p><div class="next">👉 What to learn next: ${esc(nextSuggestion('shared'))}</div></div><div>${HERO.shared}</div></div></section>`;
      for(const s of sc.subjects) h+=renderSubject(s,force);
      return h;
    }
    const track=DATA.tracks.find(t=>t.id===state.track); const st=stats(track.id);
    let h=`<section class="hero"><div class="hero-grid"><div><h2>${esc(track.name)}</h2><p class="role">${esc(track.role)}</p><div class="bar"><i style="width:${st.pct}%"></i></div><p style="font-size:.8rem;color:var(--muted);margin:.35rem 0 0">${st.pct}% · ${st.done}/${st.total}</p><div class="next">👉 What to learn next: ${esc(nextSuggestion(track.id))}</div></div><div>${HERO[track.id]||''}</div></div></section>`;
    track.levels.forEach((level,li)=>{
      const subjectsHtml=level.subjects.map(s=>renderSubject(s,force)).join('');
      if(state.query && !subjectsHtml.trim()) return;
      const ls=levelStats(level);
      h+=`<div class="level l${li+1} ${force?'open':''}"><button type="button" class="level-h" data-toggle="level"><span class="chev">▶</span><span class="lvl-badge">${esc(level.name)}</span><span style="font-weight:650">${esc(level.name)}</span><span style="margin-left:auto;font-size:.75rem;color:var(--muted)">${ls.done}/${ls.total}</span></button><div class="level-body">${subjectsHtml}</div></div>`;
    });
    return h;
  }

  function renderConcepts(){
    let list=CONCEPTS;
    const q=state.query.trim().toLowerCase();
    if(q) list=list.filter(c=>(c.title+' '+c.summary+' '+c.body).toLowerCase().includes(q));
    let h=`<section class="hero"><h2>Concept cards <span class="badge">${list.length}</span></h2><p class="role">Deeper explainers with diagrams and worked examples. Mermaid renders when the CDN is available; otherwise the diagram source is shown.</p></section><div class="concepts">`;
    for(const c of list){
      h+=`<div class="concept open" id="concept-${esc(c.id)}"><button type="button" class="concept-h" data-toggle="concept"><span class="chev">▶</span>${esc(c.title)}</button><div class="concept-body"><p style="color:var(--muted);font-size:.88rem">${esc(c.summary)}</p><div class="body">${esc(c.body)}</div><div class="mermaid-wrap"><pre class="mermaid">${esc(c.mermaid)}</pre><pre class="mermaid-fallback">${esc(c.mermaid)}</pre></div><div class="example"><strong>Example:</strong> ${esc(c.example)}</div></div></div>`;
    }
    return h+`</div>`;
  }

  function bind(){
    content.querySelectorAll('[data-toggle]').forEach(btn=>btn.onclick=()=>btn.parentElement.classList.toggle('open'));
    content.querySelectorAll('input[data-sub]').forEach(inp=>inp.onchange=()=>{setDone(inp.dataset.sub,inp.checked);render();});
    content.querySelectorAll('[data-check]').forEach(btn=>btn.onclick=()=>{
      const key=btn.dataset.check; const ans=+btn.dataset.ans; const box=btn.parentElement;
      const picked=box.querySelector('input:checked'); const res=box.querySelector('.qresult');
      if(!picked){res.innerHTML='<span class="qbad">Pick an answer</span>';return;}
      if(+picked.value===ans){res.innerHTML=`<span class="qok">Correct — ${esc(btn.dataset.why)}</span>`; if(!state.quiz[key]){state.quiz[key]=1; state.progress.xp=(state.progress.xp||0)+5; save(); renderSidebar();}}
      else res.innerHTML=`<span class="qbad">Not quite — ${esc(btn.dataset.why)}</span>`;
    });
    content.querySelectorAll('[data-jump-concept]').forEach(a=>a.onclick=e=>{e.preventDefault();state.mode='concepts';state.query='';document.getElementById('search').value='';render(); setTimeout(()=>{const el=document.getElementById('concept-'+a.dataset.jumpConcept); if(el) el.scrollIntoView({behavior:'smooth'});},50);});
    runMermaid();
  }

  function runMermaid(){
    const nodes=content.querySelectorAll('pre.mermaid');
    if(!nodes.length) return;
    if(window.mermaid){
      try{
        mermaid.initialize({startOnLoad:false, theme:'dark', securityLevel:'loose'});
        mermaid.run({nodes}).catch(()=>{content.querySelectorAll('.mermaid-fallback').forEach(n=>n.style.display='block');});
      }catch(e){content.querySelectorAll('.mermaid-fallback').forEach(n=>n.style.display='block');}
    } else {
      content.querySelectorAll('.mermaid-fallback').forEach(n=>n.style.display='block');
    }
  }

  function closeMobile(){sidebar.classList.remove('open');document.getElementById('backdrop').classList.remove('show');}

  function render(){
    renderSidebar();
    content.innerHTML = state.mode==='concepts' ? renderConcepts() : renderTrack();
    bind();
  }

  document.getElementById('search').oninput=e=>{state.query=e.target.value;render();};
  document.getElementById('expandAll').onclick=()=>content.querySelectorAll('.level,.subject,.topic,.concept').forEach(el=>el.classList.add('open'));
  document.getElementById('collapseAll').onclick=()=>content.querySelectorAll('.level,.subject,.topic,.concept').forEach(el=>el.classList.remove('open'));
  document.getElementById('tabConcepts').onclick=()=>{state.mode='concepts';render();};
  document.getElementById('resetProgress').onclick=()=>{if(confirm('Reset XP and checkboxes?')){state.progress={done:{},xp:0,streak:0,last:null};save();render();}};
  document.getElementById('menuBtn').onclick=()=>{sidebar.classList.add('open');document.getElementById('backdrop').classList.add('show');};
  document.getElementById('backdrop').onclick=closeMobile;

  render();
})();
