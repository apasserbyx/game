"""Generate the static game museum from its explicit catalog. No external dependencies."""
from pathlib import Path
import json, html, hashlib
root=Path(__file__).resolve().parents[1]
docs=root/'docs'
games=json.loads((root/'portal/games.json').read_text(encoding='utf-8'))
esc=lambda x: html.escape(str(x),quote=True)
safe=lambda u: u.startswith('./') or u.startswith('https://')
assert len({g['id'] for g in games})==len(games)
assert all(g['status'] in ('online','local','development') and (g['status']!='online' or safe(g['play'])) for g in games)
status={'online':'在线可玩','local':'本地档案','development':'开发中'}
cover={
 'milkbay': '<img src="./assets/characters/portraits/player.png" alt="奶娃生物圈游戏内角色预览" width="256" height="256" decoding="async"><span class="cover-orbit"></span>',
 'battle': '<svg viewBox="0 0 400 180" aria-hidden="true"><g fill="none" stroke="currentColor" opacity=".35"><rect x="30" y="20" width="340" height="140" rx="2"/><path d="M30 66h85V20m0 94H30m85 0v46M370 66h-85V20m0 94h85m-85 0v46M157 20v46h86v-46m0 140v-46h-86v46"/></g><circle cx="200" cy="90" r="30" fill="currentColor"/><circle cx="265" cy="92" r="13" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="137" cy="92" r="9" fill="currentColor" opacity=".45"/></svg>',
 'astra':'<svg viewBox="0 0 400 180" aria-hidden="true"><g fill="currentColor"><path d="M42 136h316v12H42zM74 124h32v12H74zm40-24h24v36h-24zm40 12h32v24h-32zm32-26h30v50h-30zm28 16h45v34h-45zm45 14h50v20h-50z"/><path d="M278 36h30v6h6v30h-6v6h-30v-6h-6V42h6z" opacity=".48"/><path d="M54 45h7v7h-7zm44 25h5v5h-5zm96-34h8v8h-8zm145 57h7v7h-7z"/></g></svg>',
 'windpost':'<svg viewBox="0 0 400 180" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.6"><path d="M20 132 132 26l78 93 55-80 115 96M20 151h360M116 151l52-55 54 55M254 152v-35l35-26 36 26v35M282 151v-30h15v30"/></g></svg>',
 'ridge':'<svg viewBox="0 0 400 180" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="200" cy="78" r="42"/><path d="M200 44v34h29M30 131q42-18 84 0t84 0 84 0 88 0M30 151q42-18 84 0t84 0 84 0 88 0M200 22v12m0 88v12m-56-56h14m84 0h14"/></g></svg>',
 'genesis':'<svg viewBox="0 0 400 180" aria-hidden="true"><g stroke="currentColor" stroke-width="1.5" fill="none"><circle cx="200" cy="90" r="54"/><ellipse cx="200" cy="90" rx="54" ry="23"/><ellipse cx="200" cy="90" rx="24" ry="54"/><path d="M146 90h108M200 36v108M146 90 80 44m174 46 66-46m-120 100 0 19"/></g><g fill="currentColor"><circle cx="80" cy="44" r="6"/><circle cx="320" cy="44" r="6"/><circle cx="200" cy="163" r="5"/><circle cx="200" cy="90" r="7"/></g></svg>',
 'warlords':'<svg viewBox="0 0 400 180" aria-hidden="true"><g fill="currentColor"><path d="M185 24h8v108h-8zm8 8h65v10h-10v10h-10v10h-45zM56 114h44v38H56zm55 0h44v38h-44zm144 0h44v38h-44zm55 0h44v38h-44z"/><path d="M136 150h128v7H136z" opacity=".35"/></g></svg>'
}
counts={k:sum(g['status']==k for g in games) for k in status}
categories=list(dict.fromkeys(g['category'] for g in games))
cards=[]
for i,g in enumerate(games,1):
    online=g['status']=='online'; play=g.get('play',''); 
    source=f'<a class="sub-link" href="{esc(g["source"])}">{esc(g["sourceLabel"])} ↗</a>' if g.get('source') and safe(g['source']) else ''
    action=f'<a class="play-link" data-launch="{esc(g["id"])}" href="{esc(play)}">立即体验 <span aria-hidden="true">↗</span></a>' if online else '<span class="muted-pill">尚未开放</span>'
    cards.append(f'''<article class="game-card" id="{esc(g['id'])}" data-id="{esc(g['id'])}" data-category="{esc(g['category'])}" data-status="{g['status']}" data-keywords="{esc(' '.join(str(g[k]) for k in ('name','english','category','format','subtitle','description')))}">
      <div class="card-top"><span class="mono">NO. {i:02d} / {esc(g['english'])}</span><span class="state {g['status']}">{status[g['status']]}</span></div>
      <div class="game-cover cover-{g['visual']}">{cover[g["visual"]]}<span class="cover-caption">{'游戏内角色预览' if g['visual']=='milkbay' else '项目封面 · 图形标识'}</span></div>
      <div class="card-copy"><div class="title-row"><h3>{esc(g['name'])}</h3><button class="favorite" data-enhanced hidden data-favorite="{g['id']}" aria-label="收藏 {esc(g['name'])}" aria-pressed="false" title="收藏">☆</button></div><p>{esc(g['subtitle'])}</p><div class="tags"><span>{esc(g['category'])}</span><span>{esc(g['format'])}</span><span>{esc(g['version'])}</span></div>
      <div class="card-actions">{action}<details><summary>了解作品 <span aria-hidden="true">+</span></summary><div class="detail-copy"><p>{esc(g['description'])}</p><p class="detail-label">操作 / 平台</p><p>{esc(g['controls'])}</p>{f'<p class="notice">{esc(g["note"])}</p>' if g.get("note") else ''}{source}</div></details></div></div>
    </article>''')
cats=''.join(f'<button class="filter" data-category="{esc(x)}" aria-pressed="false">{esc(x)}</button>' for x in categories)
htmltext=f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#ffffff"><meta name="description" content="apasserbyx 游戏实验室：独立游戏、数字世界和程序化视觉实验。"><title>游戏实验室 · apasserbyx</title><link rel="icon" href="./portal-icon.svg" type="image/svg+xml"><link rel="stylesheet" href="./portal.css"><script defer src="./portal.js"></script></head>
<body><a class="skip" href="#catalog">跳到作品目录</a>
<header class="masthead shell"><a class="logo" href="./" aria-label="apasserbyx 游戏实验室首页">apasserbyx<span> / PLAY</span></a><nav aria-label="主导航"><a aria-current="page" href="./">首页</a><a href="#catalog">作品</a><a href="#about">关于</a><a href="https://apasserbyx.github.io/">返回博客 ↗</a><a class="github-nav" href="https://github.com/apasserbyx/game">GitHub ↗</a></nav></header>
<main class="shell">
<section class="intro" aria-labelledby="main-title">
    <div class="small-heading"><span class="dot"></span><span>INDEPENDENT GAME ARCHIVE</span><span> / 01</span></div>
    <div class="intro-main"><div><h1 id="main-title">游戏实验室<span>PLAY.</span></h1><p>收录独立游戏、可交互世界与图形实验。<br>每个作品，都是一次探索。</p></div>
    <div class="intro-aside"><span class="mono">GAME COLLECTION</span><div class="big-count">{len(games):02d}</div><span class="sub-count">{counts['online']:02d} 在线 · {len(games)-counts['online']:02d} 开发档案</span><a class="text-link" href="#catalog">探索全部作品 <span>↓</span></a></div></div>
</section>
<section class="feature" aria-label="本期主推">
<div class="feature-copy"><span class="mono feature-kicker">FEATURED / 01</span><h2>奶娃<br>生物圈<span>.</span></h2><p>在奶露湾慢慢观察一个小世界。</p><div class="feature-tags"><span>3D</span><span>WebGPU</span><span>v0.5</span><span>16 种居民</span></div><a class="feature-button" data-launch="milkbay" href="./milkbay.html">立即进入奶露湾 <span aria-hidden="true">↗</span></a><a class="text-link" href="#milkbay">查看项目介绍 ↓</a><p class="feature-note">非官方、非商业同人技术演示。</p></div>
<div class="feature-visual" aria-hidden="true"><div class="grid-plane"></div><i class="circle c1"></i><i class="circle c2"></i><span class="axis-x"></span><span class="axis-y"></span><img src="./assets/characters/portraits/player.png" alt="" width="256" height="256" fetchpriority="high"><div class="visual-caption"><span>01 / MILK BAY</span><span>游戏内角色预览</span></div><div class="visual-index">✳</div></div>
</section>
<section id="catalog" class="catalog"><div class="section-title"><div><span class="mono">ALL PROJECTS / INDEX</span><h2>全部作品<span>.</span></h2></div><span class="mono result-count" id="resultCount">{len(games):02d} 个作品</span></div>
<div class="toolbar" data-enhanced hidden><div class="search-wrap"><label for="search" class="sr">搜索作品名称、类别、技术</label><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 5 5"/></svg><input id="search" type="search" placeholder="搜索作品、类别、技术" autocomplete="off"><kbd>/</kbd></div><button id="favoritesOnly" class="filter toggle" aria-pressed="false">☆ 我的收藏</button><button id="recentOnly" class="filter toggle" aria-pressed="false">最近体验</button></div>
<div class="filter-strip" data-enhanced hidden aria-label="按类型筛选"><button class="filter active" data-category="all" aria-pressed="true">全部</button>{cats}<button class="filter online-filter" id="onlineOnly" aria-pressed="false">仅在线可玩</button></div>
<div class="games-grid" id="gamesGrid">{''.join(cards)}</div><p class="empty-state" id="emptyState" hidden>没有符合条件的作品。<button id="resetFilters">清除筛选</button></p>
</section>
<section id="about" class="about"><div><span class="mono">ABOUT THE LAB</span><h2>关于实验室</h2></div><p>这里是 apasserbyx 的独立游戏与图形实验档案，风格延续个人博客。每款作品独立运行，更新不会相互干扰。在线体验链接是已开放的实际作品；开发档案只展示项目状态，不提供未发布的试玩或下载。</p><p>浏览器中的收藏、最近体验和部分游戏存档均保存在本机，不需要注册。<a class="text-link" href="https://apasserbyx.github.io/">访问个人博客 ↗</a></p></section>
</main><footer class="footer shell"><span>© apasserbyx · GAME LAB</span><a href="https://github.com/apasserbyx/game">开源项目仓库 ↗</a><a href="#main-title">返回顶部 ↑</a></footer></body></html>'''
(docs/'index.html').write_text(htmltext,encoding='utf-8')
manifest=json.loads((docs/'ASSET-MANIFEST.json').read_text())
for name in ['index.html','milkbay.html','credits.html','portal.css','portal.js','portal-icon.svg']:
    manifest[name]=hashlib.sha256((docs/name).read_bytes()).hexdigest()
(docs/'ASSET-MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
