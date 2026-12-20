"""Run python3 art.py to rebuild the profile's light and dark SVGs."""
from pathlib import Path
from xml.sax.saxutils import escape

assets = Path(__file__).parent / 'assets'
assets.mkdir(exist_ok=True)
palettes = {
    'dark': ('#101326', '#1e2541', '#394365', '#fff8fc', '#bac5e2', '#ff9fc5', '#75e6d4', '#ffda91'),
    'light': ('#fbf8f5', '#ece8f0', '#c7c0d2', '#19213e', '#495371', '#a91d60', '#006a62', '#924413'),
}

for theme, (bg, panel, line, ink, muted, pink, mint, gold) in palettes.items():
    def save(name, width, height, title, drawing):
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">
<title>{escape(title)}</title>
<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="19" fill="{bg}" stroke="{line}"/>
<g font-family="DejaVu Sans, sans-serif" fill="{ink}">
{drawing}
</g></svg>'''
        (assets / f'{name}-{theme}.svg').write_text(svg + '\n')

    def label(x, y, text, size, color, weight=400, mono=False):
        font = ' font-family="DejaVu Sans Mono, monospace"' if mono else ''
        return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}"{font}>{escape(text)}</text>\n'

    def trace(path, color, width=2):
        return f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>\n'

    hero = label(46, 53, 'TYLER274   /   SYSTEMS ENGINEERING', 17, pink, 700, True)
    hero += label(42, 136, 'Tyler Port', 78, ink, 700)
    hero += label(46, 182, 'Rust kernels and GPU computing', 28, ink)
    hero += label(46, 223, 'Founding engineer at two healthcare startups', 21, muted)
    hero += trace('M46 257H504', line, 1)
    hero += label(46, 292, 'CALTECH CS    /    ZEISS    /    NASA JPL', 16, mint, 700, True)
    for x in range(600, 945, 24):
        for y in range(28, 310, 24):
            hero += f'<circle cx="{x}" cy="{y}" r="1.5" fill="{line}"/>\n'
    for side in (-1, 1):
        for i in range(5):
            x, y = 770 + side * (66 + i * 16), 239 - i * 8
            hero += trace(f'M{x} {y}v22l{side*32} 16v14', line)
            hero += f'<circle cx="{x+side*32}" cy="{y+52}" r="3" fill="{mint if i==2 else line}"/>\n'
    for y, color in [(194, mint), (151, gold), (108, pink)]:
        hero += f'''<g transform="translate(770 {y})" stroke="{color}" stroke-linejoin="round">
<path d="M-148 0v13L0 87l148-74V0" fill="{bg}" stroke-width="2"/>
<path d="M0 -74L148 0 0 74 -148 0Z" fill="{panel}" stroke-width="2"/>
<path d="M0 -60L120 0 0 60 -120 0Z" fill="{bg}"/>
<path d="M0 74v13"/>
</g>\n'''
        for i in range(7):
            hero += trace(f'M{653+i*13} {y+22+i*6.5}v4', color, 3)
    hero += '<g transform="matrix(1 .5 -1 .5 770 108)">\n'
    for x, y, w, h, color in [(-46,-46,53,52,pink),(13,-46,33,52,mint),(-46,12,92,34,gold)]:
        hero += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{color}" fill-opacity=".19" stroke="{color}" stroke-width="2"/>\n'
    for i in range(4):
        hero += trace(f'M-36 {-36+i*10}h32M22 {-36+i*10}h15M{-36+i*21} 20v18', pink if i%2 else mint, 3)
    hero += '</g>'
    save('hero', 980, 330, 'Tyler Port | Systems engineering', hero)

    for name, index, title, subtitle, color in [
        ('irontomb', '01', 'Irontomb', 'LOCAL PROJECT BOARD', pink),
        ('agent-board', '02', 'agent-board', 'AGENT COORDINATION', mint),
    ]:
        card = label(27, 40, index + '  /  ' + subtitle, 16, color, 700, True)
        card += label(25, 111, title, 42, ink, 700)
        if name == 'irontomb':
            for i, heights in enumerate(((30, 42), (46, 20), (23, 31))):
                x = 343 + 35*i
                card += trace(f'M{x} 40h25', muted, 3)
                y = 52
                for h in heights:
                    card += f'<rect x="{x}" y="{y}" width="25" height="{h}" rx="4" fill="{panel}" stroke="{color}" stroke-width="2"/>\n'
                    y += h+8
        else:
            card += trace('M351 46H414L440 72V117H372L351 96Z M351 46L440 117 M414 46L372 117', line, 3)
            for x,y in [(351,46),(414,46),(440,117),(372,117),(393,80)]:
                card += f'<circle cx="{x}" cy="{y}" r="9" stroke="{color}" fill="{panel}" stroke-width="3"/>\n'
        save(name, 480, 164, title, card)
