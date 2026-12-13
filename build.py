#!/usr/bin/env python3
"""골라줄게 링크 모음 페이지 생성: items.json -> index.html
사용: python3 build.py   (published=true 항목만, 최신 번호가 위로)
"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).parent
items = [i for i in json.loads((ROOT / "items.json").read_text(encoding="utf-8")) if i.get("published")]
items.sort(key=lambda i: i["no"], reverse=True)
e = html.escape

chips = "".join(f'<a class="chip" href="#n{e(i["no"])}">{e(i["no"])}</a>' for i in sorted(items, key=lambda i: i["no"]))

cards = []
for k, i in enumerate(items):
    thumb = (f'<img src="{e(i["img"])}" alt="" loading="lazy">' if i.get("img")
             else f'<span class="emoji">{e(i.get("emoji", "🛒"))}</span>')
    new = '<span class="new">NEW</span>' if k == 0 else ""
    desc = f'<p class="desc">{e(i["desc"])}</p>' if i.get("desc") else ""
    cards.append(f'''
  <article class="card" id="n{e(i["no"])}">
    <div class="thumb">{thumb}</div>
    <div class="body">
      <div class="top"><span class="no">{e(i["no"])}번</span>{new}</div>
      <h2>{e(i["name"])}</h2>{desc}
      <a class="btn" href="{e(i["link"])}" target="_blank" rel="nofollow sponsored noopener">쿠팡에서 보기 →</a>
    </div>
  </article>''')

page = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>골라줄게 · 영상 속 제품 모음</title>
<meta name="description" content="골라줄게 쇼츠에 나온 제품을 번호로 찾아보세요.">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Pretendard,-apple-system,sans-serif;background:#f4f4f5;color:#111;max-width:520px;margin:0 auto;padding-bottom:40px}}
header{{background:#111;color:#fff;padding:22px 20px 18px;text-align:center}}
header h1{{font-size:26px;font-weight:900}}
header h1 b{{color:#FFD400}}
header p{{font-size:14px;opacity:.8;margin-top:6px}}
.notice{{background:#fff8d6;font-size:12px;line-height:1.5;padding:10px 16px;color:#5b4a00}}
.chips{{display:flex;gap:8px;overflow-x:auto;padding:14px 16px 4px}}
.chip{{flex:none;min-width:44px;text-align:center;padding:8px 12px;border-radius:999px;background:#fff;border:1px solid #ddd;color:#111;text-decoration:none;font-weight:800;font-size:15px}}
.list{{padding:10px 16px;display:grid;gap:12px}}
.card{{display:flex;gap:14px;background:#fff;border-radius:16px;padding:12px;box-shadow:0 1px 3px rgba(0,0,0,.06);scroll-margin-top:12px}}
.card:target{{outline:3px solid #FFD400}}
.thumb{{flex:none;width:104px;height:104px;border-radius:12px;overflow:hidden;background:#f0f0f0;display:flex;align-items:center;justify-content:center}}
.thumb img{{width:100%;height:100%;object-fit:cover}}
.emoji{{font-size:46px}}
.body{{flex:1;min-width:0;display:flex;flex-direction:column}}
.top{{display:flex;gap:6px;align-items:center}}
.no{{background:#111;color:#FFD400;font-weight:900;font-size:13px;padding:3px 8px;border-radius:6px}}
.new{{background:#e11d48;color:#fff;font-weight:800;font-size:11px;padding:3px 6px;border-radius:6px}}
h2{{font-size:17px;font-weight:800;margin-top:6px}}
.desc{{font-size:13px;color:#555;margin-top:3px;line-height:1.4}}
.btn{{margin-top:auto;align-self:flex-start;background:#2563eb;color:#fff;text-decoration:none;font-weight:800;font-size:14px;padding:9px 14px;border-radius:10px;margin-top:10px}}
footer{{text-align:center;font-size:12px;color:#888;margin-top:18px;line-height:1.6}}
footer a{{color:#888}}
</style>
</head>
<body>
<header>
  <h1>골라<b>줄게</b></h1>
  <p>영상 속 제품, 번호로 찾아봐 👇</p>
</header>
<div class="notice">이 페이지는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. 가격·재고는 쿠팡에서 바뀔 수 있어요.</div>
<nav class="chips">{chips}</nav>
<main class="list">{"".join(cards)}
</main>
<footer>
  <a href="https://www.youtube.com/@gollajulge" target="_blank" rel="noopener">YouTube @gollajulge</a><br>
  구독하면 생활템 계속 골라줄게 🔔
</footer>
</body>
</html>
'''
(ROOT / "index.html").write_text(page, encoding="utf-8")
print(f"index.html 생성: {len(items)}개 항목")
