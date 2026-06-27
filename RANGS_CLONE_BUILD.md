# RangsClone — Real Estate / Construction Platform

**A fully dynamic clone of rangsproperties.com built with Django 5 + HTMX + Alpine.js + vanilla JS.**

This document is the single source of truth for building the project. Hand it to Claude Code or follow it section by section. Everything that appears on a page is database-driven and editable from the Django admin — nothing is hardcoded.

---

## 0. Goal & Principles

1. **Pixel-close clone** of the structure, sections, and feel of rangsproperties.com (a premium real-estate developer site).
2. **Fully dynamic** — every block (hero slides, philosophy section, projects, amenities, timeline, stats, testimonials, blog, careers, menus, footer, site settings) comes from models and is editable in admin.
3. **Design is the top priority** — premium, minimal, architectural. Big imagery, generous whitespace, smooth scroll, tasteful motion. Orange accent (`#F48220`) on near-black/white.
4. **HTMX-first interactivity** — project filtering, "load more", enquiry/feedback/contact/career forms, all without full page reloads.
5. **Seed data with free images** — a management command populates realistic demo content using free architecture photos (Picsum + curated Unsplash/Pexels direct URLs), downloaded into `media/`.

---

## 1. Tech Stack

| Layer | Choice | Notes |
|---|---|---|
| Backend | **Django 5.x** | Class-based + function views mixed |
| Interactivity | **HTMX 2.x** | Partial swaps for filters, forms, load-more |
| Micro-state | **Alpine.js 3.x** | Dropdowns, tabs, mobile menu, lightbox toggles |
| Animation | **GSAP 3 + ScrollTrigger** | Reveal-on-scroll, parallax, counters |
| Smooth scroll | **Lenis** | Premium inertia scroll (optional but recommended) |
| Sliders | **Swiper.js** | Hero slider, gallery, testimonials |
| Lightbox | **GLightbox** | Project showcase gallery |
| CSS | **Tailwind CSS (CLI build) + small custom layer (DECIDED)** | Tailwind for layout/utilities; a thin `app.css` custom layer for design tokens (CSS vars), philosophy panels, hover/motion details, and anything Tailwind makes awkward |
| DB | **PostgreSQL 16** | SQLite fine for local dev |
| Cache / queue | **Redis + Celery** | Async email on enquiry/career (optional Phase 2) |
| Images | **Pillow + django-imagekit** | Auto thumbnails / responsive variants |
| Forms | Native Django Forms | Rendered as HTMX partials |
| Deploy | Gunicorn + Nginx (or Caddy) on Hetzner VPS | Mirrors your existing stack |

> No SPA framework. HTMX returns HTML partials; Alpine handles tiny client state; GSAP handles motion.

---

## 2. Information Architecture (Pages → URLs)

| Page | URL | Source |
|---|---|---|
| Home | `/` | HeroSlide, PhilosophyBlock, ProjectCategory, featured Projects |
| About Us | `/about-us/` | TimelineEvent, CoreBelief, CompanyStat, Testimonial |
| Corporate Info | `/corporate-information/` | CorporatePage (rich text), Director/board, downloads |
| Projects (list) | `/projects/` | Project (filter: status, type, location) + pagination |
| Project detail | `/projects/<slug>/` | Project + Specification + GalleryImage + Amenity + EnquiryForm |
| Stories (blog list) | `/blog/` | Post, Category |
| Story detail | `/blog/<slug>/` | Post |
| Press & Media | `/press-and-media/` | PressItem (news, downloads, videos) |
| Career (list) | `/career/` | JobOpening |
| Career detail / apply | `/career/<slug>/` | JobOpening + JobApplication form |
| Contact | `/contact-us/` | SiteSetting (address/map) + ContactMessage form |
| Feedback (modal) | global | Feedback form (HTMX, site-wide) |
| Sitemap / robots | `/sitemap.xml`, `/robots.txt` | django.contrib.sitemaps |

---

## 3. Django App Structure

```
rangsclone/
├── config/                 # settings, urls, wsgi/asgi
│   ├── settings/
│   │   ├── base.py
│   │   ├── dev.py
│   │   └── prod.py
│   ├── urls.py
│   └── celery.py
├── apps/
│   ├── core/               # SiteSetting, Menu, MenuItem, SocialLink, base mixins, context processors
│   ├── pages/              # Home blocks: HeroSlide, PhilosophyBlock, ProjectCategory, generic Page
│   ├── projects/           # Project, Specification, GalleryImage, Amenity, Location, Enquiry
│   ├── about/              # TimelineEvent, CoreBelief, CompanyStat, Testimonial
│   ├── blog/               # Post, Category, Tag
│   ├── press/              # PressItem
│   ├── careers/            # JobOpening, JobApplication
│   └── contact/            # ContactMessage, Feedback
├── templates/
│   ├── base.html
│   ├── partials/           # _header, _footer, _feedback_modal, _project_card, _pagination
│   ├── pages/
│   ├── projects/
│   │   └── partials/_project_grid.html   # HTMX swap target
│   ├── about/ blog/ press/ careers/ contact/
├── static/
│   ├── src/                # tailwind input.css, js modules
│   ├── css/  js/  img/
├── media/                  # uploaded + seeded images
├── scripts/
│   └── seed.py             # or management command
└── manage.py
```

---

## 4. Data Models (the heart of "fully dynamic")

> All models inherit a `TimeStampedModel` (`created_at`, `updated_at`) and most have `is_active` + `sort_order`. Slugs auto-generated. Image fields use `upload_to` with date folders.

### 4.1 `core` app

```python
class SiteSetting(SingletonModel):           # django-solo
    company_name        = CharField()
    logo                = ImageField()
    logo_dark           = ImageField(blank=True)
    favicon             = ImageField(blank=True)
    primary_color       = CharField(default="#F48220")
    address             = TextField()
    hotline             = CharField()          # e.g. 16677
    email               = EmailField()
    google_map_embed    = TextField()          # iframe src
    footer_about        = TextField(blank=True)
    meta_description     = TextField(blank=True)
    og_image            = ImageField(blank=True)

class SocialLink(models.Model):
    setting   = FK(SiteSetting)
    platform  = CharField(choices=[facebook, instagram, youtube, linkedin, x])
    url       = URLField()
    sort_order = PositiveIntegerField(default=0)

class Menu(models.Model):                      # "main", "footer"
    key   = SlugField(unique=True)
    title = CharField()

class MenuItem(models.Model):
    menu      = FK(Menu, related_name="items")
    label     = CharField()
    url       = CharField()                     # named route or path
    parent    = FK("self", null=True, blank=True)  # for dropdowns
    sort_order = PositiveIntegerField(default=0)
    is_active = BooleanField(default=True)
```

### 4.2 `pages` app (home blocks)

```python
class HeroSlide(models.Model):
    image       = ImageField(upload_to="hero/")
    image_mobile = ImageField(blank=True)
    heading     = CharField(blank=True)
    subheading  = TextField(blank=True)
    cta_label   = CharField(blank=True)
    cta_url     = CharField(blank=True)
    sort_order  = PositiveIntegerField(default=0)
    is_active   = BooleanField(default=True)

class PhilosophyBlock(models.Model):
    # The R-A-N-G-S section: Renaissance / Architecture / Nurture / Geometry / Signature
    letter      = CharField(max_length=1)       # R, A, N, G, S
    title       = CharField()                    # RENAISSANCE
    body        = TextField()
    image       = ImageField(upload_to="philosophy/")
    anchor      = SlugField()                     # go-renaissance
    sort_order  = PositiveIntegerField(default=0)

class ProjectCategory(models.Model):
    # Completed / Ongoing / Upcoming / Flagship — used as status + home nav
    name        = CharField()
    slug        = SlugField(unique=True)
    sort_order  = PositiveIntegerField(default=0)
    show_on_home = BooleanField(default=True)
```

### 4.3 `projects` app (core)

```python
class Location(models.Model):
    name = CharField(unique=True)               # Gulshan, Dhanmondi, Uttara...
    slug = SlugField(unique=True)

class Project(TimeStampedModel):
    TYPE = [("residential","Residential"),("commercial","Commercial"),
            ("mixed","Residential cum Commercial")]
    title            = CharField()
    slug             = SlugField(unique=True)
    category         = FK(ProjectCategory)        # status: completed/ongoing/upcoming/flagship
    project_type     = CharField(choices=TYPE)
    location         = FK(Location)
    short_tagline    = CharField(blank=True)      # card subtitle
    design_philosophy = TextField()               # detail hero paragraph
    cover_image      = ImageField(upload_to="projects/cover/")
    card_image       = ImageField(upload_to="projects/card/", blank=True)
    hero_video       = FileField(blank=True)      # optional mp4 like the real site
    year             = PositiveIntegerField(null=True, blank=True)
    is_featured      = BooleanField(default=False)
    is_active        = BooleanField(default=True)
    sort_order       = PositiveIntegerField(default=0)
    # SEO
    meta_title       = CharField(blank=True)
    meta_description = TextField(blank=True)

class Specification(models.Model):
    # key/value rows shown in the spec table (fully flexible)
    project = FK(Project, related_name="specs")
    label   = CharField()        # Address / Land Area / Building Height / Unit Size / No. of Unit / Design Consultant
    value   = CharField()
    sort_order = PositiveIntegerField(default=0)

class GalleryImage(models.Model):
    project   = FK(Project, related_name="gallery")
    image     = ImageField(upload_to="projects/gallery/")
    caption   = CharField(blank=True)
    sort_order = PositiveIntegerField(default=0)

class Amenity(models.Model):
    name  = CharField()                # Lobby Lounge, 5 Star Gym, Landscaping
    icon  = ImageField(upload_to="amenities/")   # or SVG/icon class
    slug  = SlugField(unique=True)

class ProjectAmenity(models.Model):    # M2M through (keeps ordering)
    project = FK(Project, related_name="amenities")
    amenity = FK(Amenity)
    sort_order = PositiveIntegerField(default=0)

class Enquiry(TimeStampedModel):       # from project detail form
    project = FK(Project, null=True, blank=True)
    name    = CharField()
    email   = EmailField()
    phone   = CharField()
    message = TextField(blank=True)
    is_read = BooleanField(default=False)
```

### 4.4 `about` app

```python
class TimelineEvent(models.Model):
    year  = PositiveIntegerField()
    title = CharField()
    body  = TextField()
    image = ImageField(upload_to="timeline/")
    sort_order = PositiveIntegerField(default=0)   # display newest→oldest

class CoreBelief(models.Model):        # tabs: Design/Construction/Safety/Signature/Lifestyle
    title = CharField()
    slug  = SlugField()
    body  = TextField()
    image = ImageField(blank=True)
    sort_order = PositiveIntegerField(default=0)

class CompanyStat(models.Model):       # animated counters
    label  = CharField()               # Projects / Years of Experience / Locations / Sq Ft Built
    value  = PositiveIntegerField()
    suffix = CharField(blank=True)     # "+", "M +"
    sort_order = PositiveIntegerField(default=0)

class Testimonial(models.Model):       # "Compliments"
    name      = CharField()
    project_line = CharField()         # "Rangs Babylonia, Commercial Project in Tejgaon"
    quote     = TextField()
    photo     = ImageField(upload_to="testimonials/")
    video_url = URLField(blank=True)   # YouTube "Visit link"
    sort_order = PositiveIntegerField(default=0)
```

### 4.5 `blog`, `press`, `careers`, `contact`

```python
# blog
class Category(models.Model): name, slug
class Post(TimeStampedModel):
    title, slug, category(FK), cover_image, excerpt, body(rich text),
    author, published_at, is_published, meta_*

# press
class PressItem(TimeStampedModel):
    TYPE = [("news","News"),("video","Video"),("download","Download")]
    title, slug, type, cover_image, source, external_url, file, published_at, body

# careers
class JobOpening(TimeStampedModel):
    title, slug, department, location, employment_type, description(rich),
    requirements(rich), deadline(date), is_open(bool)
class JobApplication(TimeStampedModel):
    job(FK), name, email, phone, cover_letter(text), resume(FileField), status

# contact
class ContactMessage(TimeStampedModel):
    name, email, phone, subject, message, is_read
class Feedback(TimeStampedModel):       # site-wide modal
    name(blank), email(blank), message, page_url
```

---

## 5. Page-by-Page Build Spec

### 5.1 Home `/`
1. **Hero slider** — full-viewport Swiper of `HeroSlide`, autoplay + fade, vertical pagination dots, scroll-down arrow. Mobile uses `image_mobile`.
2. **RANGS philosophy** — sticky/scroll-pinned section. Letters R‑A‑N‑G‑S act as anchor nav (`#go-renaissance` …). Each `PhilosophyBlock` is a full panel: large image left/right alternating, big title, body. GSAP reveal + parallax on the image.
3. **Properties categories** — `ProjectCategory.show_on_home` rendered as Completed / Ongoing / Upcoming / Flagship cards linking to `/projects/?category=<slug>`.
4. **Featured projects** — `Project.is_featured` grid (3–4), hover zoom + title slide-in.
5. **Floating hotline button** + **feedback** launcher (global, from `core`).

### 5.2 Projects `/projects/`
- **Filter bar** (sticky): three selects — **Status** (ProjectCategory), **Type** (residential/commercial/mixed), **Location** (Location). Optional hero mp4 banner.
- **HTMX behaviour:** changing any select fires `hx-get="/projects/"` with `hx-target="#project-grid"`, `hx-push-url="true"`, `hx-swap="innerHTML"`. Server returns `partials/_project_grid.html` only.
- **Grid:** 8 per page (`per-page=8`), each card = `card_image` + title + location label, hover reveal. Card → `/projects/<slug>/`.
- **Load more (DECIDED):** a "Load More" button — `hx-get` next page, `hx-target="#project-grid"`, `hx-swap="beforeend"` appending cards. The button itself sits in an `#load-more-wrap` that the server re-renders each request (with the next page number, or removed when no more pages). Premium feel, no numbered pagination. Page state still reflected via `hx-push-url` so deep links work.

### 5.3 Project detail `/projects/<slug>/`
1. Hero: `cover_image` or `hero_video`, project title overlay.
2. Sticky in-page nav: **Specification · Showcase · Amenities** (smooth-scroll anchors).
3. **Design Philosophy** paragraph.
4. **Specification** — render `Specification` rows as 2-column tables (split into two table cards like the original).
5. **Showcase** — `GalleryImage` masonry/grid → GLightbox gallery.
6. **Amenities** — icon grid from `ProjectAmenity`.
7. **Enquiry form** — HTMX `POST` → returns inline success partial (no reload). Saves `Enquiry`, optional Celery email.

### 5.4 About `/about-us/`
- **Timeline** — horizontal Swiper of `TimelineEvent` (year + title + image), prev/next nav, year text large. GSAP pin + horizontal scroll optional.
- **Core Beliefs** — Alpine tabs (Design/Construction/Safety/Signature/Lifestyle) from `CoreBelief`.
- **"What made us" stats** — `CompanyStat` counters animating 0→value on scroll into view (GSAP/IntersectionObserver), with `suffix`.
- **Compliments** — `Testimonial` Swiper, photo + quote + name + project_line + YouTube link.

### 5.5 Blog / Press / Career / Contact
- **Blog list:** card grid, category filter (HTMX), pagination. Detail = rich body + share.
- **Press:** tabbed by type (News/Video/Download), HTMX filter.
- **Career list:** `JobOpening` accordion (Alpine). Detail page has **apply form** (HTMX, file upload for resume).
- **Contact:** address + hotline + email + Google map iframe (`SiteSetting.google_map_embed`) + `ContactMessage` form (HTMX success swap).

### 5.6 Global
- **Header:** dynamic `Menu(key="main")`, transparent over hero → solid on scroll (Alpine + scroll listener). Mobile off-canvas menu.
- **Footer:** logo, address, hotline, email, `Menu(key="footer")`, `SocialLink`s, copyright with `{% now "Y" %}`.
- **Feedback modal:** global slide-in, HTMX submit.
- **Preloader:** logo fade (matches original).
- **Back-to-top** button.

---

## 6. HTMX Interaction Map

| Action | Trigger | Request | Target | Swap |
|---|---|---|---|---|
| Filter projects | `change` on selects | `GET /projects/?category=&type=&location=` | `#project-grid` | innerHTML + `hx-push-url` |
| Load more projects | click | `GET /projects/?page=N` | `#project-grid` | beforeend |
| Submit enquiry | submit | `POST /projects/<slug>/enquiry/` | `#enquiry-wrap` | innerHTML (success card) |
| Submit contact | submit | `POST /contact-us/` | `#contact-form-wrap` | innerHTML |
| Submit feedback | submit | `POST /feedback/` | `#feedback-body` | innerHTML |
| Apply to job | submit (multipart) | `POST /career/<slug>/apply/` | `#apply-wrap` | innerHTML |
| Filter blog/press | `change` | `GET ...?cat=` | `#post-grid` | innerHTML |

**View pattern (server detects HTMX):**
```python
def project_list(request):
    qs = Project.objects.filter(is_active=True).select_related("location","category")
    if c := request.GET.get("category"): qs = qs.filter(category__slug=c)
    if t := request.GET.get("type"):     qs = qs.filter(project_type=t)
    if l := request.GET.get("location"): qs = qs.filter(location__slug=l)
    page = Paginator(qs, 8).get_page(request.GET.get("page"))
    template = "projects/partials/_project_grid.html" if request.htmx else "projects/list.html"
    return render(request, template, {"page_obj": page})
```
Use **django-htmx** middleware so `request.htmx` is available.

---

## 7. Design System (top priority)

### 7.1 Tokens (`static/src/input.css` / CSS vars)
```css
:root{
  --color-bg:        #0E0E0E;   /* near-black sections */
  --color-surface:   #FFFFFF;
  --color-ink:       #141414;
  --color-muted:     #6B6B6B;
  --color-line:      #E7E7E7;
  --color-accent:    #F48220;   /* Rangs orange */
  --color-accent-700:#D96E12;
  --font-display: "Plus Jakarta Sans","Hind Siliguri",sans-serif; /* Bangla-safe fallback */
  --font-body:    "Inter","Hind Siliguri",sans-serif;
  --maxw: 1320px;
  --gutter: clamp(16px,4vw,64px);
  --radius: 14px;
  --ease: cubic-bezier(.16,1,.3,1);
}
```
> Include **Hind Siliguri** / **Noto Sans Bengali** so Bangla content renders cleanly (matches your audience).

### 7.2 Type scale
- Display: `clamp(2.6rem, 6vw, 6rem)`, tight tracking, uppercase for philosophy titles.
- H2: `clamp(1.8rem, 3vw, 3rem)`.
- Body: 16–18px, line-height 1.7, `--color-muted` for secondary.

### 7.3 Layout & feel
- Generous whitespace, `--maxw` container, full-bleed image sections.
- Alternating image/text panels in philosophy.
- Hover: image scale `1.05`, overlay title slide-up, accent underline grow.
- Buttons: solid accent + ghost (outline). Pill radius.

### 7.4 Motion (GSAP + ScrollTrigger)
- `.reveal` → fade + 24px rise, stagger children.
- Hero text: slight parallax on scroll.
- Stat counters: tween 0→value on enter.
- Lenis smooth scroll; respect `prefers-reduced-motion`.
- Page transition: fade overlay between navigations (optional).

> **Design rule:** restraint. Premium = fewer, slower, well-eased animations. No bounce, no spin.

---

## 8. Seed Data + Free Images

A management command `python manage.py seed_demo` populates everything with realistic content and **downloads free images** into `media/`.

### 8.1 Free image sources (no API key, hotlink/download OK)
- **Lorem Picsum** — deterministic, instant: `https://picsum.photos/seed/<seed>/1600/1000`
- **Pexels / Unsplash direct file URLs** — curated architecture shots (use direct `images.pexels.com` / `images.unsplash.com` file links).
- Categories to fetch: building exteriors, lobbies, apartments, interiors, city skylines, construction, amenities (gym/pool/garden), portraits (testimonials), team.

### 8.2 Seed script approach
```python
# scripts/seed.py (or apps/core/management/commands/seed_demo.py)
import requests, random
from django.core.files.base import ContentFile

ARCH_SEEDS = ["tower","lobby","facade","skyline","interior","balcony",
              "pool","gym","garden","atrium","penthouse","cityscape"]

def fetch(seed, w=1600, h=1000):
    url = f"https://picsum.photos/seed/{seed}/{w}/{h}"
    r = requests.get(url, timeout=20); r.raise_for_status()
    return ContentFile(r.content, name=f"{seed}.jpg")

# Then: instance.image.save(name, fetch(seed), save=True)
```
> Picsum guarantees a working image for every seed, so seeding never breaks offline-of-API. Swap individual records to curated Unsplash/Pexels URLs where you want specific “real” architecture shots. Keep a `--no-images` flag for fast schema testing.

### 8.3 Demo content quantities
| Model | Count |
|---|---|
| HeroSlide | 5 |
| PhilosophyBlock | 5 (R,A,N,G,S) with the original copy themes (Renaissance/Architecture/Nurture/Geometry/Signature) |
| ProjectCategory | 4 (Completed, Ongoing, Upcoming, Flagship) |
| Location | ~15 (Gulshan, Dhanmondi, Banani, Uttara, Bashundhara R/A, Mirpur, Tejgaon, Baridhara, Lalbagh, Diabari…) |
| Project | 16–24 (mix of types/categories), each with 4–6 specs, 6–8 gallery images, 3–5 amenities |
| Amenity | ~12 (Lobby Lounge, 5 Star Gym, Landscaping, Rooftop, Parking, Generator, Lift, Security, CCTV, Intercom, Community Hall, Prayer Space) |
| TimelineEvent | ~18 (1996 → 2026) |
| CoreBelief | 5 |
| CompanyStat | 4 (Projects 100+, Years 28+, Locations 20+, Sq Ft 10M+) |
| Testimonial | 4–6 |
| Post | 6 |
| PressItem | 6 |
| JobOpening | 4 |
| SiteSetting | 1 (singleton) + social links + menus |

> Write the seed copy in **English with optional Bangla variants** in a `lang` field if you want bilingual later. Keep your content rule of warm, human tone for testimonials/blog.

---

## 9. Admin Configuration
- Register all models; use **inlines**: `Specification`, `GalleryImage`, `ProjectAmenity` inline under `Project`; `SocialLink` under `SiteSetting`; `MenuItem` under `Menu`.
- `list_display`, `list_editable` for `sort_order`/`is_active`, `prepopulated_fields` for slugs, `search_fields`, `list_filter` (category/type/location).
- Use **django-solo** for `SiteSetting`, **adminsortable2** for drag-ordering, **django-ckeditor / TinyMCE** for rich text (blog, careers, corporate, core beliefs).
- Image preview thumbnails in admin via `imagekit`.
- Mark `Enquiry`, `ContactMessage`, `Feedback`, `JobApplication` read-only-ish with `is_read` toggles; export to CSV action.

---

## 10. Dependencies

```txt
Django>=5.0,<5.2
psycopg[binary]
django-htmx
django-solo
django-admin-sortable2
django-ckeditor-5
django-imagekit
Pillow
python-dotenv
whitenoise
gunicorn
requests            # seed image download
celery              # optional phase 2
redis               # optional phase 2
django-debug-toolbar # dev
```
Frontend (CDN for speed, or npm for Tailwind build):
- htmx.org@2, alpinejs@3, gsap@3 (+ ScrollTrigger), swiper@11, glightbox, @studio-freight/lenis.
- Tailwind via standalone CLI → `static/css/app.css`.

---

## 11. Folder of Templates (key partials)

```
templates/
  base.html                       # head, fonts, preloader, header, {% block %}, footer, feedback modal, scripts
  partials/
    _header.html  _footer.html  _feedback_modal.html
    _project_card.html  _pagination.html  _social.html
  pages/home.html
  projects/list.html
  projects/detail.html
  projects/partials/_project_grid.html      # HTMX target
  projects/partials/_enquiry_success.html
  about/about.html
  blog/list.html  blog/detail.html
  careers/list.html  careers/detail.html
  contact/contact.html
```

---

## 12. Build Phases (checklist)

**Phase 0 — Setup**
- [ ] Project + split settings (dev/prod), `.env`, Postgres, whitenoise, Tailwind CLI, base.html with fonts + CDN libs.

**Phase 1 — Core + design shell**
- [ ] `core` models (SiteSetting, Menu, MenuItem, SocialLink) + context processor.
- [ ] base.html, dynamic header/footer, preloader, feedback modal, design tokens, GSAP/Lenis wiring.

**Phase 2 — Projects (the core)**
- [ ] Models + admin inlines. List view with HTMX filters + load-more. Detail page with spec/showcase/amenities/enquiry. GLightbox.

**Phase 3 — Home**
- [ ] Hero Swiper, RANGS philosophy scroll section, category cards, featured grid.

**Phase 4 — About**
- [ ] Timeline Swiper, core-beliefs tabs, animated stat counters, testimonials.

**Phase 5 — Content sections**
- [ ] Blog, Press, Careers (+apply), Contact (+map), Corporate Info.

**Phase 6 — Seed + polish**
- [ ] `seed_demo` command with image download. SEO (meta tags, sitemap, OG), 404/500 pages, responsive QA, Lighthouse pass, `prefers-reduced-motion`.

**Phase 7 — Deploy**
- [ ] Gunicorn + Nginx/Caddy on Hetzner, HTTPS (Certbot/Caddy auto), `collectstatic` (load `.env` first), Celery+Redis if used, GitHub Actions auto-deploy.

---

## 13. Setup Commands

```bash
# create & activate venv
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# tailwind (standalone CLI)
tailwindcss -i static/src/input.css -o static/css/app.css --watch

# db
python manage.py makemigrations && python manage.py migrate
python manage.py createsuperuser

# seed demo content + free images
python manage.py seed_demo          # add --no-images to skip downloads

python manage.py runserver
```

---

## 14. Acceptance Criteria
- [ ] Every visible block is editable in admin; nothing hardcoded.
- [ ] Project filters + load-more work without full reload and update the URL.
- [ ] All forms (enquiry, contact, feedback, apply) submit via HTMX with inline success states and persist to DB.
- [ ] Seed command produces a fully populated, image-rich site on a clean DB.
- [ ] Design: premium, responsive (mobile→desktop), smooth scroll + tasteful reveal animations, orange accent system, Bangla-safe fonts.
- [ ] Lighthouse: Performance ≥ 85, Accessibility ≥ 95, SEO ≥ 95.

---

*Build it phase by phase. Start with `core` + `projects` since they carry the design language and the dynamic engine; the rest plugs into the same patterns.*
