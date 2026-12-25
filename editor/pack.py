from pathlib import Path
import base64, json, re, subprocess

folder=Path.home()/'Downloads/Mezi-uzly'
lines=['']+(folder/'Mezi-uzly.html').read_text().splitlines()
def jpg(raw):
    uri,data=raw.split(',')
    # Size-constrained WebP transcode for the small starter edition.
    out=subprocess.run(['ffmpeg','-loglevel','error','-i','pipe:0','-vf',"scale='min(iw,1200)':'min(ih,1500)':force_original_aspect_ratio=decrease",'-frames:v','1','-c:v','libwebp','-quality','83','-f','webp','pipe:1'],input=base64.b64decode(data),capture_output=True,check=True)
    return 'data:image/webp;base64,'+base64.b64encode(out.stdout).decode()

def obj(data):
    return json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')

pieces=[]
for i in [258,259,260]:
    item=dict(re.findall(r"(\w+):'([^']*)'",lines[i]))
    for key in ('art','src'): item[key]=jpg(item[key])
    item['price']=''
    item['variants']={}
    pieces.append(item)

fonts='\n'.join(lines[11:15])
lines[7]='<meta name="description" content="Mezi uzly · Noční kolekce ručně vázaných šperků. Prohlédněte si fotografie, vyberte si své favority a zeptejte se na dostupnost.">'
lines[11:15]=['@@fonts@@','','','']
lines[194]='''.card,.names strong,.aboutPiece,.choiceLine b{overflow-wrap:anywhere;min-width:0}.aboutPiece p{white-space:pre-line}.price{color:var(--gold);font-size:1.04rem;display:block;margin:.5rem 0 1rem;font-weight:600}
[hidden]{display:none!important}.grid{row-gap:2.8rem}.movie:not([data-original]){cursor:default}
.storyshot .movie:not([data-original]):hover img{transform:none}
.aboutPiece h2{max-width:100%}.names svg{flex-shrink:0}.choiceLine b{text-align:left}
</style>'''
lines[214]=re.sub('src="[^"]+"','id="campaign"',lines[214])
lines[222]=lines[222].replace('data-open="1"','hidden id="signature"')
lines[226]='<a class="under archive" hidden download="Mezi-uzly-katalog.pdf"><svg aria-hidden="true"><use href="#pdf"/></svg>Původní katalog v PDF</a></div>'
lines[227]=lines[227].replace('AI vizualizace podle šperků. V detailu najdete originální fotku.', 'Vesmírné motivy vznikly pomocí AI. V detailu vždy najdete skutečnou fotografii.')
lines[230]='<div class="storyshot"><div class="movie" id="storyImage">'
lines[231]='<img id="craft" loading="lazy" alt="Šperk z původní kolekce Mezi uzly">'
lines[232]=lines[232].replace('class="disc"','class="disc" hidden').replace('class="time"','class="time" hidden').replace('</button>','</div>')
lines[248]=re.sub('<a href="data:application/pdf;[^"]+"','<a class="archive" hidden',lines[248]).replace('Katalog v PDF','Původní katalog v PDF')
lines[255]='<script id="meziuzly-data" type="application/json">@@data@@</script>\n<script>'
lines[257:261]=['''const collection=JSON.parse(document.getElementById('meziuzly-data').textContent)
const {pieces,media}=collection
function html(s){return String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;')}
function price(p){return p.price?'<span class="price">'+html(p.price)+'</span>':''}''','','','']
lines[263]='''$('#campaign').src=media.hero
$('#craft').src=media.story || pieces.find(p=>p.key==='pulnoc')?.src || pieces[0].src
const index=pieces.findIndex(p=>p.key==='pulnoc'&&p.art)
if(index>=0){
const b=$('#signature'); b.hidden=false; b.dataset.open=index
b.firstElementChild.innerHTML=html(pieces[index].name)+'<small>'+html(pieces[index].category)+' · AI vizualizace</small>'
}
if(media.pdf)document.querySelectorAll('.archive').forEach(el=>{el.href=media.pdf;el.hidden=false})
if(!media.film)document.querySelectorAll('[data-film]').forEach(el=>el.remove())
if(media.original){
const b=document.createElement('button');b.type='button';b.className='movie';b.dataset.original=''
b.setAttribute('aria-label','Film ze skutečných fotografií')
b.append(...$('#storyImage').childNodes);$('#storyImage').replaceWith(b)
b.querySelectorAll('span').forEach(el=>el.hidden=false)
}else document.querySelectorAll('[data-original]').forEach(el=>el.remove())
if(!pieces.some(p=>p.art||Object.keys(p.variants).length))$('.visualSwitch').hidden=true
let selected=new Set()'''
lines[264]="""try{const keys=JSON.parse(localStorage.getItem('meziuzly-choice-v2'));if(Array.isArray(keys))pieces.forEach((p,i)=>{if(keys.includes(p.key))selected.add(i)})}catch{}"""
lines[266]=lines[266].replace('${p.alt}','${html(p.alt)}')
lines[273]=lines[273].replace("querySelector('span')","querySelector(':scope > span')")
lines[279]="try{localStorage.setItem('meziuzly-choice-v2',JSON.stringify([...selected].map(i=>pieces[i].key)))}catch{}"
lines[283]='''<button class="open" type="button" data-open="${i}" aria-label="Prohlédnout šperk ${html(p.name)}"><span class="image"><img ${p.art?'data-cover="'+i+'"':'class="real"'} src="${p.art||p.src}" alt="${html(p.art?'Vesmírná vizualizace · '+p.name:p.alt)}" loading="lazy"></span>'''
for i in (284,291,300):
    lines[i]=re.sub(r'\$\{(p(?:iece)?\.(?:name|category|body))\}',r'${html(\1)}',lines[i])
lines[284]=lines[284].replace('</button>','${price(p)}</button>')
lines[291]=lines[291].replace('</h2>','</h2>${price(piece)}')
lines[293]=lines[293].replace('Zeptat se na cenu',"${piece.price?'Ověřit dostupnost':'Zeptat se na cenu'}")
lines[300]=lines[300].replace('</b>','${price(p)}</b>')
lines[310]=lines[310].replace('cenu, ', "${[...selected].some(i=>!pieces[i].price)?'cenu, ':''}")
lines[331]='film.src=real?media.original:media.film'
lines[332]="film.poster=real?$('#craft').src:media.hero"
lines[352]=lines[352].replace('AI vizualizace podle šperků. V detailu najdete originální fotku.', 'Vesmírné motivy vznikly pomocí AI. V detailu vždy najdete skutečnou fotografii.')
template='\n'.join(lines[1:])
source=Path('editor.html').read_text()
starter=dict(version=1,theme='cosmic',pieces=pieces,media=dict(hero=re.search(r'<figure class="eclipse"><img src="([^"]+)"',(folder/'Mezi-uzly.html').read_text())[1],story='',film='',original='',pdf=''))
output=source.replace('@@FONTS@@',fonts).replace('@@KNOT@@',lines[199]).replace('@@BASE@@',obj(dict(template=template,starter=starter)))
target=folder/'Editor-sperku.html'
target.write_text(output)
print(target, target.stat().st_size)
original=(folder/'Mezi-uzly.html').read_text().splitlines()
full=[dict(re.findall(r"(\w+):'([^']*)'",s),price='',variants={}) for s in original[257:260]]
movies=re.findall(r"'(data:video/mp4;base64,[^']+)'",original[330])
media=dict(hero=starter['media']['hero'],story=full[1]['src'],pdf=re.search(r'href="([^"]+)"',original[225])[1],original=movies[0],film=movies[1])
bundle=dict(version=1,theme='cosmic',pieces=full,media=media)
complete=template.replace('@@fonts@@',fonts).replace('@@data@@',obj(bundle)).replace('</body>','<script>window.initialTheme="cosmic";\n/*__THEMES_SCRIPT__*/\n</script></body>')
target=folder/'Mezi-uzly-motivy.html'
target.write_text(complete)
print(target, target.stat().st_size)
