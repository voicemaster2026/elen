;(() => {
  'use strict';
  const assets = {
    tea:['assets/tea.webp','assets/tea-hero.webp'],
    art:['assets/art.webp','assets/art-hero.webp'],
    psychedelic:['assets/psychedelic.webp','assets/psychedelic-hero.webp'],
    tide:['assets/tide.webp','assets/tide-hero.webp']
  };
  const names = {
    cosmic: ['Vesmírný','Z nití','a hvězd.','Noční','Vesmírná kampaň','#060e18','#edc897'],
    psychedelic:['Psychedelický','V rytmu','barev.','Barevná','Proud barev','#210932','#ffad75'],
    tea:['Čajový','Čas na','čaj.','Čajová','U šálku čaje','#192718','#e4c890'],
    art:['Umělecký','Tah nití','a štětce.','Ateliérová','V ateliéru','#fff6e8','#203da0'],
    tide:['Pobřežní','Na dosah','moře.','Pobřežní','U moře','#f9f5e9','#096469']
  };
  const codes = {vesmirny:'cosmic', psychedelicky:'psychedelic', cajovy:'tea', umelecky:'art', pobrezni:'tide'};
  const krajina={"pramen":["assets/kraj-3.webp","assets/kraj-3.webp",3,"Dolní Morava"],"snih":["assets/kraj-5.webp","assets/kraj-5.webp",5,"Paceřice"],"vinice":["assets/kraj-6.webp","assets/kraj-6.webp",6,"Zaječí"],"veveri":["assets/kraj-7.webp","assets/kraj-7.webp",7,"Veveří"],"jezirko":["assets/kraj-12.webp","assets/kraj-12.webp",12,"Poděbrady"]};
  Object.assign(names,{"pramen":["Dolní Morava","U lesního","pramene.","Lesní","Dolní Morava","#143634","#efcf96"],"snih":["Paceřice","Ticho","pod sněhem.","Zimní","Paceřice","#22334b","#d1e8fa"],"vinice":["Zaječí","Slunce","ve vinici.","Vinařská","Zaječí","#43283b","#f3d996"],"veveri":["Veveří","Nad řekou","Svratkou.","Hradní","Veveří","#383528","#efc791"],"jezirko":["Poděbrady","Na klidné","hladině.","Jezerní","Poděbrady","#1e3848","#d1e4d7"]});
  Object.assign(assets,krajina);
  for(const key of Object.keys(krajina))codes[key]=key;
  const root = document.documentElement;
  const one = selector => document.querySelector(selector);
  const all = selector => Array.from(document.querySelectorAll(selector));
  const hero = one('.eclipse img');
  const signature = one('.signature');
  const initialImage = hero.getAttribute('src');
  const initialAlt = hero.alt;
  const originalIndex = pieces.findIndex(p => p.key==='pulnoc' && p.art);
  const positions = new Map([['rosa','0%'],['pulnoc','50%'],['babi-leto','100%']]);
  const embedded = Object.hasOwn(names,window.initialTheme);
  const storageKey = 'meziuzly-motiv-' + (typeof collection!=='undefined' ? collection.theme : 'cosmic');
  const requested = new URLSearchParams(location.search).get('motiv');
  let chosen = embedded ? window.initialTheme : (typeof collection!=='undefined' && Object.hasOwn(names,collection.theme) ? collection.theme : 'cosmic');
  if (!embedded) {
    try {const saved=localStorage.getItem(storageKey);if(Object.hasOwn(names,saved))chosen=saved;} catch {}
    if (Object.hasOwn(codes,requested)) chosen=codes[requested];
  }
  const styles = document.createElement('style');
  styles.textContent = `
  html[data-motiv=psychedelic]{--claret:#fff1fc;--cream:#210932;--sand:#37123f;--gold:#ffad75;--ink:#25072b;--high:#ffd09f;--mute:#e7c7f7;--lower:#390a49;--tint:#270437}
  html[data-motiv=tea]{--claret:#f9f1d7;--cream:#192718;--sand:#2d3b21;--gold:#e4c890;--ink:#24240c;--high:#f3d9a1;--mute:#d4dec3;--lower:#3f4b24;--tint:#17210f}
  html[data-motiv=art]{--claret:#18265c;--cream:#fff6e8;--sand:#f5dec7;--gold:#203da0;--ink:#fff8ee;--high:#ffd0b6;--mute:#445073;--line:#23298f40;--lower:#ffdfcd;--tint:#09163e;color-scheme:light}
  html[data-motiv=tide]{--claret:#103e43;--cream:#f9f5e9;--sand:#dfefeb;--gold:#096469;--ink:#fffdfa;--high:#acffef;--mute:#345e61;--line:#14676545;--lower:#cdf1ea;--tint:#062a30;color-scheme:light}
  html{--high:#f9dbaa;--tint:#030911;--mute:#c3ccd5}
  .m-open{min-height:42px;padding:7px 15px;gap:8px;color:#fffbf6;background:#0a0a134f;border:1px solid #fff7;border-radius:30px;font:600 .94rem/1.1 Manrope,sans-serif;backdrop-filter:blur(8px)}
  nav .m-open:after{display:none}.m-open:hover{background:#0007}
  .m-dot{flex:none;width:19px;height:19px;border-radius:50%;border:1px solid #fff8;background:conic-gradient(#ff9772,#f1dd8e,#62b595,#6383d9,#b15cd4,#ff9772)}
  .m-open svg{width:13px;height:13px;stroke-width:2}
  .m-modal{border-radius:18px;width:min(995px,94vw);padding:clamp(22px,4vw,48px);background:var(--cream);border:1px solid var(--line);box-shadow:0 15px 90px #0005}
  .m-modal .m-top{display:flex;align-items:center;justify-content:space-between;gap:10px}
  .m-modal h2{font-size:clamp(2rem,4vw,3.8rem);line-height:1.04}
  .m-modal .m-close{border:1px solid var(--line);font-size:27px;line-height:1;display:grid;place-items:center;border-radius:50%;width:44px;height:44px;flex-shrink:0}
  .m-options{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(10px,1.3vw,20px);margin:28px 0 16px}
  .m-design{position:relative;display:flex;flex-direction:column;align-items:center;gap:12px;min-width:0;font:600 .96rem/1.35 Manrope,sans-serif}
  .m-design img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:67% 50%;border-radius:100px 100px 5px 5px;outline-offset:3px}
  .m-design[aria-pressed=true] img,.m-design:hover img{outline:2px solid var(--gold)}
  .m-design[aria-pressed=true]:after{content:"✓";position:absolute;top:10px;right:5px;border-radius:50%;background:var(--gold);color:var(--ink);width:29px;height:29px;display:grid;place-items:center}
  .m-modal p{font-size:.94rem;color:var(--mute)}
  .m-alt body,.m-alt footer{background:var(--cream)}
  .m-alt .hero{background:var(--tint);color:white}
  .m-alt .eclipse img{object-position:63% 50%}
  .m-alt .eclipse:after{background:linear-gradient(90deg,color-mix(in srgb,var(--tint) 93%,transparent) 0%,color-mix(in srgb,var(--tint) 72%,transparent) 22%,transparent 61%),linear-gradient(0deg,#06080591,transparent 23%)}
  .m-alt header{background:linear-gradient(#030509b8,transparent);color:white}
  .m-alt .intro h1 i,.m-alt header .brand svg,.m-alt .hero .eyebrow,.m-alt .selected:has(#count:not([hidden])) svg{color:var(--high)}
  .m-alt .intro p{color:#fffaf0;text-shadow:0 1px 5px #0006}
  .m-alt .button.cream{background:var(--high);color:var(--tint)}
  .m-alt .intro h1{font-size:clamp(4.4rem,7.55vw,12rem)}
  .m-alt #stars{display:none}
  .m-alt .desc,.m-alt .visualSwitch p,.m-alt #status{color:var(--mute)}
  .m-alt .mode,.m-alt textarea{background:var(--cream);border-color:var(--line)}
  .m-alt .mode button{color:var(--claret)}
  .m-alt .mode button[aria-pressed=true]{color:var(--ink);background:var(--gold)}
  .m-alt .ask{background:radial-gradient(ellipse at 50% 110%,var(--lower),var(--cream) 75%)}
  .m-alt .choiceLine:hover{background:var(--sand)}
  .m-alt .round{background:var(--cream);color:var(--claret);border-color:var(--line)}
  .m-alt .round.saved,.m-alt .round:hover{color:var(--ink);background:var(--gold)}
  .m-alt .button:hover{background:var(--claret);color:var(--cream)}
  .m-alt .signature{color:#fffefa;text-shadow:0 1px 5px #000}
  .m-alt .signature .plus{background:#0003}
  .m-alt .collection .image{aspect-ratio:4/5}
  .image img.m-slice{object-fit:cover;object-position:var(--panel) 50%;transform:scale(1.012)}
  .open:hover .image img.m-slice{transform:scale(1.05)}
  .image.m-frame{padding:9% 7%;background:var(--sand) var(--scene) 59% 50% / cover}
  .image.m-frame img{box-shadow:0 8px 26px #0005;border:5px solid #fffcf4f0;object-fit:contain;background:var(--sand)}
  [data-motiv=psychedelic] .collection{background:radial-gradient(ellipse at 10% 110%,#86298155,transparent 54%),radial-gradient(ellipse at 97% 5%,#9f326f4a,transparent 53%)}
  [data-motiv=psychedelic] .intro h1 i{color:#ffe370}
  [data-motiv=psychedelic] .image{border-radius:8% 2% 8% 2% / 10% 3% 10% 3%}
  [data-motiv=tea] .image{border-radius:50% 50% 0 0 / 16% 16% 0 0}
  [data-motiv=tea] .intro h1 i{font-weight:400}
  [data-motiv=art] .card .image{border:8px solid white;box-shadow:0 4px 20px #7332091f}
  [data-motiv=art] .collection h2 i,[data-motiv=art] .craft h2 i{color:#ad370c}
  [data-motiv=art] .names strong{text-decoration:underline;text-decoration-color:#ee723c;text-decoration-thickness:2px;text-underline-offset:.1em}
  [data-motiv=tide] .collection{background:linear-gradient(#d6ece6,var(--cream) 36%)}
  [data-motiv=tide] .image{border-radius:75% 4% 4% 4% / 14% 3% 3% 3%}
  [data-motiv=tide] .card:nth-child(even) .image{border-radius:4% 75% 4% 4% / 3% 14% 3% 3%}
  .m-alt #count{color:var(--tint);background:var(--high)}
  @media(min-width:681px){header{grid-template-columns:auto 1fr auto;gap:1.4rem}header nav{justify-self:center;gap:clamp(15px,2.4vw,50px)}}
  @media(max-width:900px){header nav [data-film]{display:none}header{gap:12px;padding-inline:4%}header nav{gap:1.2rem}.m-open{font-size:.86rem;padding-inline:10px}}
  @media(max-width:760px){.m-open svg{display:none}.m-options{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:20px}.m-design{font-size:.85rem}}
  @media(max-width:680px){
    header nav{gap:10px;padding:8px 0 0;justify-content:space-between;align-items:center}
    .m-alt header{background:var(--tint)}.m-alt header nav{border-color:#fff3}
    .m-open{min-height:38px;gap:7px;padding-inline:12px}
    .m-alt .eclipse img{object-position:67% center}
    .m-alt .eclipse:after{background:linear-gradient(0deg,var(--tint),transparent 30%)}
    .m-alt .intro{background:var(--tint)}
    .m-alt .intro h1{font-size:clamp(3.35rem,12.5vw,5.75rem)}
    .m-alt .intro .controls{gap:1rem}
    .m-modal{padding:20px 17px}.m-design{gap:8px}
    .m-options{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
    .m-design img{aspect-ratio:1.6;border-radius:9px}
    .m-design[aria-pressed=true]:after{top:3px;right:3px}
  }
  `;
  document.head.append(styles);
  const openButton=document.createElement('button');
  openButton.type='button';
  openButton.className='m-open';
  openButton.setAttribute('aria-haspopup','dialog');
  openButton.innerHTML='<span class="m-dot" aria-hidden="true"></span>Motivy<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5"/></svg>';
  one('header nav').append(openButton);
  const menu=document.createElement('dialog');
  menu.className='m-modal';
  menu.setAttribute('aria-labelledby','m-title');
  menu.innerHTML='<div class="m-top"><h2 id="m-title">Vybrat <i>motiv</i></h2><button class="m-close" type="button" aria-label="Zavřít výběr motivu">×</button></div><div class="m-options"></div><p>Motiv mění vzhled webu a fotografie kolekce. V detailu šperku vždy uvidíte originál.</p>';
  document.body.append(menu);
  const pictureFor = k => originalIndex < 0 ?
    (pieces[0].variants?.[k] || pieces[0].src) :
    (pieces[originalIndex].variants?.[k] || (assets[k] ? assets[k][1] : initialImage));
  const gallery = one('.m-options');
  for(const [id,entry] of Object.entries(names)) {
    const button=document.createElement('button');
    button.type='button';button.className='m-design';button.dataset.motif=id;
    const image=document.createElement('img');image.alt='';image.loading='lazy';
    button.append(image,document.createTextNode(entry[0]));
    button.addEventListener('click',()=>{apply(id,true);menu.close()});
    gallery.append(button);
  }
  menu.querySelector('.m-close').onclick=()=>menu.close();
  menu.addEventListener('click',e=>{if(e.target===menu){const b=menu.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)menu.close()}});
  openButton.onclick=()=>{
    for(const b of gallery.children)if(!b.firstChild.hasAttribute('src'))b.firstChild.src=assets[b.dataset.motif]?.[1]||initialImage;
    menu.showModal();
    menu.querySelector('[aria-pressed=true]').focus({preventScroll:true});
  };
  function covers(){
    const real = one('[data-view="real"]').getAttribute('aria-pressed')==='true';
    let generated=false;
    for(const img of all('#grid .open .image img')){
      const p=pieces[Number(img.closest('[data-open]').dataset.open)];
      const variant=p.variants?.[chosen];
      const strip=(!krajina[chosen] && !real && !variant && p.art && positions.has(p.key) && assets[chosen]);
      const useArt=(!real && !variant && p.art && (chosen==='cosmic' || strip));
      const src=real?p.src:variant||(strip?strip[0]:useArt?p.art:p.src);
      if(img.getAttribute('src')!==src)img.src=src;
      img.classList.toggle('real',!useArt);
      img.classList.toggle('m-slice',Boolean(strip));
      img.style.setProperty('--panel',positions.get(p.key)||'50%');
      const frame=(!real && !variant && !useArt && assets[chosen]);
      img.parentElement.classList.toggle('m-frame',Boolean(frame));
      if(frame)img.parentElement.style.setProperty('--scene','url("'+assets[chosen][1]+'")');
      else img.parentElement.style.removeProperty('--scene');
      img.alt=useArt?'AI vizualizace · '+p.name+' · '+names[chosen][0]+' motiv':variant&&!real?p.name+' · '+names[chosen][0]+' motiv':p.alt;
      generated=generated||Boolean(useArt);
    }
    one('#modeHint').textContent=real?'Původní fotografie. Otevřete šperk a přibližte si výplet.':generated?'Vizualizace vznikly pomocí AI. V detailu najdete skutečnou fotografii.':'Fotografie kolekce. V detailu najdete původní snímek.';
  }
  function apply(id,save){
    chosen=id;
    const [label,a,b,c,mode,color]=names[id];
    root.dataset.motiv=id;root.classList.toggle('priroda',!!krajina[id]);root.classList.toggle('m-alt',id!=='cosmic');
    one('meta[name=theme-color]').content=color;
    one('.intro h1').replaceChildren(document.createTextNode(a),document.createElement('br'),Object.assign(document.createElement('i'),{textContent:b}));
    one('#h-kolekce').replaceChildren(document.createTextNode(c+' '),Object.assign(document.createElement('i'),{textContent:'kolekce'}));
    if(originalIndex>=0 && !pieces[originalIndex].variants?.[id]){
      hero.alt=id==='cosmic'?initialAlt:'AI vizualizace chokeru Půlnoc · '+label+' motiv';
    }else{
      hero.alt=pieces[Math.max(0,originalIndex)].alt;
    }
    if(signature&&originalIndex>=0){
      const p=pieces[originalIndex];signature.querySelector('small').textContent=p.category+(p.variants?.[id]?'':' · AI vizualizace');
    }
    hero.src=pictureFor(id);
    one('[data-view="space"]').textContent=mode;
    openButton.setAttribute('aria-label','Změnit motiv. Vybraný motiv je '+label.toLowerCase()+'.');
    for(const btn of gallery.children)btn.setAttribute('aria-pressed',String(btn.dataset.motif===id));
    const filmButton=one('header [data-film]');
    if(filmButton)filmButton.textContent=id==='cosmic'?'Krátký film':'Noční film';
    const videoLabel=one('.miniPlay');
    if(videoLabel&&videoLabel.lastChild.nodeType===3)videoLabel.lastChild.textContent=id==='cosmic'?'Film · 0:18':'Noční film';
    for(const link of all('a[download$=".pdf"]')){
      const txt=link.lastChild;
      if(txt?.nodeType===3)txt.textContent=id==='cosmic'?(embedded?'Původní katalog v PDF':'Katalog v PDF'):'Noční katalog v PDF';
    }
    if(save&&!embedded){try{localStorage.setItem(storageKey,id)}catch{}}
    const place=krajina[id];
    window.currentLandscape=place;
    if(place){
      hero.alt='Česká krajina · '+place[3];
      if(filmButton)filmButton.textContent='Film z krajiny';
      if(videoLabel&&videoLabel.lastChild.nodeType===3)videoLabel.lastChild.textContent='Film · '+place[3];
      one('[data-view="space"]').textContent='V krajině';
    }
    if(signature&&place)signature.querySelector('small').textContent='Detail šperku s tygřím okem';
    covers();
  }
  all('[data-view]').forEach(button=>button.addEventListener('click',covers));
  apply(chosen,false);
})();
