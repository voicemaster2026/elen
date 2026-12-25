from pathlib import Path
from base64 import b64encode
h=Path.home()
folder=h/'Downloads/Mezi-uzly'
dist=folder/'web/public'
script=(dist/'motivy.js').read_text()
for key in ('tide','tea','art','psychedelic'):
    for suff in ('','-hero'):
        f=key+suff+'.webp'
        script=script.replace("'"+f+"'", "'data:image/webp;base64,"+b64encode((dist/f).read_bytes()).decode('ascii')+"'")
for file in ('Editor-sperku.html','Mezi-uzly-motivy.html'):
    path=folder/file
    tmpl=Path(file+'.base')
    tmpl.write_bytes(path.read_bytes())
    path.write_text(tmpl.read_text().replace('/*__THEMES_SCRIPT__*/',script))
    print(path, path.stat().st_size)
