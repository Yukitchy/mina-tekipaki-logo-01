# python3 tools/build.py → index.html と 1/〜10/index.html。絵は out/ の ChatGPT 生成画像をそのまま使う
import html, json, os
U = 'https://yukitchy.github.io/mina-tekipaki-logo-01/'
NOTES = json.load(open('tools/notes.json'))  # {"1": ["名前", "違いの一言"], ...}
E = html.escape
CSS = '''*{box-sizing:border-box;margin:0}body{font:15px/1.7 "Inter","Hiragino Sans",system-ui,sans-serif;color:#111;background:#F1EFEA}
.wrap{max-width:1120px;margin:0 auto;padding:56px 24px 96px}h1{font-size:28px;letter-spacing:-.01em}.lead{color:#55514A;margin:8px 0 40px}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}@media(max-width:760px){.grid{grid-template-columns:minmax(0,1fr)}.wrap{padding:32px 16px 64px}}
.card{background:#F1EFEA;border:1px solid #D9D5CC;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.card a.hit{color:inherit;text-decoration:none}.lock{aspect-ratio:16/7;display:grid;place-items:center;padding:24px}.lock img{max-width:100%;max-height:100%;mix-blend-mode:multiply}.hdr img,.fav img{mix-blend-mode:multiply}
.meta{padding:0 24px 16px}.no{font:600 13px/1 "Inter",sans-serif;color:#D7261E}.name{font-size:17px;font-weight:700;margin:6px 0 2px}.note{color:#55514A;font-size:14px;text-wrap:pretty}
.hdr{margin:0 24px;border:1px solid #D9D5CC;border-radius:8px;display:flex;align-items:center;justify-content:space-between;height:60px;padding:0 16px}
.hdr img{height:36px;max-width:60%;object-fit:contain;object-position:left}.hdr nav{display:flex;gap:16px;font-size:13px;color:#55514A}@media(max-width:420px){.hdr nav span:nth-child(n+2){display:none}}
.fav{display:flex;align-items:center;gap:20px;padding:16px 24px 24px}.tab{display:flex;align-items:center;gap:8px;background:#E4E1DA;border-radius:8px 8px 0 0;padding:8px 14px;font-size:12px}
.tab img{width:16px;height:16px}.fav .s32{width:32px;height:32px}.fav .s60{width:60px;height:60px;border-radius:14px;border:1px solid #D9D5CC}.lbl{font-size:12px;color:#8A857C;padding:0 24px}
.solo .lock{aspect-ratio:auto;min-height:320px}.back{display:inline-block;margin-bottom:24px;color:#D7261E}'''
def head(t, d, url, og):
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(t)}</title><meta name="description" content="{E(d)}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{U}out/1-32.png"><style>{CSS}</style></head><body><div class="wrap">'''
def card(n, p, link=True):
    name, note = NOTES[str(n)]
    img = f'<div class="lock"><img src="{p}out/{n}-lockup.png" alt="案{n} {E(name)}"></div><div class="meta"><div class="no">案 {n}</div><div class="name">{E(name)}</div><div class="note">{E(note)}</div></div>'
    if link: img = f'<a class="hit" href="{n}/">{img}</a>'
    return f'''<section class="card">{img}<p class="lbl">ヘッダーに置いた時（高さ36px）</p>
<div class="hdr"><img src="{p}out/{n}-lockup.png" alt=""><nav><span>台帳</span><span>判断待ち</span><span>完了</span></nav></div>
<div class="fav"><span class="tab"><img src="{p}out/{n}-16.png" alt="">てきぱき</span><img class="s32" src="{p}out/{n}-32.png" alt=""><img class="s60" src="{p}out/{n}-180.png" alt=""></div>
<p class="lbl" style="padding-bottom:20px">ファビコン 16px / 32px / ホーム画面アイコン</p></section>'''
T = 'てきぱき ロゴ10案 | ChatGPT描き下ろし'
D = 'タスクコックピットの新しい名前「てきぱき」のロゴ10案。テキパキ動くゆるキャラ4案・文字のロゴ5案・アイコン1案を、すべてChatGPTの画像生成で描きました。'
open('index.html', 'w').write(head(T, D, U, U + 'out/board-og.jpg') +
  f'<h1>てきぱき ロゴ10案</h1><p class="lead">タスクコックピットの新しい名前のロゴです。案1〜4はテキパキ動くキャラと文字のセット、案5〜9は文字とマークのロゴ、案10はアイコンだけです。絵と文字はすべてChatGPTの画像生成のまま使っています。番号で選んでください。</p><div class="grid">' +
  ''.join(card(n, '') for n in range(1, 11)) + '</div></div></body></html>')
for n in range(1, 11):
    os.makedirs(str(n), exist_ok=True); name, note = NOTES[str(n)]
    open(f'{n}/index.html', 'w').write(head(f'案{n} {name} | てきぱき ロゴ', note, f'{U}{n}/', f'{U}out/{n}-og.jpg') +
      f'<a class="back" href="../">← 10案に戻る</a><div class="solo">{card(n, "../", False)}</div></div></body></html>')
print('built')
