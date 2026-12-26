#!/usr/bin/env python3
"""draft.html（1ページ版）から、複数ページ版を site/ に書き出す。"""
import re, pathlib
R = pathlib.Path(__file__).parent
d = (R / 'draft.html').read_text()
def between(a, b, s=d, i=0):
    x = s.index(a, i) + len(a); return s[x:s.index(b, x)]
def sec(i):
    x = d.index('<section class="', d.index('id="%s"' % i) - 60); return d[x:d.index('</section>', x) + 10]
css = between('<style>', '</style>')
defs = between('</head><body>', '<header class="bar">')
js = between('<script>\n', '</script>') + '\nsafe(function(){' + between('<script>{', '}</script>').replace("const f=document.getElementById('form'),m=document.getElementById('msg');", "const f=document.getElementById('form'),m=document.getElementById('msg');if(!f)return;") + '});\n'
mq = '<div class="mq" aria-hidden="true">' + between('<div class="mq" aria-hidden="true">', '\n\n<section')

SV = [dict(k='sales', n='統合型営業支援', en='SALES', lead='集客から商談、営業組織づくりまで一体で支援します。', card='戦略策定から集客・営業実行・組織構築まで一括支援。',
  pr=['営業の人手が足りない', '見込み客が集まらない', '営業が個人の力に頼っていて、仕組みになっていない'],
  gr=[('集客・戦略', ['営業戦略', 'DM・テレアポ', 'SNS・WEB広告']), ('商談・成約', ['インサイドセールス', '商談代行', 'クロージング代行']), ('組織づくり', ['営業研修・育成', '数値管理・分析', '営業組織の構築'])],
  st=['戦略策定', '集客', '営業実行', '組織構築'], fee='成果報酬、固定報酬、固定＋成果報酬、コンサルティングの中から、内容に合わせてご提案します。',
  rel=[('ai', '提案書の下書きやリストの整理をAIに任せて、商談に使える時間を増やします。'), ('bpo', '見積や契約まわりの事務を代行し、営業担当が商談に集中できるようにします。'), ('store', '営業の仕組みを使って、店舗の集客を伸ばします。')]),
 dict(k='ai', n='AIコンサルティング', en='AI', lead='AIの導入・開発から、運用と人材育成まで支援します。', card='AIの導入・開発から運用・人材育成まで一括支援。',
  pr=['AIを入れたいが、何から始めるか決まっていない', '導入したものの、社内で使われていない', '手作業が多く、自動化できるところを知りたい'],
  gr=[('診断', ['業務分析', 'AI活用診断', '改善すべき業務の整理']), ('導入・開発', ['生成AIの導入', '業務の自動化', 'システム連携']), ('運用・育成', ['研修', '継続的な顧問', '保守'])],
  st=['導入', '開発', '運用', '人材育成'], fee='導入・開発の費用と、その後の継続的な顧問・保守の費用をいただく形です。',
  rel=[('sales', '提案書の下書きやリストの整理をAIに任せて、商談に使える時間を増やします。'), ('bpo', 'AIで効率化できる作業はAIに任せ、残る業務は代行でお引き受けします。'), ('store', '売上データの分析や問い合わせ対応にAIを使い、店舗運営の手間を減らします。')]),
 dict(k='bpo', n='BPO（業務代行）', en='BPO', lead='バックオフィスから制作、システム運用まで代行します。', card='バックオフィスから制作・システム運用まで一括代行。',
  pr=['事務や経理に手を取られて、本業が進まない', '採用や制作を任せられる人が社内にいない', '人を雇うほどの量ではないが、手が足りない'],
  gr=[('バックオフィス', ['事務', '経理', '採用']), ('制作・発信', ['SNS', 'WEB', '制作']), ('顧客対応・運用', ['CS', 'システム運用'])],
  st=['バックオフィス', '制作', 'システム運用'], fee='時間課金です。月ごとの時間数を決めてご契約いただきます。',
  rel=[('sales', '見積や契約まわりの事務を代行し、営業担当が商談に集中できるようにします。'), ('ai', 'AIで効率化できる作業はAIに任せ、残る業務は代行でお引き受けします。'), ('store', '経理や採用などの事務を代行し、店舗スタッフが接客に専念できるようにします。')]),
 dict(k='store', n='店舗開発・運営', en='STORE', lead='店舗の企画・開発から出店、運営、多店舗展開まで対応します。', card='店舗の企画・開発から出店・運営・多店舗展開まで対応。',
  pr=['新しく出店したい', '店舗を増やしたい', '店舗ごとに運営のやり方がばらついている'],
  gr=[('企画・開発', ['店舗の企画', '商品・ブランドづくり']), ('出店・運営', ['出店準備', '店舗運営', '運営の標準化']), ('展開', ['多店舗展開'])],
  st=['企画', '開発', '出店', '運営', '多店舗展開'], fee='内容をうかがったうえでご提案します。',
  rel=[('sales', '営業の仕組みを使って、店舗の集客を伸ばします。'), ('ai', '売上データの分析や問い合わせ対応にAIを使い、店舗運営の手間を減らします。'), ('bpo', '経理や採用などの事務を代行し、店舗スタッフが接客に専念できるようにします。')])]
BY = {s['k']: s for s in SV}
NAV = [('service.html', '事業内容'), ('works.html', '実績'), ('company.html', '会社概要')]
BRAND = '<svg viewBox="65 65 765 615" aria-hidden="true"><use href="#mk" x="65" y="65" width="765" height="615"/></svg>XEN<small>株式会社</small>'

def page(fn, title, desc, body, cur=''):
    def a(h, t, c=''): return '<a%s href="%s"%s>%s</a>' % (c, h, ' aria-current="page"' if h == cur else '', t)
    nav = ''.join(a(h, t) for h, t in NAV)
    head = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<title>{title}</title>
<meta name="claude:search" content="XEN株式会社のコーポレートサイト案（複数ページ版）。トップ、事業内容、4事業の詳細、実績、会社概要、お問い合わせの各ページ。">
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="only light">
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@700&family=Unbounded:wght@300;500;700&family=Zen+Kaku+Gothic+New:wght@500;700;900&display=swap">
<link rel="stylesheet" href="assets/site.css">
</head><body>{defs}<header class="bar"><div class="in">
<a class="brand" href="index.html" aria-label="XEN株式会社 トップページへ">{BRAND}</a>
<nav class="nav" aria-label="メニュー">{nav}{a('contact.html', 'お問い合わせ', ' class="cta"')}</nav>
<details class="menu"><summary aria-label="メニューを開く">メニュー<i></i></summary><ul><li>{a('index.html', 'トップ')}</li>{''.join('<li>%s</li>' % a(h, t) for h, t in NAV)}<li>{a('contact.html', 'お問い合わせ')}</li></ul></details>
</div><div id="prog" aria-hidden="true"></div></header>
<main>
'''
    foot = f'''</main>
<footer><div class="in ft">
<div><a class="brand" href="index.html">{BRAND}</a>
<address>〒900-0015 沖縄県那覇市久茂地2-2-2 <span class="nw">タイムスビル2F</span><br><a href="tel:07038033949">070-3803-3949</a>　<a href="mailto:info@x-en.jp">info@x-en.jp</a></address></div>
<ul><li><a href="service.html">事業内容</a></li>{''.join('<li><a href="service-%s.html">%s</a></li>' % (s['k'], s['n']) for s in SV)}<li><a href="works.html">実績</a></li><li><a href="company.html">会社概要</a></li><li><a href="contact.html">お問い合わせ</a></li></ul>
<p class="cp">© 2026 XEN Inc.</p></div>
<p class="word" aria-hidden="true">XEN</p></footer>
<script src="assets/site.js"></script>
</body></html>
'''
    (R / 'site' / fn).write_text(head + body + foot)

STARS = between('<svg class="stars"', '</svg>')
def phero(en, h1, lead='', crumbs=()):
    bc = ''.join('<a href="%s">%s</a><i aria-hidden="true">/</i>' % c for c in (('index.html', 'トップ'),) + tuple(crumbs))
    return f'''<section class="ph"><div class="sky" aria-hidden="true"><svg class="stars"{STARS}</svg></div>
<div class="in"><nav class="bc" aria-label="現在の場所">{bc}<span>{h1}</span></nav>
<p class="tag" aria-hidden="true">{en}</p><h1>{h1}</h1>{'<p class="pl">%s</p>' % lead if lead else ''}</div></section>
'''
CTA = '''<section class="band"><div class="in"><div><h2>まずはお気軽にご相談ください</h2><p>どの事業に当てはまるか分からない段階でも大丈夫です。</p></div><a class="btn" href="contact.html">お問い合わせ<i aria-hidden="true">→</i></a></div></section>
'''
def more(h, t): return '<p class="more"><a class="btn%s" href="%s">%s<i aria-hidden="true">→</i></a></p>'
def btn(h, t, c=''): return '<a class="btn%s" href="%s">%s<i aria-hidden="true">→</i></a>' % (c, h, t)
def nohd(s): return re.sub(r'<span class="ghost".*?</span>\n', '', re.sub(r'<div class="hd">.*?</div>\n?', '', s, count=1, flags=re.S), count=1).replace('class="sec', 'class="sec flat', 1)
def trk(st): return '<div class="trk"><ol style="--n:%d">%s</ol></div>' % (len(st), ''.join('<li><i aria-hidden="true">0%d</i><b>%s</b></li>' % (i + 1, x) for i, x in enumerate(st)))

# ---- トップ ----
hero = sec('top')
for i, s in enumerate(SV): hero = hero.replace('href="#s%d"' % (i + 1), 'href="service-%s.html"' % s['k'])
svc = sec('service')
svc = re.sub(r'<ul class="items">.*?</ul>', '', svc); svc = re.sub(r'<p class="fee">.*?</p>', '', svc)
for i, s in enumerate(SV): svc = svc.replace('</p></div>\n<div class="trk">', '</p><p class="lk"><a href="service-%s.html">詳しく見る<i aria-hidden="true">→</i></a></p></div>\n<div class="trk">' % s['k'], 1) if False else svc
parts = svc.split('</p></div>\n<div class="trk">'); assert len(parts) == 5
svc = ''.join(p + ('</p><p class="lk"><a href="service-%s.html">詳しく見る<i aria-hidden="true">→</i></a></p></div>\n<div class="trk">' % SV[i]['k'] if i < 4 else '') for i, p in enumerate(parts))
wk = sec('works'); wk = wk[:wk.index('<ul class="cases">')] + '<p class="more">' + btn('works.html', '実績を見る', ' ln') + '</p></div></section>'
page('index.html', 'XEN株式会社', 'XEN株式会社は、統合型営業支援、AIコンサルティング、BPO（業務代行）、店舗開発・運営を一括でお引き受けします。',
     hero + '\n' + svc + '\n' + mq + '\n' + sec('mix') + '\n' + sec('cross') + '\n' + wk + '\n' + CTA, 'index.html')

# ---- 事業内容 ----
full = sec('service'); parts = full.split('</p></div>\n<div class="trk">')
full = ''.join(p + ('</p><p class="lk"><a href="service-%s.html">詳しく見る<i aria-hidden="true">→</i></a></p></div>\n<div class="trk">' % SV[i]['k'] if i < 4 else '') for i, p in enumerate(parts))
page('service.html', '事業内容｜XEN株式会社', 'XEN株式会社の4つの事業（統合型営業支援、AIコンサルティング、BPO、店舗開発・運営）のご案内です。',
     phero('SERVICE', '事業内容', '4つの事業とも、計画づくりから日々の運用まで一括でお引き受けします。') + nohd(full).replace('sec flat dark', 'sec flat dark tight') + '\n' + sec('cross') + '\n' + sec('flow') + '\n' + CTA, 'service.html')

# ---- 事業の詳細 ----
for i, s in enumerate(SV):
    b = phero('SERVICE 0%d' % (i + 1), s['n'], s['lead'], (('service.html', '事業内容'),))
    b += '<section class="sec flat"><div class="in sp"><div class="hd"><p class="tag" aria-hidden="true">FOR</p><h2>こんなときに</h2></div><ul class="pr">%s</ul></div></section>\n' % ''.join('<li>%s</li>' % x for x in s['pr'])
    b += '<section class="sec flat dark"><div class="in"><div class="hd"><p class="tag" aria-hidden="true">WHAT WE DO</p><h2>支援内容</h2><p>%s</p></div><ul class="gr">%s</ul></div></section>\n' % (
        s['card'], ''.join('<li><h3><i aria-hidden="true">0%d</i>%s</h3><ul>%s</ul></li>' % (j + 1, g, ''.join('<li>%s</li>' % x for x in l)) for j, (g, l) in enumerate(s['gr'])))
    b += '<section class="sec flat"><div class="in sp"><div class="hd"><p class="tag" aria-hidden="true">FEE</p><h2>料金の形</h2></div><p class="feeb">%s</p></div></section>\n' % s['fee']
    b += '<section class="sec flat co"><div class="in"><div class="hd"><p class="tag" aria-hidden="true">CROSS</p><h2>ほかの事業との組み合わせ</h2></div><ul class="rels">%s</ul></div></section>\n' % ''.join(
        '<li><a href="service-%s.html"><h3>%s<i aria-hidden="true">×</i>%s</h3><p>%s</p><span aria-hidden="true">→</span></a></li>' % (k, s['n'], BY[k]['n'], t) for k, t in s['rel'])
    page('service-%s.html' % s['k'], '%s｜XEN株式会社' % s['n'], 'XEN株式会社の%s。%s' % (s['n'], s['lead']), b + CTA, 'service.html')

# ---- 実績 ----
w = sec('works').replace('<div class="hd"><p class="tag" aria-hidden="true">WORKS</p><h2>実績</h2>', '<div class="hd">')
w = re.sub(r'<span class="ghost".*?</span>\n', '', w, count=1).replace('class="sec"', 'class="sec flat"', 1)
page('works.html', '実績｜XEN株式会社', 'XEN株式会社の実績のご紹介です。', phero('WORKS', '実績') + w + '\n' + CTA, 'works.html')

# ---- 会社概要 ----
co = nohd(sec('company').replace('<div><div class="hd"><p class="tag" aria-hidden="true">COMPANY</p><h2>会社概要</h2></div>\n', '<div><div class="hd"><p class="tag" aria-hidden="true">OUTLINE</p><h2>会社情報</h2></div>\n'))
co = sec('company').replace('<h2>会社概要</h2>', '<h2>会社情報</h2>').replace('aria-hidden="true">COMPANY</p>', 'aria-hidden="true">OUTLINE</p>')
co = re.sub(r'<span class="ghost".*?</span>\n', '', co, count=1).replace('class="sec co"', 'class="sec flat co"', 1)
co = co.replace('<span class="nw">タイムスビル2F</span></dd>', '<span class="nw">タイムスビル2F</span><br><a href="https://www.google.com/maps/search/?api=1&amp;query=%E6%B2%96%E7%B8%84%E7%9C%8C%E9%82%A3%E8%A6%87%E5%B8%82%E4%B9%85%E8%8C%82%E5%9C%B02-2-2" target="_blank" rel="noopener">地図を開く</a></dd>', 1)
msg = '''<section class="sec flat"><div class="in sp"><div class="hd"><p class="tag" aria-hidden="true">MESSAGE</p><h2>代表メッセージ</h2><p class="note">この欄は仮置きです。公開前に代表の言葉へ差し替えます。</p></div>
<div class="msg"><p class="ph-t">代表メッセージを入れる欄（会社を立ち上げた理由、大切にしていること、お客様への約束など）</p><p class="sign">代表取締役<b>佐久田 樹</b></p></div></div></section>
<section class="sec flat dark"><div class="in sp"><div class="hd"><p class="tag" aria-hidden="true">NAME</p><h2>社名の由来</h2></div>
<div class="nm"><p class="eq"><b>X</b><span>可能性</span><i aria-hidden="true">×</i><b>EN</b><span>円・縁</span></p><p>社名のXは「可能性」、ENは「円」と「縁」を表しています。人とのご縁を大切にしながら、可能性を広げていく会社でありたいと考えています。</p></div></div></section>
'''
page('company.html', '会社概要｜XEN株式会社', 'XEN株式会社の会社概要です。', phero('COMPANY', '会社概要') + msg + co + '\n' + CTA, 'company.html')

# ---- お問い合わせ ----
ct = sec('contact').replace('<h2>お問い合わせ</h2>', '<h2>ご連絡先</h2>')
ct = re.sub(r'<span class="ghost".*?</span>\n', '', ct, count=1).replace('class="sec ct"', 'class="sec flat ct"', 1)
page('contact.html', 'お問い合わせ｜XEN株式会社', 'XEN株式会社へのお問い合わせはこちらから。', phero('CONTACT', 'お問い合わせ') + ct, 'contact.html')

css += '''
/* ---------- 複数ページ版で足したもの ---------- */
.nav a[aria-current]:not(.cta)::after{transform:scaleX(1)}
.sec.flat{padding-block:clamp(64px,8vw,120px)}
.sec.flat.tight{padding-top:clamp(8px,2vw,24px)}
.ph{position:relative;background:var(--ink);color:#fff;padding-block:calc(64px + clamp(40px,6vw,88px)) clamp(48px,6vw,88px);overflow:clip;isolation:isolate;--tc:#c3ccff;
 background-image:radial-gradient(60% 90% at 80% 100%,rgba(46,68,190,.55),rgba(7,13,31,0) 70%),linear-gradient(180deg,#050a1c,#0c1a45)}
.ph .sky::after{height:60%;opacity:.5}
.ph h1{font:900 clamp(34px,5.6vw,76px)/1.25 var(--jp);white-space:normal;letter-spacing:.01em;margin-top:14px}
.ph .pl{font-size:clamp(16px,1.5vw,20px);color:rgba(255,255,255,.88);margin-top:18px;max-width:34em}
.bc{display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px;font-size:13px;color:rgba(255,255,255,.7);margin-bottom:clamp(28px,4vw,56px)}
.bc a{display:inline-flex;align-items:center;min-height:44px;text-underline-offset:4px}.bc i{font-style:normal;opacity:.5}
.btn{display:inline-flex;align-items:center;justify-content:space-between;gap:28px;min-height:60px;padding:0 28px;font-weight:900;font-size:17px;text-decoration:none;background:#fff;color:var(--ink);transition:background .3s,color .3s}
.btn i{font:300 22px/1 var(--en);font-style:normal;transition:transform .35s var(--ease)}.btn:hover{background:var(--gold)}.btn:hover i{transform:translateX(8px)}
.btn.ln{background:var(--navy);color:#fff}.btn.ln:hover{background:var(--blue)}
.more{margin-top:clamp(28px,4vw,48px)}
.lk{grid-column:2;margin-top:10px}.lk a{display:inline-flex;align-items:center;gap:12px;min-height:44px;font-weight:700;text-decoration:none;border-bottom:1px solid var(--gold)}.lk a i{font:300 18px/1 var(--en);font-style:normal;color:var(--gold);transition:transform .3s var(--ease)}.lk a:hover i{transform:translateX(6px)}
.band{background:var(--blue);color:#fff;padding-block:clamp(48px,6vw,88px)}
.band .in{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:24px 40px}
.band h2{font-size:clamp(24px,3.2vw,42px)}.band p{color:rgba(255,255,255,.86);margin-top:6px}
.sp{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:28px clamp(32px,6vw,96px);align-items:start}
.sp h2,.rels~h2{font-size:clamp(26px,3.2vw,42px)}
.pr{border-top:2px solid var(--navy)}.pr li{position:relative;padding:clamp(16px,2vw,24px) 0 clamp(16px,2vw,24px) 44px;border-bottom:1px solid var(--line);font-size:clamp(17px,1.7vw,22px);font-weight:700;line-height:1.6;color:var(--navy)}
.pr li::before{content:"";position:absolute;left:4px;top:50%;width:18px;height:10px;border-left:3px solid var(--blue);border-bottom:3px solid var(--blue);transform:translateY(-70%) rotate(-45deg)}
.gr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:clamp(32px,4vw,56px)}
.gr>li{background:rgba(255,255,255,.06);border-top:2px solid var(--gold);padding:clamp(20px,2.4vw,32px)}
.gr h3{display:flex;align-items:baseline;gap:12px;font-size:clamp(20px,2vw,26px);margin-bottom:14px}.gr h3 i{font:300 15px/1 var(--en);font-style:normal;color:#9fb0ff}
.gr ul li{padding-block:10px;border-top:1px solid rgba(255,255,255,.18);font-size:clamp(16px,1.3vw,18px)}
.lane.solo{display:block;border:0;padding-bottom:0;margin-top:clamp(12px,2vw,24px)}
.feeb{font-size:clamp(17px,1.6vw,21px);line-height:1.9;border-top:2px solid var(--navy);padding-top:clamp(18px,2vw,26px)}
.rels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:clamp(28px,4vw,48px)}
.rels a{position:relative;display:block;height:100%;background:#fff;padding:clamp(20px,2.4vw,32px) clamp(20px,2.4vw,32px) 64px;text-decoration:none;border-bottom:3px solid var(--blue);transition:background .3s,color .3s}
.rels h3{display:flex;flex-wrap:wrap;align-items:center;gap:2px .4em;font-size:clamp(18px,1.7vw,22px);line-height:1.4;color:var(--navy);margin-bottom:10px;transition:color .3s}.rels h3 i{font:300 .8em/1 var(--en);font-style:normal;color:var(--blue)}
.rels p{color:var(--sub)}.rels span{position:absolute;right:24px;bottom:18px;font:300 22px/1 var(--en);color:var(--blue);transition:transform .3s var(--ease)}
.rels a:hover{background:var(--navy);color:#fff}.rels a:hover h3,.rels a:hover p{color:#fff}.rels a:hover span{color:var(--gold);transform:translateX(6px)}
.msg{border-top:2px solid var(--navy);padding-top:clamp(18px,2vw,26px)}
.ph-t{border:1px dashed var(--navy);padding:clamp(28px,4vw,56px) clamp(20px,3vw,40px);color:var(--sub);background:var(--pale)}
.sign{margin-top:24px;text-align:right;font-size:14px}.sign b{font-size:clamp(20px,2vw,26px);margin-left:14px}
.nm .eq{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;margin-bottom:22px}
.nm .eq b{font:700 clamp(44px,6vw,84px)/1 var(--en);letter-spacing:-.02em}.nm .eq span{font-weight:900;font-size:clamp(17px,1.6vw,22px);padding:.2em .8em;border:1px solid var(--gold);color:var(--gold);border-radius:99px}
.nm .eq i{font:300 clamp(24px,3vw,40px)/1 var(--en);font-style:normal;color:var(--gold);margin-inline:6px}
.nm p:last-child{font-size:clamp(16px,1.4vw,19px);color:rgba(255,255,255,.9)}
@media(max-width:899px){.sp,.gr,.rels{grid-template-columns:minmax(0,1fr)}}
'''
(R / 'site/assets/site.css').write_text(css)
(R / 'site/assets/site.js').write_text(js)
print('ok', sorted(p.name for p in (R / 'site').glob('*.html')))
