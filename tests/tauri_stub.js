// Nachbildung von window.__TAURI__ (Tauri 2, withGlobalTauri) für Tests im Browser
(function(){
  const files={}; window.__FAKE_FILES__=files; window.__FAKE_LOG__=[];
  const log=(...a)=>window.__FAKE_LOG__.push(a.join(' '));
  const ok=v=>Promise.resolve(v);
  window.__TAURI__={
    path:{desktopDir:()=>ok('C:\\Users\\Stefan\\Desktop'),documentDir:()=>ok('C:\\Users\\Stefan\\Documents'),join:(...p)=>ok(p.join('\\'))},
    fs:{writeTextFile:(p,c)=>{files[p]=c;log('write',p);return ok()},readTextFile:p=>files[p]!=null?ok(files[p]):Promise.reject('not found: '+p),
        writeFile:(p,c)=>{files[p]=c;log('writeb',p);return ok()},mkdir:()=>ok(),readDir:()=>ok([]),remove:p=>{delete files[p];return ok()},exists:p=>ok(p in files)},
    dialog:{save:o=>{log('save-dialog',o&&o.defaultPath);return ok(window.__NEXT_SAVE__||(o&&o.defaultPath))},open:o=>{log('open-dialog');return ok(window.__NEXT_OPEN__||null)},message:()=>ok(),ask:()=>ok(true),confirm:()=>ok(true)},
    window:{getCurrentWindow:()=>({setTitle:t=>{log('title',t);return window.__DENY_TITLE__?Promise.reject('window.set_title not allowed'):ok()},onCloseRequested:cb=>{window.__CLOSE_CB__=cb;return ok(()=>{})},destroy:()=>{log('destroy');return ok()},close:()=>ok()})},
    app:{getVersion:()=>ok('1.2.0')},
    updater:{check:()=>ok(null)},
    process:{relaunch:()=>ok()},
    core:{invoke:()=>ok()}
  };
})();
