import urllib.request
print("Ready to write files")
from pathlib import Path

html = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1.0"/>
<title>BookShelf Tracker</title>
<style>
:root{--bg:#f8f2e6;--bg2:#efe5d2;--card:#fffcf7;--ink:#3b291c;--mut:#7c6754;--bd:#e6d7be;--pri:#c46238;--pri2:#a34d27;--pribg:#fcebe3;--gold:#b87a14;--goldbg:#fef4dc;--ok:#477356;--okbg:#e7f3eb;--no:#a8383b;--nobg:#fdeaea}
*{box-sizing:border-box}
body{margin:0;font-family:"Segoe UI",Tahoma,sans-serif;background:linear-gradient(180deg,#fbf7ef 0%,var(--bg) 45%,var(--bg2) 100%);min-height:100vh;color:var(--ink)}
.wrap{max-width:1040px;margin:0 auto;padding:32px 20px 68px}
header{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;margin-bottom:24px;padding:18px 22px;background:var(--card);border:1px solid var(--bd);border-radius:18px;box-shadow:0 10px 26px rgba(92,58,28,.07)}
h1{margin:0;font-family:Georgia,serif;font-size:30px}
.sub{margin:4px 0 0;color:var(--mut);font-size:14px}
.btn-doc{text-decoration:none;color:var(--pri2);background:var(--pribg);border:1px solid #ecc9b8;padding:9px 14px;border-radius:11px;font-weight:600;font-size:14px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px;margin-bottom:22px}
.st{background:var(--card);border:1px solid var(--bd);border-radius:15px;padding:15px 17px}
.st small{color:var(--mut);font-size:12px;text-transform:uppercase}
.st b{display:block;font-size:25px;margin-top:4px;font-family:Georgia,serif}
.grid{display:grid;grid-template-columns:345px 1fr;gap:20px;align-items:start}
@media(max-width:850px){.grid{grid-template-columns:1fr}}
.box{background:var(--card);border:1px solid var(--bd);border-radius:18px;padding:20px}
.box h2{margin:0 0 15px;font-family:Georgia,serif;font-size:20px}
.f{margin-bottom:12px}
label{display:block;font-size:13px;font-weight:600;margin-bottom:5px}
input,select,textarea{width:100%;padding:10px 12px;border:1px solid var(--bd);border-radius:11px;background:#fcf8f0;color:var(--ink);font-size:14px;font-family:inherit}
textarea{min-height:76px;resize:vertical}
.btn{border:none;border-radius:11px;padding:10px 14px;font-size:14px;font-weight:600;cursor:pointer}
.go{width:100%;background:var(--pri);color:#fffcf7}
.ed{background:#fcf8f0;color:var(--ink);border:1px solid var(--bd);padding:6px 11px;font-size:13px}
.rm{background:var(--nobg);color:var(--no);padding:6px 11px;font-size:13px}
.top{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px}
.q{max-width:225px;padding:7px 11px;font-size:13px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px}
.ch{border:1px solid var(--bd);background:#fcf8f0;color:var(--mut);border-radius:999px;padding:5px 12px;font-size:13px;cursor:pointer}
.ch.on{background:var(--pribg);color:var(--pri2);border-color:var(--pri);font-weight:600}
.bk{background:#fcf8f0;border:1px solid var(--bd);border-left:4px solid var(--pri);border-radius:14px;padding:15px 17px;margin-bottom:11px}
.bk-h{display:flex;justify-content:space-between;gap:10px}
.bk-t{margin:0;font-family:Georgia,serif;font-size:17px}
.bk-a{color:var(--mut);font-size:14px;margin-top:2px}
.tag{padding:4px 10px;border-radius:999px;font-size:12px;font-weight:600;white-space:nowrap}
.planned{background:#f3e8d2;color:#6e5128}
.reading{background:var(--goldbg);color:var(--gold)}
.completed{background:var(--okbg);color:var(--ok)}
.meta{margin-top:9px;font-size:13px;color:var(--mut)}
.note{margin-top:9px;padding-top:9px;border-top:1px dashed var(--bd);font-size:14px;white-space:pre-wrap}
.acts{display:flex;gap:8px;margin-top:11px}
.emp{text-align:center;padding:32px;color:var(--mut);border:1px dashed var(--bd);border-radius:14px;background:#fcf8f0}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>BookShelf Tracker</h1>
      <p class="sub">Уютный дневник книг, оценок и заметок</p>
    </div>
    <a class="btn-doc" href="/docs" target="_blank">API (/docs)</a>
  </header>
  <div class="stats">
    <div class="st"><small>Всего</small><b id="s0">0</b></div>
    <div class="st"><small>В планах</small><b id="s1">0</b></div>
    <div class="st"><small>Читаю</small><b id="s2">0</b></div>
    <div class="st"><small>Прочитано</small><b id="s3">0</b></div>
  </div>
  <div class="grid">
    <div class="box">
      <h2 id="ft">Новая запись</h2>
      <form id="f">
        <input type="hidden" id="bid"/>
        <div class="f"><label>Название *</label><input id="t" required maxlength="200"/></div>
        <div class="f"><label>Автор *</label><input id="a" required maxlength="150"/></div>
        <div class="f"><label>Статус</label>
          <select id="s">
            <option value="planned">В планах</option>
            <option value="reading">Читаю</option>
            <option value="completed">Прочитано</option>
          </select>
        </div>
        <div class="f"><label>Оценка (1-5)</label>
          <select id="r">
            <option value="">Без оценки</option>
            <option value="5">5</option><option value="4">4</option><option value="3">3</option>
            <option value="2">2</option><option value="1">1</option>
          </select>
        </div>
        <div class="f"><label>Заметки</label><textarea id="n"></textarea></div>
        <button class="btn go" type="submit" id="sub">Сохранить</button>
        <button class="btn ed" type="button" id="can" style="display:none;margin-top:8px;width:100%">Отмена</button>
      </form>
    </div>
    <div class="box">
      <div class="top">
        <h2 style="margin:0">Полка</h2>
        <input class="q" id="q" type="search" placeholder="Поиск..."/>
      </div>
      <div class="chips">
        <button class="ch on" data-f="all">Все</button>
        <button class="ch" data-f="planned">В планах</button>
        <button class="ch" data-f="reading">Читаю</button>
        <button class="ch" data-f="completed">Прочитано</button>
      </div>
      <div id="list"></div>
    </div>
  </div>
</div>
<script>
const L={planned:"В планах",reading:"Читаю",completed:"Прочитано"};
let books=[],flt="all",qv="";
const esc=x=>x?String(x).replace(/[&<>"']/g,m=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[m])):"";
function stats(){
  s0.textContent=books.length;
  s1.textContent=books.filter(b=>b.status==="planned").length;
  s2.textContent=books.filter(b=>b.status==="reading").length;
  s3.textContent=books.filter(b=>b.status==="completed").length;
}
function draw(){
  const qq=qv.trim().toLowerCase();
  const arr=books.filter(b=>(flt==="all"||b.status===flt)&&(!qq||b.title.toLowerCase().includes(qq)||b.author.toLowerCase().includes(qq)));
  if(!arr.length){list.innerHTML='<div class="emp">Книг пока нет</div>';return;}
  list.innerHTML=arr.map(b=>
    '<div class="bk"><div class="bk-h"><div><h3 class="bk-t">'+esc(b.title)+'</h3><div class="bk-a">'+esc(b.author)+'</div></div>'
    +'<span class="tag '+b.status+'">'+(L[b.status]||b.status)+'</span></div>'
    +'<div class="meta">#'+b.id+' · '+(b.rating?b.rating+"/5":"Без оценки")+'</div>'
    +(b.notes?'<div class="note">'+esc(b.notes)+'</div>':'')
    +'<div class="acts"><button class="btn ed" onclick="ed('+b.id+')">Изменить</button>'
    +'<button class="btn rm" onclick="rm('+b.id+')">Удалить</button></div></div>'
  ).join("");
}
async function load(){const res=await fetch("/books");if(res.ok){books=await res.json();stats();draw();}}
function rst(){bid.value="";f.reset();ft.textContent="Новая запись";sub.textContent="Сохранить";can.style.display="none";}
window.ed=id=>{const b=books.find(x=>x.id===id);if(!b)return;bid.value=b.id;t.value=b.title;a.value=b.author;s.value=b.status;r.value=b.rating??"";n.value=b.notes??"";ft.textContent="Изменить #"+b.id;sub.textContent="Сохранить";can.style.display="block";};
window.rm=async id=>{const res=await fetch("/books/"+id,{method:"DELETE"});if(res.status===204){if(bid.value===String(id))rst();load();}};
q.oninput=()=>{qv=q.value;draw();};
can.onclick=rst;
f.onsubmit=async e=>{
  e.preventDefault();
  const p={title:t.value.trim(),author:a.value.trim(),status:s.value,rating:r.value?Number(r.value):null,notes:n.value.trim()||null};
  const id=bid.value;
  const res=await fetch(id?"/books/"+id:"/books",{method:id?"PUT":"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(p)});
  if(res.ok){rst();load();}else{alert("Ошибка сохранения: "+res.status);}
};
document.querySelectorAll(".ch").forEach(el=>{
  el.onclick=()=>{document.querySelectorAll(".ch").forEach(x=>x.classList.remove("on"));el.classList.add("on");flt=el.dataset.f;draw();};
});
load();
</script>
</body>
</html>
"""

out = Path("app/templates/index.html")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding="utf-8")
print("UI_REBUILT_OK")