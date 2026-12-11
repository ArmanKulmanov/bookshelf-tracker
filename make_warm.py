from pathlib import Path
p = Path("app/templates/index.html")
p.parent.mkdir(parents=True, exist_ok=True)
s1 = '<!DOCTYPE html><html lang="ru"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/><title>BookShelf Tracker</title><style>'
s2 = ':root{--bg:#f8f2e6;--bg2:#efe5d2;--card:#fffcf7;--ink:#3b291c;--mut:#7c6754;--bd:#e6d7be;--pri:#c46238;--pri2:#a34d27;--pribg:#fcebe3;--gold:#b87a14;--goldbg:#fef4dc;--ok:#477356;--okbg:#e7f3eb;--no:#a8383b;--nobg:#fdeaea}*{box-sizing:border-box}'
s3 = 'body{margin:0;font-family:"Segoe UI",Tahoma,sans-serif;background:linear-gradient(180deg,#fbf7ef 0%,var(--bg) 45%,var(--bg2) 100%);min-height:100vh;color:var(--ink)}.wrap{max-width:1040px;margin:0 auto;padding:32px 20px 68px}'
s4 = 'header{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;margin-bottom:24px;padding:18px 22px;background:var(--card);border:1px solid var(--bd);border-radius:18px;box-shadow:0 10px 26px rgba(92,58,28,.07)}'
s5 = 'h1{margin:0;font-family:Georgia,"Times New Roman",serif;font-size:30px;color:var(--ink)}.sub{margin:4px 0 0;color:var(--mut);font-size:14px}.btn-doc{text-decoration:none;color:var(--pri2);background:var(--pribg);border:1px solid #ecc9b8;padding:9px 14px;border-radius:11px;font-weight:600;font-size:14px}'
s6 = '.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px;margin-bottom:22px}.st{background:var(--card);border:1px solid var(--bd);border-radius:15px;padding:15px 17px;box-shadow:0 8px 20px rgba(92,58,28,.05)}.st small{color:var(--mut);font-size:12px;text-transform:uppercase;letter-spacing:.04em}.st b{display:block;font-size:25px;margin-top:4px;font-family:Georgia,serif;color:var(--ink)}'
p.write_text(s1+s2+s3+s4+s5+s6, encoding="utf-8")
print("Part A OK")
