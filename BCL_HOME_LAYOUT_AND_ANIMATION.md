# BCL — Home Page Layout & Animation Plan

> Goal: home page follows the rangsproperties.com design, **branded as BCL**, with the
> philosophy section letters spelling **B · C · L** (not R-A-N-G-S), and all animations working.

---

## 0. Branding status (already done)

| Place | Value |
|---|---|
| `SiteSetting.company_name` | `BCL` |
| Hero wordmark | `{{ site.company_name }}` → **BCL** |
| Header / footer logo lockup | **BCL** + `PROPERTIES` |
| Preloader mark | **BCL** |
| Philosophy body copy | "At RANGS…" replaced with "At BCL…" |

The only remaining RANGS artifact is the **philosophy section**, which still has **5 blocks
spelling R-A-N-G-S**. Section 3 below converts it to **3 blocks spelling B-C-L**.

---

## 1. Page section map (top → bottom)

```
┌─────────────────────────────────────────────────────────────┐
│ HEADER  (fixed, transparent over hero → solid on scroll)     │
│  [BCL/PROPERTIES box]              [☎ hotline]  [☰ menu box]  │
├─────────────────────────────────────────────────────────────┤
│ HERO  (100vh, full-bleed image slider)                       │
│                                                              │
│                      B C L                ● ← vertical       │
│                   P R O P E R T I E S      ●    slider dots   │
│           COMPLETED | ONGOING | UPCOMING | FLAGSHIP          │
│                         ⌄ (scroll cue)                       │
├─────────────────────────────────────────────────────────────┤
│ PHILOSOPHY  (full-bleed editorial zigzag, white + charcoal)  │
│   Block B   [wood B][big image][charcoal panel: BUILD ...]   │
│   Block C   [big image][wood C][charcoal panel: CRAFT ...]   │ ← alternates
│   Block L   [wood L][big image][charcoal panel: LIVING ...]  │
├─────────────────────────────────────────────────────────────┤
│ FEATURED PROJECTS  (light grey section, 3-col card grid)     │
│                    [View all projects]                       │
├─────────────────────────────────────────────────────────────┤
│ FOOTER  (dark)  [BCL][address]   [nav row]  [social icons]   │
└─────────────────────────────────────────────────────────────┘
```

### Philosophy block grid (one block)

Normal block (letter LEFT, image RIGHT):
```
┌────────────┬───────────────────────────┐
│  wood B    │                           │
│ (white bg) │        BIG IMAGE          │   image spans both rows
├────────────┤                           │
│ CHARCOAL   │                           │
│ panel:title│                           │
│ + body     │                           │
└────────────┴───────────────────────────┘
```
Reversed block (`.rev` — letter RIGHT, image LEFT): mirror of the above.
Pattern: block 1 normal, block 2 rev, block 3 normal.

---

## 2. Animations (what each one does)

| # | Element | Class / mechanism | Effect | Timing |
|---|---|---|---|---|
| 1 | Preloader | `.preloader` + JS `.hidden` | Fade out on load; CSS auto-hides after 4s as fallback | 0.6s |
| 2 | Header | `.is-transparent` ↔ `.is-solid` (JS scroll) | Transparent over hero → white blur on scroll | 0.4s |
| 3 | Hero wordmark / sub / tabs | `@keyframes heroIn` (staggered) | Rise + fade in after preloader | delays 0.5 / 0.72 / 0.94s |
| 4 | Scroll cue ⌄ | `@keyframes bob` | Gentle bounce loop | 2s loop |
| 5 | Philosophy image | `.anim-left` / `.anim-right` | Slides in from its side when scrolled into view | 1s |
| 6 | Philosophy panel | `.anim-left` / `.anim-right` (opposite side) | Slides in from opposite side | 1s |
| 7 | Wooden letter | `.anim-zoom` | Scales 0.72 → 1 + fade | 1s |
| 8 | Panel title/body | `.anim-up` | Rise + fade (body delayed 120ms) | 1s |
| 9 | Philosophy image hover | CSS `:hover` | Subtle zoom (scale 1.06) | 1.4s |
| 10 | Featured cards / generic | `.reveal` | Rise + fade in | 0.9s |
| 11 | Stat counters (About) | `[data-count]` JS | Count up from 0 | 1.6s |
| 12 | Sliders | Swiper | Hero fade, timeline + testimonial carousels | — |

**Trigger engine:** `IntersectionObserver` in `static/js/app.js` watches
`.reveal, .anim-left, .anim-right, .anim-up, .anim-zoom` and adds `.in` when they enter
the viewport (rootMargin `-12%`, like the live site's 1.5× trigger). `prefers-reduced-motion`
and `<noscript>` both force everything visible so content is never hidden.

### Animation CSS (already in `static/css/app.css`)
```css
.anim-left,.anim-right,.anim-up,.anim-zoom{opacity:0;transition:opacity 1s var(--ease),transform 1s var(--ease);}
.anim-left{transform:translateX(-70px);}
.anim-right{transform:translateX(70px);}
.anim-up{transform:translateY(46px);}
.anim-zoom{transform:scale(.72);}
.anim-left.in,.anim-right.in,.anim-up.in,.anim-zoom.in{opacity:1;transform:none;}
```

---

## 3. Convert philosophy R-A-N-G-S → B-C-L  (step by step)

### 3.1 Decide the 3 words (initials must be B, C, L)

| Letter | Word | Body copy (suggested) |
|---|---|---|
| **B** | **BUILD** | We love change, and embrace the simplicity of 'less' in contrast to the vulgarity of 'more.' Consider us bold and blatant carriers of change, in pursuit of effective functionalism and comfort. It is our core purpose to bring forth a revolution in design thinking and contemporary architecture in Bangladesh. |
| **C** | **CRAFT** | Design is a powerful choice we make on your behalf. Every possibility of emotion, material, nature, relationship, work and environment is considered for the greatest quality of living. The result? Beautifully designed homes and offices that move away from old cluttered architecture to modern, minimalist spaces. |
| **L** | **LIVING** | In the end, our creations stand as a testimonial to an exclusive lifestyle. Step inside to experience true safety, luxury and comfort for decades to come. Going green comes naturally to us — tranquil, sustainable spaces you will be proud to live in, and forever enjoy the prestige of our signature. |

> Alternatives: B = BOLD / BALANCE, C = COMFORT / COMMUNITY, L = LIFESTYLE / LEGACY.

### 3.2 Get the wooden letters for B, C, L

You currently have wooden PNGs only for `R A N G S` in `static/img/wood/`.
Choose ONE option:

- **Option A (recommended, no assets needed): CSS wooden letters.**
  Render the letter as text with a wood-gradient. Works for any letter.
- **Option B: real PNGs.** Create/source `static/img/wood/B.png`, `C.png`, `L.png`
  (transparent, ~3D wood) and keep the `<img>` approach.

**Option A — add to `static/css/app.css`:**
```css
.wood-letter{
  font-family:var(--font-display);font-weight:800;line-height:1;
  font-size:clamp(4.5rem,11vw,10rem);
  background:linear-gradient(150deg,#c98a4e 0%,#a8632b 38%,#c98a4e 60%,#8a4f22 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(2px 4px 3px rgba(0,0,0,.2));
}
```

### 3.3 Update the database (3 rows instead of 5)

Run `python manage.py shell` and paste:
```python
from apps.pages.models import PhilosophyBlock

PhilosophyBlock.objects.all().delete()   # remove the 5 RANGS blocks

blocks = [
    ("B","Build",   "build",   "philosophy/live-renaissance.jpg",
     "We love change, and embrace the simplicity of 'less' ... contemporary architecture in Bangladesh."),
    ("C","Craft",   "craft",   "philosophy/live-architecture.jpg",
     "Design is a powerful choice we make on your behalf ... modern, minimalist spaces."),
    ("L","Living",  "living",  "philosophy/live-nurture.jpg",
     "In the end, our creations stand as a testimonial to an exclusive lifestyle ... the prestige of our signature."),
]
for i,(letter,title,anchor,img,body) in enumerate(blocks):
    PhilosophyBlock.objects.create(letter=letter,title=title,anchor=anchor,
                                   image=img,body=body,sort_order=i)
print("blocks:", list(PhilosophyBlock.objects.values_list("letter","title")))
```
> Reuses 3 of the clean downloaded photos. Swap `image=` paths for your own later
> (or upload via Django admin → Pages → Philosophy blocks).

### 3.4 Update the template — `templates/pages/home.html`

The philosophy loop already alternates and applies animations. For **Option A (CSS letters)**
change the letter line from the `<img>` to a `<span>`:
```django
{% for block in philosophy %}
  {% cycle 'norm' 'rev' as row silent %}
  <div id="{{ block.anchor }}" class="phil-block {% if row == 'rev' %}rev{% endif %}">
    <div class="pb-letter">
      <span class="wood-letter anim-zoom">{{ block.letter }}</span>   {# Option A #}
      {# Option B: <img class="wood-letter-img anim-zoom" src="{% static 'img/wood/'|add:block.letter|add:'.png' %}" alt="{{ block.letter }}"> #}
    </div>
    <div class="pb-media {% if row == 'rev' %}anim-left{% else %}anim-right{% endif %}">
      {% if block.image %}<img src="{{ block.image.url }}" alt="{{ block.title }}">{% endif %}
    </div>
    <div class="pb-panel {% if row == 'rev' %}anim-right{% else %}anim-left{% endif %}">
      <h2 class="anim-up">{{ block.title }}</h2>
      <p class="anim-up" style="transition-delay:120ms">{{ block.body }}</p>
    </div>
  </div>
{% endfor %}
```

### 3.5 Bust the cache & verify

CSS/JS are cache-busted by `?v={{ ASSET_V }}` (file mtime, auto-bumps on edit).
After changes: **restart server** + **Ctrl+Shift+R**. You should see 3 blocks B / C / L,
each sliding in as you scroll.

---

## 4. Implementation checklist

- [ ] 3.1 Pick the 3 words (B / C / L)
- [ ] 3.2 Choose wooden-letter Option A (CSS) or B (PNGs); add CSS / add PNGs
- [ ] 3.3 Run the DB shell snippet (deletes 5, creates 3)
- [ ] 3.4 Edit `home.html` philosophy loop (letter span + anim classes)
- [ ] 3.5 Restart server, hard-refresh, scroll to confirm animations
- [ ] (optional) Replace the 3 block images with BCL's own renders via admin

---

## 5. File map (what controls what)

| File | Responsibility |
|---|---|
| `templates/base.html` | Head, fonts, Tailwind config, preloader, asset cache-busting (`?v=ASSET_V`), noscript fallback, JS includes |
| `templates/pages/home.html` | Hero, philosophy zigzag, featured projects |
| `templates/partials/_header.html` | BCL logo lockup, hotline, hamburger, off-canvas menu |
| `templates/partials/_footer.html` | BCL logo, address, nav row, social, copyright |
| `static/css/app.css` | Design tokens (serif/charcoal/gold), hero, `.phil-block`, animation classes, components |
| `static/js/app.js` | Preloader, header scroll, IntersectionObserver (reveal + anim), counters, Swiper sliders |
| `apps/pages/models.py` | `HeroSlide`, `PhilosophyBlock`, `ProjectCategory`, Corporate models |
| `apps/core/context_processors.py` | Injects `site`, `menus`, `ASSET_V` into every template |

### Design tokens (in `:root` of app.css)
```
--color-panel  #2b2d33   charcoal text panels
--color-accent #8a6d3b   gold/brown (also SiteSetting.primary_color)
--color-brown  #7a5f33   beliefs / stat / testimonial panels
--color-orange #f48220   floating action buttons only
--font-serif   "Playfair Display"   headings
--font-display "Plus Jakarta Sans"  wordmark / eyebrow / buttons
--font-body    "Inter"              body text
```
