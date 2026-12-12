#!/usr/bin/env python3
"""
把博客文章转成能贴进微信公众号编辑器的版本。

    python3 tools/wechat/build.py bct-overview [bct-player-guide ...]

做的事：
1. jekyll build --drafts 到 _wechat/.site（需要先能在本机跑 jekyll，见 README 里的环境变量）
2. 从构建出的文章页里取正文，改掉公众号里用不了的东西：
   - Font Awesome 图标换成 emoji（公众号没有图标字体）
   - 小程序码卡片换成「在这里插入小程序卡片」的占位（读者已经在微信里，插卡片比扫码顺手）
   - 链接只留文字（公众号文章里外链点不了，站内链接也打不开）
   - webp 截图转成 png，放到 assets/img/bct/wechat/（复制时图片地址换成线上地址，公众号会自动转存）
3. 生成 _wechat/<slug>.html：在浏览器里打开，页面会把样式全部写成行内样式，点「复制」后粘进公众号编辑器
"""
import html
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / '_wechat'
SITE = OUT / '.site'
IMG_SRC = ROOT / 'assets/img/bct'
IMG_OUT = IMG_SRC / 'wechat'
SITE_URL = 'https://yinheng.me'

# 文章里用到的 Font Awesome 图标 → emoji；没列出来的换成圆点
ICONS = {
    'bell': '🔔', 'bolt': '⚡', 'book': '📖', 'book-open': '📖', 'chart-pie': '📊',
    'clock-rotate-left': '🕘', 'code-commit': '🧩', 'comment-slash': '🔇', 'comments': '💬',
    'expand': '🔍', 'file-import': '📥', 'gavel': '⚖️', 'hand-pointer': '👆', 'image': '🖼️',
    'layer-group': '🗂️', 'mobile-screen': '📱', 'moon': '🌙', 'pen': '✏️', 'robot': '🤖',
    'shuffle': '🔀', 'star': '⭐', 'tablet-screen-button': '📲', 'tower-broadcast': '📡',
    'user-group': '👥', 'users-gear': '👥', 'wand-magic-sparkles': '✨', 'eye': '👁️',
    'mask': '🎭', 'list-check': '✅', 'flag': '🚩', 'lock': '🔒', 'heart': '❤️',
}

MP_CARD = ('<section class="wx-mp"><b>【小程序卡片】</b>在这里插入「染魔典助手」小程序卡片'
           '<br><span>编辑器工具栏「小程序」→ 选染魔典助手 → 卡片样式。插入后删掉这段。</span></section>')


def build_site():
    env = dict(os.environ)
    env['PATH'] = '/opt/homebrew/opt/ruby@3.4/bin:/opt/homebrew/lib/ruby/gems/3.4.0/bin:' + env['PATH']
    env.setdefault('LANG', 'en_US.UTF-8')
    subprocess.run(['bundle', 'exec', 'jekyll', 'build', '--drafts', '-q', '-d', str(SITE)],
                   cwd=ROOT, env=env, check=True)


def matching_div(src: str, start: int) -> int:
    """src[start:] 以 <div 或 <section 开头，返回和它配对的结束标签之后的位置"""
    tag = 'div' if src.startswith('<div', start) else 'section'
    depth, i = 0, start
    pattern = re.compile(rf'<{tag}\b|</{tag}>')
    for m in pattern.finditer(src, start):
        depth += 1 if m.group(0) != f'</{tag}>' else -1
        if depth == 0:
            return m.end()
        i = m.end()
    raise ValueError('没有配对的结束标签')


def extract(page: str) -> str:
    start = page.index('<div class="content">')
    end = matching_div(page, start)
    inner = page[start + len('<div class="content">'):end - len('</div>')]
    return inner.strip()


def front_matter(slug: str) -> dict:
    for folder in ('_drafts', '_posts'):
        for f in (ROOT / folder).glob(f'*{slug}.md'):
            text = f.read_text()
            m = re.search(r'^title:\s*"?(.*?)"?\s*$', text, re.M)
            c = re.search(r'^\s*path:\s*/assets/img/bct/(cover-[a-z0-9-]+)\.webp', text, re.M)
            return {'title': m.group(1) if m else slug, 'cover': c.group(1) if c else None}
    return {'title': slug, 'cover': None}


def covers(name: str):
    """博客头图 1600×840 → 公众号头条 2.35:1（900×383）和次条 1:1（500×500）"""
    IMG_OUT.mkdir(parents=True, exist_ok=True)
    src = IMG_SRC / f'{name}.webp'
    for suffix, vf in (('235', 'crop=1600:681:0:80,scale=900:-1'), ('11', 'crop=740:740:30:50,scale=500:500')):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(src), '-vf', vf, '-q:v', '2',
                        str(IMG_OUT / f'{name}-{suffix}.jpg')], check=True)


def to_png(name: str) -> str:
    IMG_OUT.mkdir(parents=True, exist_ok=True)
    src = IMG_SRC / name
    dst = IMG_OUT / (Path(name).stem + '.png')
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        subprocess.run(['sips', '-s', 'format', 'png', str(src), '--out', str(dst)],
                       check=True, capture_output=True)
    return dst.name


def transform(body: str) -> str:
    # 小程序码卡片 → 小程序卡片占位
    while (i := body.find('<div class="bct-qr')) >= 0:
        body = body[:i] + MP_CARD + body[matching_div(body, i):]
    # 标题后面的锚点链接（Chirpy 的 # 图标）
    body = re.sub(r'<a\b[^>]*class="anchor[^"]*"[^>]*>.*?</a>', '', body, flags=re.S)
    # 图标
    body = re.sub(r'<i class="fa[srb]? fa-([a-z0-9-]+)"[^>]*></i>',
                  lambda m: f'<span class="wx-emoji">{ICONS.get(m.group(1), "•")}</span>', body)
    # 链接只留文字
    body = re.sub(r'<a\b[^>]*>(.*?)</a>', r'\1', body, flags=re.S)
    # 截图：webp → png；src 先写相对地址方便本地预览，data-wx 记下线上地址给复制用
    def img(m):
        tag = m.group(0)
        src = re.search(r'src="/assets/img/bct/([^"]+)"', tag)
        if not src:
            return tag
        png = to_png(src.group(1))
        tag = re.sub(r'\s(loading|data-[a-z-]+|class|width|height)="[^"]*"', '', tag)
        return tag.replace(src.group(0), f'src="../assets/img/bct/wechat/{png}" data-wx="{SITE_URL}/assets/img/bct/wechat/{png}"')
    body = re.sub(r'<img\b[^>]*>', img, body)
    # 标题锚点、表格外层等无用属性
    body = re.sub(r'\sid="[^"]*"', '', body)
    return body


BLOCK_PAGE = """<!doctype html><html lang="zh-CN" data-mode="light"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fortawesome/fontawesome-free@6.4.2/css/all.min.css">
<style>{css}</style><style>html,body{{background:transparent!important;margin:0;padding:12px}} .wx-block{{padding:6px 10px 10px;width:378px;box-sizing:border-box}} .wx-block.wide{{width:700px}} .wx-block>*{{margin:0!important}}</style></head>
<body><article><div class="content" style="background:transparent">{blocks}</div></article></body></html>"""


def cards_to_images(raw: str, slug: str, css: str) -> tuple[str, list[str]]:
    """文中的小程序风格卡片（顶层的 .bct 块）截成图片；有几组并排（.bct-row）的按宽画面截，保持左右排：微信深色模式会给 HTML 反色，图片不会。
    返回把卡片换成 <!--WXCARD n--> 的正文，和每张图的文件名"""
    blocks, out, pos = [], [], 0
    for m in re.finditer(r'<div class="bct">', raw):
        if m.start() < pos:
            continue
        end = matching_div(raw, m.start())
        out.append(raw[pos:m.start()])
        out.append(f'<!--WXCARD {len(blocks)}-->')
        blocks.append(raw[m.start():end])
        pos = end
    out.append(raw[pos:])
    if not blocks:
        return raw, []
    page = OUT / f'.cards-{slug}.html'
    page.write_text(BLOCK_PAGE.format(css=css, blocks=''.join(f'<div class="wx-block{" wide" if "bct-row" in b else ""}">{b}</div>' for b in blocks).replace('src="/assets/', 'src="../assets/').replace(' loading="lazy"', '')))
    IMG_OUT.mkdir(parents=True, exist_ok=True)
    subprocess.run(['node', str(Path(__file__).parent / 'shoot.mjs'), str(page), str(IMG_OUT), f'{slug}-card'],
                   check=True, capture_output=True)
    return ''.join(out), [f'{slug}-card-{i + 1}.png' for i in range(len(blocks))]


def summary(body: str) -> str:
    m = re.search(r'<p>(.*?)</p>', body, re.S)
    text = re.sub(r'<[^>]+>', '', m.group(1)) if m else ''
    text = html.unescape(re.sub(r'\s+', '', text))
    return text[:110] + ('…' if len(text) > 110 else '')


def main(slugs):
    if not slugs:
        sys.exit(__doc__)
    build_site()
    OUT.mkdir(exist_ok=True)
    template = (Path(__file__).parent / 'template.html').read_text()
    css = '\n'.join((SITE / 'assets/css' / n).read_text() for n in ('jekyll-theme-chirpy.css', 'bct.css'))
    css = re.sub(r'/\*# sourceMappingURL=.*?\*/', '', css)
    for slug in slugs:
        page = (SITE / 'posts' / slug / 'index.html').read_text()
        raw, cards = cards_to_images(extract(page), slug, css)
        body = transform(raw)
        for i, name in enumerate(cards):
            img = (f'<p style="text-align:center"><img src="../assets/img/bct/wechat/{name}" '
                   f'data-wx="{SITE_URL}/assets/img/bct/wechat/{name}" alt=""></p>')
            body = body.replace(f'<!--WXCARD {i}-->', img)
        meta = front_matter(slug)
        if meta['cover']:
            covers(meta['cover'])
        out = (template
               .replace('{{css}}', css)
               .replace('{{title}}', html.escape(meta['title']))
               .replace('{{summary}}', html.escape(summary(body)))
               .replace('{{cover}}', f'../assets/img/bct/wechat/{meta["cover"]}')
               .replace('{{body}}', body))
        (OUT / f'{slug}.html').write_text(out)
        print(f'_wechat/{slug}.html')


if __name__ == '__main__':
    main(sys.argv[1:])
