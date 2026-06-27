# RangsClone

A fully dynamic real-estate / construction platform — a clone of
rangsproperties.com built with **Django 5 + HTMX + Alpine.js + GSAP**.
Every visible block is database-driven and editable from the Django admin.

Built per [`RANGS_CLONE_BUILD.md`](RANGS_CLONE_BUILD.md).

## Stack

- **Django 5** (split settings: `config/settings/{base,dev,prod}.py`)
- **HTMX 2** — project filters, load-more, all forms (no full reloads)
- **Alpine.js 3** — menus, tabs, modals
- **GSAP + ScrollTrigger** — reveal-on-scroll, parallax, counters
- **Swiper / GLightbox** — hero, timeline, testimonials, gallery
- **Tailwind (Play CDN)** + custom design layer (`static/css/app.css`)
- **SQLite** for dev, **PostgreSQL** for prod
- `django-htmx`, `django-solo`, `django-admin-sortable2`, `whitenoise`

## Apps

| App | Responsibility |
|---|---|
| `core` | SiteSetting (singleton), Menu/MenuItem, SocialLink, context processor, sitemaps, **seed_demo** command |
| `pages` | Home blocks: HeroSlide, PhilosophyBlock (R-A-N-G-S), ProjectCategory, generic Page |
| `projects` | Project, Specification, GalleryImage, Amenity, Location, Enquiry |
| `about` | TimelineEvent, CoreBelief, CompanyStat, Testimonial |
| `blog` / `press` / `careers` / `contact` | Stories, press items, jobs + applications, contact + feedback |

## Quick start

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed_demo          # add --no-images for fast schema-only seed
python manage.py createsuperuser    # or use the demo admin below
python manage.py runserver
```

Visit <http://127.0.0.1:8731/> and the admin at `/admin/`.

The `seed_demo` command downloads ~240 free architecture images from
Lorem Picsum into `media/`, and populates hero slides, the R-A-N-G-S
philosophy, 20 projects (with specs/gallery/amenities), the about-page
timeline/beliefs/stats/testimonials, blog, press, careers, menus and site
settings. Flags: `--no-images` (skip downloads), `--flush` (wipe demo data first).

## Key URLs

| Page | URL |
|---|---|
| Home | `/` |
| About | `/about-us/` |
| Projects (HTMX filter + load-more) | `/projects/` |
| Project detail (+ enquiry) | `/projects/<slug>/` |
| Stories | `/blog/` · `/blog/<slug>/` |
| Press & Media | `/press-and-media/` |
| Career (+ apply) | `/career/` · `/career/<slug>/` |
| Contact (+ map) | `/contact-us/` |
| Sitemap / robots | `/sitemap.xml` · `/robots.txt` |

## Production

`config/settings/prod.py` reads from `.env` (see `.env.example`): `SECRET_KEY`,
`ALLOWED_HOSTS`, `DATABASE_URL` (PostgreSQL), `CSRF_TRUSTED_ORIGINS`. Serve with
Gunicorn behind Nginx/Caddy; `python manage.py collectstatic` for static assets
(WhiteNoise-served).
