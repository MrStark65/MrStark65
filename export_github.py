"""Render GitHub-compatible artwork directly from HTML/CSS/Canvas.
Install: python3 -m pip install playwright pillow; python3 -m playwright install chromium
Run: python3 export_github.py
"""
from pathlib import Path
from io import BytesIO
import os
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'assets' / 'industrial'
OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    options = {'headless': True, 'args': ['--no-sandbox']}
    if os.environ.get('CHROMIUM_PATH'):
        options['executable_path'] = os.environ['CHROMIUM_PATH']
    browser = p.chromium.launch(**options)
    page = browser.new_page(viewport={'width':1000,'height':900}, device_scale_factor=1, reduced_motion='reduce')
    page.route('https://github-readme-activity-graph.vercel.app/**', lambda route: route.abort())
    page.set_content((ROOT/'index.html').read_text(), wait_until='domcontentloaded')
    page.add_style_tag(content='.wrap{max-width:840px}.hero-text .actions{display:none}.hero-text p{font-size:13px}.hero-text .role{font-size:11px}.hero-text .pixel-title{width:85%}.hero-text{max-width:60%}.project-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.project{min-height:0}.project canvas{max-height:145px;object-fit:cover}.section-head .sub{font-size:9px}.activity{display:none}.frame{margin-bottom:0;box-shadow:none}.split{grid-template-columns: .85fr 1.15fr}.card p{font-size:12px}.card{padding:8px}.intro strong{font-size:17px}.skilldetail{display:none}')
    frames = []
    for n in range(0, 120, 5):
        page.evaluate(f'window.renderPortfolioFrame({n})')
        im=Image.open(BytesIO(page.locator('.hero').screenshot(animations='disabled'))).convert('RGB')
        frames.append(im.quantize(colors=128, method=Image.Quantize.MEDIANCUT))
    frames[0].save(OUT/'hero.gif',save_all=True,append_images=frames[1:],duration=150,loop=0,optimize=True,disposal=1)
    for sel,name in [('#experience','experience'),('#toolkit','toolkit'),('#notes','notes'),('#projects .section-head','projects-heading'),('#opensource .section-head','oss-heading')]:
        page.locator(sel).screenshot(path=str(OUT/f'{name}.png'),animations='disabled')
    for i,name in enumerate(['invoice','minesweeper','emotion','movies']):
        page.locator('.project').nth(i).screenshot(path=str(OUT/f'{name}.png'),animations='disabled')
    for i,name in enumerate(['inventree','voxbento']):
        page.locator('.pr').nth(i).screenshot(path=str(OUT/f'{name}.png'),animations='disabled')
    browser.close()
print('Exported artwork:', OUT)
