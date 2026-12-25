from pack import *
import doplnit
site=folder/'web'
public=site/'public'
code=site/'storefront'
src=(code/'predloha.html').read_text().splitlines()
init=[]
for i in [257,258,259]:
    item=dict(re.findall(r"(\w+):'([^']*)'",src[i]))
    for key in ('art','src'):item[key]='/'+item[key]
    init.append(dict(item,price='',variants={}))
(code/'initial.json').write_text(json.dumps(dict(pieces=init,revision='start',theme='cosmic'),indent=2,ensure_ascii=False)+'\n')
shell=template.replace('@@fonts@@','\n'.join(src[10:14])).replace('Mezi uzly · Noční kolekce — makramé šperky','Mezi uzly · Ručně vázané makramé šperky').replace('Mezi uzly · Noční kolekce ručně vázaných šperků.','Mezi uzly · Ručně vázané makramé šperky.')
shell=shell.replace('</body>','<script src="/motivy.js"></script></body>')
(code/'katalog.html').write_text(shell)
online=source.replace('@@KNOT@@',lines[199]).replace('@@FONTS@@','\n'.join(src[10:14])).replace('@@BASE@@','').replace('/*__THEMES_SCRIPT__*/','')
online=online.replace('<script>\n\'use strict\';','<script src="/podklady-kolekce.js"></script>\n<script>\n\'use strict\';')
(code/'dilna.html').write_text(online)
(public/'podklady-kolekce.js').write_text("document.getElementById('themes-source').textContent="+obj(doplnit.script)+";\ndocument.getElementById('base').textContent="+obj(obj(dict(template=template,starter=starter)))+";\ndocument.getElementById('fonts').textContent="+obj(fonts)+";\n")
