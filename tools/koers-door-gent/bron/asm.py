import sys
o=open(sys.argv[1],encoding='utf8').read();js=open('game.js',encoding='utf8').read();mp=open('map.json',encoding='utf8').read()
def cut(a,b):i=o.index(a);return o[i:o.index(b,i)]
head=cut('<!DOCTYPE','<script type="module">')
def r(s,a,b):
    assert s.count(a)==1,a;return s.replace(a,b)
head=r(head,'<title>Cargo Velo — Koers door Gent</title>','<title>Cargo Velo — Koers door Gent: open stad</title>')
head=r(head,'</style>','''#ptxt svg{width:17px;vertical-align:-3px}#ptxt,#ptxt b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#big{top:31%}
#mini{pointer-events:auto;cursor:pointer}#street{position:fixed;left:0;right:0;bottom:calc(6px + env(safe-area-inset-bottom));text-align:center;z-index:4;font:700 13px Poppins,sans-serif;text-shadow:0 1px 0 #000,0 0 6px #000}
.pickr canvas,canvas.cm{position:static;inset:auto;width:auto;height:auto;border-radius:12px;margin:0 auto;display:block}.pickr{align-items:start}.rt{padding:8px 11px;margin-bottom:6px;font-size:12px}.rt b{font-size:14px;margin-bottom:1px}.rt.free{background:#000;color:#fff}.rt.free:hover{background:#222}.foot a{color:inherit}
</style>''')
head=r(head,'<div id="big"></div>','<div id="big"></div>')
head=r(head,'<div class="b" id="bBell">TRING</div>','<div class="b" id="bJump">SPRING</div>')
head=r(head,'#bBell{left:16px;bottom:calc(112px + env(safe-area-inset-bottom))}','#bJump{right:16px;bottom:calc(130px + env(safe-area-inset-bottom));width:96px;height:96px}')
head=r(head,'  <div id="prog"><i></i></div>\n','')
head=r(head,'<div id="hud">','<div id="hud"><div id="street"></div>')
base=cut("import * as THREE","// ================= MISSIES")+cut("// ================= BASIS","// ================= WERELD")+cut("const HV=[];","function houses(add)")+cut("function tower(","function bigBuilding(")+cut("function mkPed()","function mkTram()")+cut("function mkCube()","function addE(")+cut("// ================= GELUID","// ================= INPUT")
base=r(base,'const tubes=[-.13,0,.13].map','const tubes=[-.17,-.085,0,.085,.17].map')
base=r(base,'cyl(.03,.03,.19','cyl(.026,.026,.19')
head=r(head,'.tubes{font-size:19px;line-height:1.1;margin-top:2px;letter-spacing:3px}','.tubes{font-size:16px;line-height:1.2;margin-top:3px;letter-spacing:1px}')
head=r(head,'#quit{position:fixed;right:16px;bottom:calc(132px + env(safe-area-inset-bottom))','#quit{position:fixed;right:12px;top:calc(130px + env(safe-area-inset-top))')
head=r(head,'CUBERDON-BOOST','BOOST')
open(sys.argv[2],'w',encoding='utf8').write(head+'<script type="module">\n'+base+'const MAP='+mp+';\n'+js+'</script>\n</body>\n</html>\n')
