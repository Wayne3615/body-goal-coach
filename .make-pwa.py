import sys
s=open(sys.argv[1]).read()
start=s.index('(async()=>{try{if(!window.claude?.use)return;');end=s.index('})();',start)+5
s=s[:start]+s[end:]
s=s.replace('dbNote="Saved on this device"','dbNote="Saved on this phone"')
old='<p class="small mut">${esc(dbNote)}.</p>';assert old in s
s=s.replace(old,'<p class="small mut">${esc(dbNote)}. Back it up to iCloud Drive or Google Drive now and then, so a new phone can pick up where you left off. On a new phone, install the app, then tap Load a backup.${S.lastBackup?` Last backup: ${esc(S.lastBackup)}.`:""}</p><div class="btns" style="margin-bottom:10px"><button class="btn sm ghost" data-act="export">Back up now</button><label class="btn sm ghost" style="margin:0;display:inline-flex;align-items:center">Load a backup<input type="file" accept="application/json,.json" id="imp" hidden></label></div><p class="small" id="impmsg"></p>')
old='if(a==="eraseNo"){eraseArm=false;render();return}});';assert old in s
s=s.replace(old,'if(a==="eraseNo"){eraseArm=false;render();return}\nif(a==="export"){const name="body-goal-backup-"+TODAY()+".json";const txt=JSON.stringify(S);const done=()=>{S.lastBackup=TODAY();save();rerenderKeep()};let file=null;try{file=new File([txt],name,{type:"application/json"})}catch(x){}\nif(file&&navigator.canShare&&navigator.canShare({files:[file]})){navigator.share({files:[file],title:"Body Goal Coach backup"}).then(done).catch(()=>{});return}\nconst u=URL.createObjectURL(new Blob([txt],{type:"application/json"}));const x=document.createElement("a");x.href=u;x.download=name;document.body.appendChild(x);x.click();x.remove();setTimeout(()=>URL.revokeObjectURL(u),2000);done();return}\nif(a==="bklater"){S.lastBackup=TODAY();save();rerenderKeep();return}});')
old='document.addEventListener("change",e=>{const el=e.target;';assert old in s
s=s.replace(old,old+'if(el.id==="imp"&&el.files[0]){el.files[0].text().then(t=>{const j=JSON.parse(t);if(!j||typeof j!=="object"||!("logs" in j))throw 0;S=Object.assign({profile:null,logs:{},workouts:{},measures:[],updated:0},j);save();render();const m=document.getElementById("impmsg");if(m)m.textContent="Backup loaded."}).catch(()=>{const m=document.getElementById("impmsg");if(m)m.textContent="That file isn\'t a Body Goal Coach backup."});return}')
s=s.replace('<meta name="claude:viewport-fit-sides" content="cover">','')
head='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,minimum-scale=1,viewport-fit=cover">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Body Goal"><meta name="format-detection" content="telephone=no">\n<meta name="theme-color" content="#d9232b"><meta name="apple-mobile-web-app-capable" content="yes"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png">\n'
s=head+s.replace('</script>','</script>\n<script>if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))</script>\n</body></html>').replace('<style>','</head><body>\n<style>',1)
open(sys.argv[2],'w').write(s)

old='<div class="wrap sec">${deload(d)?';assert s.count(old)==1
s=s.replace(old,'<div class="wrap sec">${(((S.lastBackup||"")<d&&workedOn(d))||((S.lastBackup||"")<addDays(d,-1)&&workedOn(addDays(d,-1)))||((recs().length||Object.keys(S.logs).length)&&(!S.lastBackup||S.lastBackup<=addDays(d,-3))))?`<div class="note bk"><b>${workedOn(d)?"Save today’s workout.":"Back up your progress."}</b> One tap saves it to iCloud Drive (choose <i>Save to Files</i>) or Google Drive, so a new phone can pick up where you left off.<div class="btns" style="margin-top:8px"><button class="btn sm" data-act="export">Back up now</button><button class="btn sm ghost" data-act="bklater">Later</button></div></div>`:""}${deload(d)?')
open(sys.argv[2],"w").write(s)

old='<a class="btn ghost" href="#log">Log food & steps</a></div></div>`;';assert s.count(old)==1
s=s.replace(old,'<a class="btn ghost" href="#log">Log food & steps</a></div>${(S.lastBackup||"")<d?`<p class="small" style="margin-top:12px">Save today to iCloud Drive so it is never lost.</p><button class="btn sm ghost" data-act="export">Back up today</button>`:`<p class="small mut" style="margin-top:12px">✓ Backed up today</p>`}</div>`;')
open(sys.argv[2],"w").write(s)

old='</style>';i=s.index(old)
s=s[:i]+'\n/* installed app: fit the phone like a native app */\nhtml{-webkit-text-size-adjust:100%;text-size-adjust:100%;overflow-x:hidden;max-width:100%}\nbody{overflow-x:hidden;max-width:100%;padding-top:env(safe-area-inset-top,0px);overscroll-behavior-y:none}\nbody::before{content:"";position:fixed;top:0;left:0;right:0;height:env(safe-area-inset-top,0px);background:var(--band);z-index:20}\n'+s[i:]
open(sys.argv[2],"w").write(s)
