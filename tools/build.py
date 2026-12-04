# てきぱき ロゴ10案。python3 tools/build.py → index.html
# 全部この中のSVGで新規に描いている（既存素材なし）
import html
U = 'https://yukitchy.github.io/mina-tekipaki-logo-01/'
P, K, R, W = '#F1EFEA', '#1A1A1A', '#D33A2C', '#FBFAF7'
GR, IN = '#2F6B4F', '#2A4D8F'   # 差し色（案6=緑・案10=藍）
E = html.escape
def S(w=4, c=K): return f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
JP = "font-family=\"'Noto Sans JP',sans-serif\" font-weight=\"900\""

def word(x, y=96, size=52, sub=True, c=K):
    s = f'<text x="{x}" y="{y}" {JP} font-size="{size}" fill="{c}" letter-spacing="-1">てきぱき</text>'
    if sub: s += f'<text x="{x+2}" y="{y+30}" font-family="Archivo" font-weight="700" font-size="15" letter-spacing="5" fill="{c}" opacity=".55">TEKIPAKI</text>'
    return s

L = []  # (タグ, 狙い, viewBox幅, 中身)

# 1 カードを抱えて走る紙カードくん
L.append(('キャラ', 'タスクカードの山を抱えて走る「カードくん」。前のめりの体とスピード線で、溜まった仕事を運び切る勢いを出す', 240, f'''
<ellipse cx="124" cy="148" rx="56" ry="5" fill="{K}" opacity=".12"/>
<path d="M26 72h32M14 90h40M28 108h24" fill="none" {S(4)}/>
<circle cx="76" cy="140" r="5" fill="none" {S(3)}/><circle cx="64" cy="133" r="3.5" fill="none" {S(3)}/>
<path d="M110 116L96 134L84 132M134 116L150 130L161 122" fill="none" {S(5)}/>
<g transform="rotate(10 120 84)"><rect x="92" y="44" width="58" height="76" rx="8" fill="{W}" {S()}/>
<path d="M92 58h58" {S(4, R)}/>
<circle cx="110" cy="80" r="3.8" fill="{K}"/><circle cx="132" cy="80" r="3.8" fill="{K}"/>
<ellipse cx="102" cy="91" rx="5" ry="3" fill="{R}" opacity=".45"/><ellipse cx="140" cy="91" rx="5" ry="3" fill="{R}" opacity=".45"/>
<path d="M115 90q6 6 12 0" fill="none" {S(3.5)}/></g>
<path d="M146 76l16-4" fill="none" {S(4.5)}/>
<rect x="154" y="74" width="50" height="28" rx="4" fill="{W}" {S(3.5)}/>
<rect x="158" y="62" width="50" height="28" rx="4" fill="{W}" {S(3.5)}/>
<rect x="162" y="50" width="50" height="28" rx="4" fill="{W}" {S(3.5)}/>
<path d="M176 64l6 6 12-12" fill="none" {S(4.5, R)}/>
<path d="M144 100l18-6" fill="none" {S(4.5)}/>'''))

# 2 チェックを次々つける赤玉
L.append(('キャラ', '赤い玉の「ぱきちゃん」が鉛筆でチェック欄を上から順に埋めていく。2つ済み・3つ目を今つけている途中のコマ', 240, f'''
<ellipse cx="88" cy="150" rx="24" ry="4" fill="{K}" opacity=".12"/>
''' + ''.join(f'<rect x="150" y="{y}" width="26" height="26" rx="5" fill="{W}" {S(4)}/><rect x="186" y="{y+10}" width="{w}" height="6" rx="3" fill="{K}" opacity=".22"/>' for y, w in ((24, 38), (62, 30), (100, 36))) + f'''
<path d="M155 37l6 6 11-13M155 75l6 6 11-13" fill="none" {S(4.5)}/><path d="M155 113l5 5" fill="none" {S(4.5)}/>
<path d="M60 78q-14-8-10-24" fill="none" {S(4.5)}/><circle cx="50" cy="52" r="4.5" fill="{K}"/>
<circle cx="88" cy="94" r="34" fill="{R}" {S(4)}/>
<path d="M67 80q4-10 14-14" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="4.5" stroke-linecap="round"/>
<circle cx="80" cy="90" r="3.8" fill="{K}"/><circle cx="100" cy="90" r="3.8" fill="{K}"/>
<path d="M83 101q7 9 14 0z" fill="{K}" {S(3)}/>
<path d="M74 128l-2 8M102 128l2 8" fill="none" {S(5)}/>
<path d="M120 98l10-4" fill="none" {S(4.5)}/>
<path d="M126 86L150 112" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="butt"/>
<path d="M146.8 115L153.2 109L158 118Z" fill="{K}"/>
<path d="M126 86l-4-4" stroke="{K}" stroke-width="9" stroke-linecap="round" opacity=".55"/>'''))

# 3 はんこくん
def zumi(cx, done=True):
    if not done: return f'<circle cx="{cx}" cy="133" r="12" fill="none" stroke="{K}" stroke-width="2.5" stroke-dasharray="4 4" opacity=".35"/>'
    return f'<circle cx="{cx}" cy="133" r="12" fill="none" {S(3, R)}/><text x="{cx}" y="138.5" text-anchor="middle" {JP} font-size="14" fill="{R}">済</text>'
L.append(('キャラ', '判子の「はんこくん」が「済」をポンポン押して進む。日本の事務仕事の「片付いた」を一番短く言える絵', 240, f'''
<rect x="14" y="118" width="212" height="30" rx="3" fill="{W}" {S(3)}/>
{zumi(40)}{zumi(95)}{zumi(205, False)}
<path d="M116 108l-12-7M184 108l12-7M114 98l-10-2M186 98l10-2" fill="none" {S(3.5)}/>
<path d="M132 76l-12 14M168 76l12 14" fill="none" {S(4.5)}/>
<rect x="128" y="46" width="44" height="60" rx="14" fill="{W}" {S()}/>
<circle cx="150" cy="34" r="14" fill="{K}"/>
<rect x="124" y="100" width="52" height="16" rx="4" fill="{R}" {S()}/>
<path d="M137 66l7 4-7 4M163 66l-7 4 7 4" fill="none" {S(3.5)}/>
<ellipse cx="136" cy="82" rx="4.5" ry="2.6" fill="{R}" opacity=".45"/><ellipse cx="164" cy="82" rx="4.5" ry="2.6" fill="{R}" opacity=".45"/>
<path d="M145 86q5-5 10 0" fill="none" {S(3.5)}/>'''))

# 4 付箋さん＋ロゴのセット
L.append(('キャラ＋文字', '赤い付箋の「ふせんさん」が腕を振ってキビキビ行進。キャラと「てきぱき」を横に並べたセット', 480, f'''
<ellipse cx="114" cy="142" rx="46" ry="5" fill="{K}" opacity=".12"/>
<path d="M44 46l-8-8M40 62h-12M46 30l-4-10" fill="none" {S(3.5)}/>
<path d="M102 100l-10 24h-9M126 100l12 22h9" fill="none" {S(5)}/>
<path d="M80 72q-14 6-18 20M148 68q14-2 20-14" fill="none" {S(4.5)}/>
<circle cx="62" cy="94" r="4.5" fill="{K}"/><circle cx="169" cy="52" r="4.5" fill="{K}"/>
<g transform="rotate(-5 114 66)"><path d="M80 30h70v56l-14 14H80z" fill="{R}" {S()}/>
<path d="M136 100V86h14" fill="{W}" {S(3.5)}/>
<path d="M95 50l9 3M134 50l-9 3" fill="none" {S(3.5)}/>
<circle cx="102" cy="62" r="3.8" fill="{K}"/><circle cx="126" cy="62" r="3.8" fill="{K}"/>
<path d="M108 73q6 6 12 0" fill="none" {S(3.5)}/></g>
{word(212)}'''))

# 5 「て」の書き終わりがチェック
L.append(('文字モチーフ', '「て」の一画目を黒、二画目を赤のひと筆に。チェックを書く手の勢いで払う。小さくしても形が残るアプリアイコン型', 240, f'''
<rect x="48" y="8" width="144" height="144" rx="30" fill="{K}"/>
<path d="M76 54L166 44" fill="none" stroke="{P}" stroke-width="17" stroke-linecap="round"/>
<path d="M126 50C94 64 78 88 84 106C90 124 116 130 150 122" fill="none" stroke="{R}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>'''))

# 6 積んだカードが1枚ずつ片付く（緑）
L.append(('アイコン＋文字', '積まれたカードの一番上が「済」で飛んでいく。処理が進む様子をアイコンにした。差し色は緑', 480, f'''
<rect x="44" y="102" width="112" height="30" rx="7" fill="{W}" {S()}/>
<rect x="44" y="72" width="112" height="30" rx="7" fill="{W}" {S()}/>
<g transform="rotate(-14 150 50)"><rect x="70" y="34" width="112" height="30" rx="7" fill="{GR}" {S()}/>
<path d="M114 49l7 7 14-14" fill="none" {S(5, W)}/></g>
<path d="M18 50h30M10 64h28" fill="none" {S(4, GR)}/>
{word(212, c=K)}'''))

# 7 テキパキ（斜体カタカナ）
L.append(('タイプ', 'カタカナ「テキパキ」を極太で前傾させ、頭に赤い3本線。4文字の角ばった形でキビキビ感を出す', 480, f'''
<path d="M24 60h40M14 80h46M28 100h30" fill="none" {S(6, R)}/>
<g transform="skewX(-12)"><text x="96" y="108" {JP} font-size="78" fill="{K}" letter-spacing="-4">テキパキ</text></g>'''))

# 8 tekipaki（iの点がチェック欄）
L.append(('タイプ', 'ローマ字「tekipaki」を幅広の極太で。2つの i の点を赤い四角にし、片方にだけチェックを入れて「進行中」を表す', 480, f'''
<text class="dots8" x="240" y="112" text-anchor="middle" font-family="Archivo" font-weight="900" font-stretch="125%" font-size="86" fill="{K}" letter-spacing="-3">tekıpakı</text>'''))

# 9 てきぱき（半濁点を赤丸に）
L.append(('タイプ', 'ひらがな「てきぱき」を太い角ゴシックで詰めて組み、ぱの半濁点だけ赤丸に。一番静かで長く使える案', 480, f'''
<text class="dots9" x="240" y="114" text-anchor="middle" font-family="'Zen Kaku Gothic New'" font-weight="900" font-size="88" fill="{K}" letter-spacing="-6">てきはき</text>'''))

# 10 ストップウォッチの針がチェック（藍）
L.append(('アイコン＋文字', 'ストップウォッチの針をチェックマークに。「速く・確実に終わる」を1つの記号で。差し色は藍', 480, f'''
<path d="M14 70h22M8 88h26M16 106h18" fill="none" {S(4, IN)}/>
<rect x="104" y="14" width="24" height="12" rx="3" fill="{K}"/><path d="M116 26v8M156 40l8-8" fill="none" {S(6)}/>
<circle cx="116" cy="88" r="52" fill="{W}" {S(7)}/>
<path d="M116 44v8M116 124v8M72 88h8M152 88h8" fill="none" {S(4)}/>
<path d="M92 88l18 18 32-38" fill="none" {S(13, IN)}/>
{word(212)}'''))

def svg(i, vw, body, cls='lg', vb=None):
    return f'<svg class="{cls}" viewBox="{vb or f'0 0 {vw} 160'}" role="img" aria-label="案{i}">{body}</svg>'

cards = ''
for i, (tag, aim, vw, body) in enumerate(L, 1):
    cards += f'''<article class="card{' w' if vw == 480 else ''}" id="a{i}">
<header><b>{i:02d}</b><span>{E(tag)}</span></header>
<div class="stage">{svg(i, vw, body)}</div>
<div class="use"><div class="bar">{svg(i, vw, body, 'hd')}<i>今日のタスク 12</i></div>{'' if i in (7, 8, 9) else '<div class="fav">' + svg(i, vw, body, 'fv', '0 0 200 160' if vw == 480 else '0 0 240 160') + '</div>'}</div>
<p>{E(aim)}</p></article>'''

T = 'てきぱき ロゴ10案'
D = 'タスクコックピットの新しい名前「てきぱき」のロゴ候補10案。キャラ4案・文字モチーフ・タイプロゴ。'
page = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T}</title><meta property="og:title" content="{T}"><meta property="og:description" content="{D}">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}shots/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,{E('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160"><rect width="160" height="160" rx="32" fill="#1A1A1A"/><path d="M28 54L148 42" stroke="#F1EFEA" stroke-width="20" stroke-linecap="round"/><path d="M112 50C72 68 56 92 64 114C70 132 98 134 136 106" fill="none" stroke="#D33A2C" stroke-width="20" stroke-linecap="round"/></svg>').replace('#', '%23')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;700;900&family=Zen+Kaku+Gothic+New:wght@900&display=swap" rel="stylesheet">
<style>
:root{{--p:{P};--k:{K};--r:{R}}}
*{{box-sizing:border-box;margin:0}}
body{{background:var(--p);color:var(--k);font:15px/1.75 'Noto Sans JP',sans-serif;padding:56px 32px 80px}}
.top{{max-width:1200px;margin:0 auto 40px;border-bottom:3px solid var(--k);padding-bottom:20px;display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap}}
h1{{font-size:34px;font-weight:900;letter-spacing:-.5px;line-height:1.2}}
.top p{{font-size:14px;opacity:.7}}
.grid{{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:repeat(2,1fr);gap:28px}}
.card{{background:#fff;border:2px solid var(--k);border-radius:6px;display:flex;flex-direction:column}}
.card header{{display:flex;align-items:center;gap:12px;padding:14px 20px;border-bottom:1px solid #0002}}
.card header b{{font:900 22px Archivo;font-stretch:110%}}
.card header span{{font-size:12px;font-weight:700;border:1.5px solid var(--k);border-radius:99px;padding:0 10px;line-height:22px}}
.stage{{background:var(--p);margin:16px;border-radius:4px;aspect-ratio:2/1;display:grid;place-items:center;padding:20px}}
.stage svg{{width:100%;height:100%}}
.use{{display:flex;gap:12px;margin:0 16px;align-items:stretch}}
.bar{{flex:1;display:flex;align-items:center;justify-content:space-between;gap:12px;border:1px solid #0002;border-radius:4px;padding:8px 14px;background:var(--p)}}
.bar svg{{height:34px;width:auto;max-width:70%}}
.bar i{{font-style:normal;font-size:12px;opacity:.55;white-space:nowrap}}
.fav{{width:52px;border:1px solid #0002;border-radius:4px;display:grid;place-items:center;background:var(--p)}}
.fav svg{{width:40px;height:40px}}
.card p{{padding:14px 20px 20px;font-size:14px}}
.run .lg{{animation:bob .5s steps(2) infinite}}
@keyframes bob{{50%{{transform:translateY(-3px)}}}}
@media (prefers-reduced-motion:reduce){{.run .lg{{animation:none}}}}
@media (max-width:760px){{body{{padding:32px 16px 56px}}.grid{{grid-template-columns:1fr;gap:20px}}h1{{font-size:26px}}}}
body.og{{padding:0;overflow:hidden}}
</style></head><body>
<div class="top"><div><h1>{T}</h1><p>キャラ（01〜04）／文字モチーフ（05）／アイコン＋文字（06・10）／タイプ（07〜09）</p></div>
<p>赤瀬ミナ　2026-12-04　紙色 {P}・黒・赤</p></div>
<main class="grid">{cards}</main>
<script>
// iの点（案8）と半濁点（案9）は文字の実寸から位置を出す
document.fonts.ready.then(()=>{{const ns='http://www.w3.org/2000/svg';
const add=(t,tag,a)=>{{const e=document.createElementNS(ns,tag);for(const k in a)e.setAttribute(k,a[k]);t.parentNode.appendChild(e);return e}};
document.querySelectorAll('.dots8').forEach(t=>{{[3,7].forEach((ix,n)=>{{const b=t.getExtentOfChar(ix),s=15,x=b.x+b.width/2-s/2-1,y=b.y+b.height*.12;
 add(t,'rect',{{x,y,width:s,height:s,rx:2,fill:'{R}'}});if(!n)add(t,'path',{{d:`M${{x+3.5}} ${{y+7.5}}l3 3 5-6`,fill:'none',stroke:'#fff','stroke-width':2.6,'stroke-linecap':'round','stroke-linejoin':'round'}})}})}});
document.querySelectorAll('.dots9').forEach(t=>{{const b=t.getExtentOfChar(2),r=b.height*.075;
 add(t,'circle',{{cx:b.x+b.width*.80,cy:b.y+b.height*.20,r,fill:'none',stroke:'{R}','stroke-width':r*.62}})}});
[1,2,3,4].forEach(i=>document.getElementById('a'+i).classList.add('run'));}});
</script></body></html>'''
open('index.html', 'w').write(page)
print('ok', len(L))
