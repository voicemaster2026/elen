"""Generate the four Czech films with native 24 Hz timing from the score."""
from art import *
import sys,json,subprocess
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor,as_completed
from dialog import films
root=Path(__file__).resolve().parent
sys.path.append(str(root.parent/'analgetika-animace'))
import migraine,fever,allergy,shift
modules=[migraine,fever,allergy,shift]
topics=['Migréna','Horečka','Alergie','Sebevědomí na směně']
themes=[purple,gold,teal,red]
pages=[
[
('Když vadí','i světlo','Mozek může během migrény|citlivěji reagovat na podněty.',[(red,'bolest ve spánku'),(gold,'světlo'),(blue,'zvuk')]),
('Klikatá čára','v zorném poli','Zrakovou auru zažívá jen|část lidí s migrénou.',[(purple,'šíření změn aktivity'),(blue,'mozková kůra')]),
('Odkud jde','signál bolesti?','Kolem cév v mozkových obalech|vedou jemná nervová vlákna.',[(red,'vlákna trojklaného nervu'),(gold,'signální látka CGRP')]),
('Sumatriptan','tlumí přenos','Na nervovém zakončení může|omezit uvolňování CGRP.',[(teal,'sumatriptan'),(gold,'CGRP'),(blue,'serotoninový receptor')]),
('Cévy kolem','srdce','Vzácně se věnčitá tepna stáhne.|K srdci pak proudí méně krve.',[(teal,'sumatriptan'),(red,'věnčitá tepna')]),
('Rimegepant','obsadí receptor','CGRP se dál uvolňuje, ale hůř|předává signál další buňce.',[(purple,'rimegepant'),(gold,'CGRP'),(red,'slábnoucí signál')])
],[
('Horečka,','a přitom zima?','Záleží i na tom, jakou teplotu|se tělo snaží udržet.',[(blue,'pocit chladu'),(red,'zvýšená teplota')]),
('Zpráva pro','hypotalamus','Při infekci může v mozku vznikat|víc prostaglandinu E2.',[(gold,'cytokiny'),(red,'prostaglandin E2')]),
('Proč se tělo','třese?','Svaly vyrábějí víc tepla.|Kůží ho uniká méně.',[(gold,'cílová teplota'),(blue,'skutečná teplota')]),
('Ibuprofen','mění cíl','Když lék utlumí enzym COX,|může vznikat méně PGE2.',[(teal,'ibuprofen'),(red,'prostaglandin E2'),(gold,'cílová teplota')]),
('Jak se kůže','ochlazuje?','K povrchu přitéká víc krve.|Odpařující se pot odebírá teplo.',[(blue,'pot'),(red,'odvod tepla')]),
('Když chybí','tekutiny','Při dehydrataci může ibuprofen|zvýšit riziko poškození ledvin.',[(teal,'ibuprofen'),(red,'prostaglandiny'),(blue,'filtrát')])
],[
('Pyl, kýchání','a ospalost','Proč může lék na alergii ulevit|od rýmy a zároveň uspávat?',[(gold,'pyl'),(teal,'lék na alergii')]),
('Jak se uvolní','histamin?','Pylový alergen může propojit|protilátky na žírné buňce.',[(gold,'alergen'),(purple,'protilátky IgE'),(red,'histamin')]),
('Proč nos svědí','a otéká?','Histamin působí na nervová|zakončení i na drobné cévy.',[(red,'histamin'),(blue,'tekutina v okolí cévy')]),
('Dva stavy','receptoru H1','Antihistaminikum pomáhá|udržet receptor neaktivní.',[(red,'histamin'),(teal,'antihistaminikum'),(gold,'signál v buňce')]),
('Histamin','a bdělost','Difenhydramin proniká|z krve do mozku a může|zpomalit reakce.',[(teal,'difenhydramin'),(blue,'receptor H1')]),
('Jak daleko','se lék dostane?','Fexofenadin do mozku proniká|méně. I tak může uspávat.',[(teal,'lék na alergii'),(gold,'Při ospalosti neřiď.')])
],[
('Na konci','první směny','Elen, zkus se soustředit|na jeden konkrétní cíl.',[(teal,'Kdo převezme další úkol?')]),
('Prázdný řádek','při předání','Zbývá domluvená kontrola.|Zatím není jasné, kdo ji udělá.',[(gold,'Jak by ses zeptala?')]),
('Zkus to říct','nahlas','„Zbývá ještě domluvená|kontrola. Kdo ji převezme?“',[(teal,'Polož otázku.'),(purple,'Ověř si odpověď.')]),
('Co opravdu','zaznělo?','Připomínka se týká jednoho|údaje v zápisu.',[(red,'Domněnka   „Nezvládám to.“'),(teal,'Fakt   „Chybí čas.“')]),
('Jak si nastavit','hranici','„Díky, čas si ověřím. A prosím,|zůstaňme u předání, bez|osobních poznámek.“',[(teal,'Můžeš se k tomu vrátit i později.')]),
('Tři věty','po směně','Co se povedlo? Na co ses zeptala?|Co si chceš příště ověřit?',[(gold,'Bez údajů o pacientech.'),(teal,'Za týden se k zápiskům vrať.')])
]]
timings=[json.loads((root/(f[0]+'.json')).read_text()) for f in films]
def base(k,i):
    a,b,p,items=pages[k][i]
    col=themes[k]
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1280,720)
    c=cairo.Context(s)
    c.scale(.8,.8)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    paint(c,bg); c.paint()
    glow(c,1124,375,736,'164665',.55)
    glow(c,32,866,885,'142748',.31)
    for x in range(711,1535,38):
        for y in range(126,727,38):
            disk(c,x,y,1.15,blue,.12)
    line(c,[(78,71),(96,71),(105,52),(117,88),(128,63),(135,71),(154,71)],col,3.8)
    string(c,'PRO ELEN',175,79,23,ink,1)
    string(c,f'DÍL  {k+1:02d}   /   04',1519,79,23,pale,1,1)
    string(c,topics[k].upper(),78,197,26,col,1)
    string(c,a,74,308,90,ink,1,w=606)
    string(c,b,74,402,90,col,1,w=606)
    lines=p.split('|')
    for j,sentence in enumerate(lines):
        string(c,sentence,79,480+j*45,35,pale,w=614)
    for j,(color,txt) in enumerate(items):
        y=600+39*j+24*(len(lines)-2)
        disk(c,88,y-9,6.6,color)
        string(c,txt,110,y,28,ink,w=564)
    line(c,[(80,734),(1520,734)],'34556c',1.45)
    for j in range(6):
        x=80+242*j
        line(c,[(x,877),(x+230,877)],col if j<i else '344d63',4)
    return s

def caption(c,s):
    c.select_font_face('Adwaita Sans',0,0)
    c.set_font_size(34)
    def wide(a):return c.text_extents(a).x_advance
    lines=[s]
    if wide(s)>1375:
        words=s.split()
        candidates=[]
        for i in range(1,len(words)):
            a=' '.join(words[:i]); b=' '.join(words[i:])
            penalty=180 if words[i-1].lower() in ('a','i','o','v','k','u','s','z') else 0
            reward=72 if a[-1] in '.,?!' else 0
            candidates.append((max(wide(a),wide(b))+penalty-reward,[a,b]))
        lines=min(candidates)[1]
    n=min(34.,1380*34/max(map(wide,lines)))
    for i,txt in enumerate(lines):
        string(c,txt,800,789+43*i+(2-len(lines))*22,n,ink,anchor=.5)

def render(job):
    k,i=job
    target=root/f'clip-{k}-{i}.mp4'
    if target.exists() and target.stat().st_size>0:return
    work=root/f'raw-{k}-{i}.mp4'
    segment=timings[k][i]
    nframes=segment['frames']
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1280,720)
    plate=base(k,i)
    command=['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1280x720','-framerate','24','-i','-','-filter_threads','1','-an','-vcodec','libx264','-preset','veryfast','-crf','19','-maxrate','496k','-bufsize','540k','-threads','2','-pix_fmt','yuv420p',str(work)]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as proc:
        for f in range(nframes):
            sec=f/24
            t=f/(nframes-1)
            c=cairo.Context(surface)
            c.set_source_surface(plate,0,0)
            c.paint()
            c.scale(.8,.8)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_line_join(cairo.LINE_JOIN_ROUND)
            c.save()
            c.translate(1110,404)
            c.scale(.965,.965)
            c.translate(-400,-325)
            modules[k].draw(c,i,t)
            c.restore()
            for at,length,s in segment['lines']:
                if at-.115<=sec<at+length+.19:
                    caption(c,s)
                    break
            fade=1-ease(min(sec/.38,(nframes-f-1)/24/(.8 if i==5 else .38)))
            if fade:
                paint(c,bg,fade)
                c.rectangle(0,98,1600,767);c.fill()
            x=80+242*i
            line(c,[(x,877),(x+t*230,877)],themes[k],4)
            surface.flush()
            proc.stdin.write(surface.get_data())
        proc.stdin.close()
        if proc.wait():raise RuntimeError('Chyba při kódování '+str(target))
    work.replace(target)
    print(target.name,target.stat().st_size,flush=True)

def finish(k):
    key,slug,title,_=films[k]
    meta=';FFMETADATA1\ntitle='+title+'\nalbum=Pro Elen • '+topics[k]+'\ntrack='+str(k+1)+'/4\ncomment=Výuková animace pro Elen. Hlas Piper Kasandra / Ondřej Šimek, CC BY 4.0, https://huggingface.co/ondrazarici/Cassandra-Kasandra-piper-cz • https://creativecommons.org/licenses/by/4.0/ • Česká řeč syntetizovaná pro film.\n'
    clips=''
    for i,seg in enumerate(timings[k]):
        a,b,*_=pages[k][i]
        meta+=f"[CHAPTER]\nTIMEBASE=1/24\nSTART={seg['start']}\nEND={seg['start']+seg['frames']}\ntitle={a} {b}\n"
        clips+=f"file 'clip-{k}-{i}.mp4'\nduration {seg['frames']/24:.9f}\n"
    m=root/(key+'-info.txt');m.write_text(meta)
    q=root/(key+'-clips.txt');q.write_text(clips)
    video=Path('/home/admin/Videos')/(slug+'.mp4')
    subprocess.run(['ffmpeg','-n','-loglevel','error','-nostdin','-f','concat','-safe','1','-i',str(q),'-i',str(root/(key+'.wav')),'-f','ffmetadata','-i',str(m),'-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2','-metadata:s:a:0','language=ces','-c:v','copy','-ar','44100','-c:a','aac','-b:a','96k','-movflags','+faststart',str(video)],check=True)
    print(video,video.stat().st_size,'bytes',sum(s['frames'] for s in timings[k])/24,'s',flush=True)

if __name__=='__main__':
    targets=list(map(int,sys.argv[1:])) or list(range(4))
    with ProcessPoolExecutor(max_workers=3) as pool:
        jobs={pool.submit(render,(k,i)):k for k in targets for i in range(6)}
        done=[0]*4
        for future in as_completed(jobs):
            k=jobs[future]
            future.result()
            done[k]+=1
            if done[k]==6:
                finish(k)
