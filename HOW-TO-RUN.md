# Machine District — industrial arcade portfolio

Open `index.html` directly in Chrome, Safari or Firefox. No npm, server or build step is required. All scenery and sprites are original code-drawn Canvas graphics; headings use SVG paths generated from bitmap glyphs. No proprietary game art or AI-generated raster art is used.

- Choose Foundry (amber/teal), Arctic (steel blue), or Rust (copper/olive) with the top swatches.
- Focus the animated city scene and use A/D or arrow keys to move. E/Enter visits the nearest sector. The map buttons and small-screen movement buttons also work.
- Select technology cards for details, and click project and PR cards to open GitHub.
- Pause/resume the animation using the top control. Reduced-motion preferences are respected.
- The public GitHub activity graph requires an internet connection. The rest works locally.

## GitHub profile
Copy `README.md` and `assets/industrial/` into your profile repository. Preview on a separate branch before merging. GitHub renders the exported animated GIF and code-rendered panels; native README does not run the portfolio JavaScript. The linked cards remain clickable. For full interactivity, deploy `index.html` separately using GitHub Pages or another static host.

`export_github.py` regenerates the README artwork from the same HTML source (requires Python, Pillow and Playwright; see script docstring). Generated assets are already included. The art is inspired by industrial 2D arcade games, not a recreation of Metal Slug's proprietary assets.
