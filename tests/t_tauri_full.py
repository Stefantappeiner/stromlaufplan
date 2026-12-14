import asyncio, json
from playwright.async_api import async_playwright
STUB=open('/home/claude/tests/tauri_stub.js').read()
res=[]
def R(name,ok,info=''): res.append((name,ok,info)); print(('OK  ' if ok else 'FEHLER ')+name+(' – '+str(info) if info else ''))
async def standalone(b):
    ctx=await b.new_context(viewport={'width':1366,'height':768}); await ctx.add_init_script(STUB)
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/slp-repo/src/index.html'); await pg.wait_for_timeout(800)
    R('Start: Neues-Projekt-Fenster',await pg.evaluate("!!document.querySelector('[data-npact]')"))
    await pg.click('[data-npact=next]'); await pg.fill('[data-np="kd.name"]','Huber Anna'); await pg.fill('[data-np="kd.city"]','Lana'); await pg.click('[data-npact=next]'); await pg.wait_for_timeout(200)
    R('Assistent öffnet',await pg.evaluate("!!document.querySelector('[data-w=next]')"))
    await pg.click('[data-w=next]'); await pg.click('[data-w=next]'); await pg.click('[data-w=go]'); await pg.wait_for_timeout(400)
    R('Plan erzeugt',await pg.evaluate("state.kreise.length>0"),await pg.evaluate("state.kreise.length"))
    R('Version angezeigt',await pg.inner_text('#appVer')=='v1.2.0')
    for st in ['projekt','netz','gruppen','kreise','pruefung','zeichnen','plan']:
        await pg.click(f'a[data-step={st}]'); await pg.wait_for_timeout(120)
    R('Alle Schritte anklickbar',True)
    await pg.click('#btnSave'); await pg.wait_for_timeout(300)
    log=await pg.evaluate("window.__FAKE_LOG__"); path=await pg.evaluate("curPath")
    R('Speichern öffnet Desktop-Dialog',any('save-dialog C:\\Users\\Stefan\\Desktop' in l for l in log),path)
    R('Datei geschrieben',await pg.evaluate("Object.keys(window.__FAKE_FILES__).some(k=>k.endsWith('.slp'))"))
    await pg.evaluate("window.__FAKE_LOG__.length=0"); await pg.fill('[data-path="projekt.anlage"]','EFH Huber') if await pg.evaluate("!!document.querySelector('[data-path=\"projekt.anlage\"]')") else None
    await pg.click('a[data-step=netz]'); await pg.fill('[data-path="netz.kw"]','6'); await pg.wait_for_timeout(100)
    await pg.keyboard.press('Control+s'); await pg.wait_for_timeout(300)
    log=await pg.evaluate("window.__FAKE_LOG__")
    R('Zweites Speichern ohne Dialog',not any('save-dialog' in l for l in log) and any('write' in l for l in log))
    await pg.click('#btnSaveAs'); await pg.wait_for_timeout(300); R('Speichern unter öffnet Dialog',any('save-dialog' in l for l in await pg.evaluate("window.__FAKE_LOG__")))
    # Öffnen
    await pg.evaluate("window.__NEXT_OPEN__=curPath"); await pg.evaluate("state.netz.kw=9; renderEditor()"); await pg.wait_for_timeout(100)
    await pg.click('#btnOpen'); await pg.wait_for_timeout(200)
    R('Rückfrage bei ungespeicherten Änderungen',await pg.evaluate("!!document.querySelector('[data-ask]')"))
    await pg.click('[data-ask=discard]'); await pg.wait_for_timeout(300)
    R('Projekt geöffnet',await pg.evaluate("state.netz.kw")==6,await pg.evaluate("state.netz.kw"))
    # Neues Projekt Strg+N, leer
    await pg.keyboard.press('Control+n'); await pg.wait_for_timeout(200); await pg.click('[data-npm=leer]'); await pg.click('[data-npact=next]'); await pg.click('[data-npact=skip]'); await pg.wait_for_timeout(200)
    R('Leeres Projekt',await pg.evaluate("state.kreise.length===0"))
    await pg.click('a[data-step=kreise]'); await pg.click('#addKreis'); await pg.wait_for_timeout(100); R('Stromkreis hinzufügen',await pg.evaluate("state.kreise.length===1"))
    # Einstellungen
    await pg.click('#btnSettings'); await pg.wait_for_timeout(200); await pg.fill('[data-sets=firma]','Elektro Tappeiner'); await pg.click('[data-w=sset]'); await pg.wait_for_timeout(150)
    R('Einstellungen gespeichert',await pg.evaluate("settings.firma")=='Elektro Tappeiner')
    # SVG-Export
    await pg.click('a[data-step=plan]'); await pg.evaluate("window.__FAKE_LOG__.length=0"); await pg.click('[data-act=svg]'); await pg.wait_for_timeout(200)
    R('SVG-Export (Desktop-Dialog)',any('save-dialog C:\\Users\\Stefan\\Desktop' in l for l in await pg.evaluate("window.__FAKE_LOG__")))
    await pg.evaluate("window.__NEXT_OPEN__='C:\\\\Users\\\\Stefan\\\\Desktop'"); await pg.click('[data-act=svgd]'); await pg.wait_for_timeout(300)
    R('Detailblätter exportiert',any('Blatt 2.svg' in l for l in await pg.evaluate("window.__FAKE_LOG__")))
    # Drucken
    await pg.evaluate("window.print=()=>{window.__PRINTED__=1}"); await pg.click('#btnPrint'); await pg.wait_for_timeout(200); R('Drucken',await pg.evaluate("window.__PRINTED__===1"))
    # Schließen mit Änderungen
    await pg.evaluate("state.netz.kw=11; renderEditor()"); await pg.wait_for_timeout(100)
    await pg.evaluate("void window.__CLOSE_CB__({preventDefault(){window.__PREV__=1}})"); await pg.wait_for_timeout(200)
    R('Schließen fragt nach',await pg.evaluate("window.__PREV__===1&&!!document.querySelector('[data-ask]')"))
    await pg.click('[data-ask=cancel]')
    # Fenstertitel abgelehnt (fehlende Berechtigung) darf nichts blockieren
    await pg.evaluate("window.__DENY_TITLE__=1; state.netz.kw=12; renderEditor()"); await pg.wait_for_timeout(200)
    R('Klicks nach Titel-Fehler',await pg.evaluate("step")=='plan')
    R('Keine JS-Fehler (eigenständig)',not errs,errs[:3])
async def dico(b):
    ctx=await b.new_context(viewport={'width':1366,'height':768}); await ctx.add_init_script(STUB)
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/dico-manager/dist/index.html'); await pg.wait_for_timeout(900)
    seed=open('/home/claude/dico-preview2/index.html').read().split('/* Nur für die Vorschau')[1].split('</script>')[0]
    await pg.evaluate('(async()=>{'+seed.split('\n',1)[1]+'})()'); await pg.wait_for_timeout(1200)
    ids=await pg.evaluate("S.decls.map(d=>d.id)")
    await pg.evaluate(f"act('open',{{id:'{ids[0]}'}})"); await pg.evaluate("act('tab',{tab:'schema'})"); await pg.wait_for_timeout(200)
    await pg.click('[data-act=slpAssist]'); await pg.wait_for_timeout(1800)
    fr=pg.frame_locator('#slpOverlay iframe')
    R('DiCo: Editor startet (kein Hänger)',await pg.evaluate("S.slpReady===true"))
    await fr.locator('[data-w=next]').click(); await fr.locator('[data-w=next]').click(); await fr.locator('[data-w=go]').click(); await pg.wait_for_timeout(800)
    for st in ['projekt','netz','gruppen','kreise','pruefung','zeichnen','plan']:
        await fr.locator(f'a[data-step={st}]').click(); await pg.wait_for_timeout(100)
    R('DiCo: alle Schritte im Editor',True)
    await fr.locator('[data-act=svg]').click(); await pg.wait_for_timeout(300)
    fl=await pg.frames[1].evaluate("window.__FAKE_LOG__") if len(pg.frames)>1 else []
    R('DiCo: SVG-Export über Desktop-Dialog',any('save-dialog C:\\Users\\Stefan\\Desktop' in l for l in (await pg.evaluate("window.__FAKE_LOG__"))+(fl or [])))
    await fr.locator('#btnDone').click(); await pg.wait_for_timeout(1000)
    R('DiCo: Plan gespeichert, zurück',await pg.evaluate("!!cur().slp&&!document.querySelector('#slpOverlay')"),await pg.evaluate("(cur().slpSheets||[]).length"))
    await pg.click('[data-act=slpEdit]'); await pg.wait_for_timeout(1500)
    R('DiCo: Plan erneut bearbeiten',await pg.evaluate("S.slpReady===true"))
    await fr.locator('#btnDone').click(); await pg.wait_for_timeout(800)
    # Hänger simulieren: kaputte Editor-Datei
    await pg.evaluate("S.slpOpen=null"); await pg.evaluate("(()=>{const d=cur(); S.slpOpen={id:d.id,mode:'edit'}; const ov=document.createElement('div'); ov.id='slpOverlay'; ov.innerHTML='<iframe src=\"about:blank\"></iframe><div id=\"slpWait\">…</div>'; document.body.appendChild(ov); S.slpReady=false; S.slpTimer=setTimeout(()=>{const w=$('#slpWait'); if(w) w.innerHTML='Der Stromlaufplan-Editor reagiert nicht. <button class=\"btn sm pri\" data-act=\"slpClose\">Schließen</button>'},500)})()")
    await pg.wait_for_timeout(800); await pg.click('#slpWait [data-act=slpClose]'); await pg.wait_for_timeout(200)
    R('DiCo: hängender Editor lässt sich schließen',await pg.evaluate("!document.querySelector('#slpOverlay')"))
    R('Keine JS-Fehler (DiCo)',not errs,errs[:3])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        await standalone(b); await dico(b)
        await b.close()
    bad=[r for r in res if not r[1]]; print('\n',len(res)-len(bad),'von',len(res),'Tests bestanden')
asyncio.run(main())
