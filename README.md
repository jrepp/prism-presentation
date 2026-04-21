# Prism Executive Demo Materials

This folder contains all materials for the Prism Data Access Gateway Executive-level demonstration.

## 📂 Contents

- **`index.html`** - Interactive web-based slides (reveal.js)
- **`DEMO-NARRATIVE.md`** - Complete presentation script and talking points
- **`DEMO-SCRIPT.sh`** - Automated demo execution script
- **`DEMO-README.md`** - Quick start guide for demo execution
- **`DEMO-PREPARATION-SUMMARY.md`** - Executive summary of demo preparation

## 🚀 Quick Start

### View the Slides

**Option 1: Direct File Open** (Easiest)
```bash
# macOS
open index.html

# Linux
xdg-open index.html

# Or just double-click index.html in your file browser
```

**Option 2: Local Web Server** (Recommended for presentations)
```bash
# Python 3
python3 -m http.server 8000

# Then open: http://localhost:8000
```

**Option 3: VS Code Live Server**
1. Install "Live Server" extension
2. Right-click `index.html` → "Open with Live Server"

### Navigate the Slides

**Keyboard Controls**:
- `→` / `↓` / `Space` - Next slide
- `←` / `↑` - Previous slide
- `Home` - First slide
- `End` - Last slide
- `F` - Fullscreen toggle
- `S` - Speaker notes (presenter view)
- `O` - Slide overview (see all slides)
- `ESC` - Exit overview/fullscreen

**Mouse Controls**:
- Click on edges to navigate
- Scroll wheel to navigate

### Run the Automated Demo

```bash
# Make script executable (if not already)
chmod +x DEMO-SCRIPT.sh

# Run full demo (10 minutes)
./DEMO-SCRIPT.sh

# Run with faster pacing
export DEMO_PAUSE=1
./DEMO-SCRIPT.sh

# Skip infrastructure setup (if already running)
export SKIP_SETUP=true
./DEMO-SCRIPT.sh
```

## 📋 Presentation Structure

The slides are organized into these sections:

1. **Title Slide** - Introduction
2. **Business Problem** (3 slides) - Pain points and costs
3. **Prism Solution** (4 slides) - Architecture and vision
4. **Current Status** (4 slides) - Implementation maturity
5. **Demo 1: Multi-Backend** (4 slides) - Flexibility showcase
6. **Demo 2: Load Test** (3 slides) - Performance proof
7. **Demo 3: Testing** (3 slides) - Quality assurance
8. **Demo 4: Documentation** (3 slides) - Design maturity
9. **Technical Differentiators** (4 slides) - Competitive analysis
10. **Path to Production** (6 slides) - Timeline and investment
11. **Key Takeaways** (3 slides) - Summary for decision makers
12. **Q&A** (6 slides) - Common questions answered
13. **Thank You** - Next steps

**Total**: ~45 slides, 20-minute presentation (10 min slides + 10 min discussion)

## 🎨 Slide Features

### Visual Design
- Dark theme optimized for presentations
- Color-coded status indicators:
  - 🟢 Green: Production-ready, completed
  - 🟡 Yellow: In progress, warnings
  - 🔴 Red: Issues, risks
- Metrics boxes with large numbers for impact
- Code syntax highlighting for technical examples

### Technical Content
- Architecture diagrams in ASCII art
- Real test results and load test data
- Timeline visualizations
- Risk assessment matrices
- Before/after comparisons

### Presentation Modes

**Normal View**: Standard slide-by-slide presentation

**Overview Mode** (press `O`):
- See all slides at once
- Jump to any slide quickly
- Great for navigation during Q&A

**Speaker Notes** (press `S`):
- Opens presenter view with notes
- Shows current + next slide
- Timer and slide counter
- Add notes in HTML: `<aside class="notes">Your notes</aside>`

## 📝 Customization

### Modify Slides

Edit `index.html` directly. Each slide is a `<section>` tag:

```html
<section>
    <h2>Your Title</h2>
    <p>Your content</p>
</section>
```

Nested sections create vertical slides:

```html
<section>
    <section><h2>Main Topic</h2></section>
    <section><h3>Subtopic 1</h3></section>
    <section><h3>Subtopic 2</h3></section>
</section>
```

### Change Theme

In `index.html`, change the theme link:

```html
<!-- Current: black theme -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@4.6.0/dist/theme/black.css">

<!-- Other options: white, league, beige, sky, night, serif, simple, solarized -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@4.6.0/dist/theme/white.css">
```

### Custom Colors

Edit the `<style>` section in `index.html`:

```css
.reveal h1 {
    color: #42b983;  /* Change heading color */
}
```

## 🎯 Presentation Tips

### Before the Meeting

1. **Test the slides**: Open index.html and navigate through
2. **Practice timing**: Aim for 2 minutes per section
3. **Prepare for Q&A**: Review DEMO-NARRATIVE.md Q&A section
4. **Set up demo environment**: Run `./DEMO-SCRIPT.sh` once to verify

### During Presentation

1. **Start with overview**: Press `O` to show slide map
2. **Use fullscreen**: Press `F` for immersive experience
3. **Pause for questions**: Each section has natural break points
4. **Jump to relevant slides**: Use overview mode for Q&A navigation

### Recommended Flow

**For Executives** (20 minutes total):
- Slides 1-10: Business problem + solution (5 min)
- Slides 11-30: Demos 1-4 (10 min)
- Slides 31-40: Path to production (3 min)
- Slides 41-46: Q&A (2 min)

**For Technical Review** (45 minutes):
- Use all slides in detail
- Pause for technical deep dives
- Show live demo script execution
- Extended Q&A with code examples

**For Executive Summary** (5 minutes):
- Slides: 1, 10, 20, 30, 40, 46
- Skip demos, focus on numbers and timeline
- "If you have one takeaway: vendor lock-in elimination"

## 📊 Demo Data Sources

The slides reference actual data from:

- **Load test results**: `../cmd/prism-loadtest/load-test-results.txt`
- **Test coverage**: `../tests/acceptance/patterns/keyvalue/`
- **Codebase stats**: Generated from Git repository analysis
- **POC status**: `../docs-cms/rfcs/RFC-018-poc-implementation-strategy.md`

## 🔗 Additional Resources

### For Stakeholders
- **DEMO-NARRATIVE.md** - Complete script with talking points
- **DEMO-PREPARATION-SUMMARY.md** - Executive summary

### For Technical Team
- **DEMO-SCRIPT.sh** - Automated demo execution
- **DEMO-README.md** - Detailed setup and troubleshooting
- **../docs-cms/rfcs/** - Complete RFC collection
- **../docs-cms/adr/** - Architecture decision records

## 🐛 Troubleshooting

### Slides Don't Load

**Problem**: Blank page or errors in browser console

**Solution 1**: Check internet connection (reveal.js loads from CDN)
```bash
# Test CDN access
curl -I https://cdn.jsdelivr.net/npm/reveal.js@4.6.0/dist/reveal.js
```

**Solution 2**: Use local web server instead of file://
```bash
python3 -m http.server 8000
# Open http://localhost:8000
```

### Fonts Look Wrong

**Problem**: Monospace fonts not rendering correctly

**Solution**: Clear browser cache or try different browser
- Chrome: Ctrl+Shift+R (hard refresh)
- Firefox: Ctrl+F5
- Safari: Cmd+Option+R

### Slides Won't Navigate

**Problem**: Arrow keys don't work

**Solution**: Click on slide first to focus the presentation

## 📦 Offline Usage

The slides use CDN resources by default. For offline presentations:

1. Download reveal.js files:
```bash
mkdir -p docs-demo/reveal.js
cd docs-demo/reveal.js
wget https://cdn.jsdelivr.net/npm/reveal.js@4.6.0/dist/reveal.js
wget https://cdn.jsdelivr.net/npm/reveal.js@4.6.0/dist/reveal.css
# ... (download other required files)
```

2. Update `index.html` links to point to local files

## 📧 Sharing

### Send to Stakeholders

**Via Email**:
1. Attach: `index.html` (standalone file)
2. Include: DEMO-NARRATIVE.md (for context)
3. Note: "Open index.html in any web browser"

**Via Internal Portal**:
1. Upload entire `docs-demo/` folder
2. Share link to `index.html`
3. Works on any web server

**For Remote Presentations**:
1. Host on internal web server
2. Share link in meeting invite
3. Everyone follows along on their browser

## 🎓 Learn More

**reveal.js Documentation**: https://revealjs.com/
**Presentation Tips**: https://revealjs.com/speaker-view/
**Keyboard Shortcuts**: Press `?` during presentation

## 🤝 Contributing

To update the slides:

1. Edit `index.html` directly
2. Test changes by opening in browser
3. Verify all navigation works
4. Check on both light and dark displays
5. Test on mobile if audience might use tablets

## 📄 License

Internal demo materials. Do not distribute outside organization without approval.

---

**Questions?** See DEMO-README.md for detailed demo execution guide.
