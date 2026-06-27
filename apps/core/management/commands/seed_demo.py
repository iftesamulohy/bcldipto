"""
Populate the database with realistic demo content and (optionally) download
free architecture images from Lorem Picsum into media/.

Usage:
    python manage.py seed_demo                # full seed with images
    python manage.py seed_demo --no-images    # fast, schema-only content
    python manage.py seed_demo --flush        # wipe demo data first
"""
import random
from datetime import date, timedelta

import requests
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify

from apps.about.models import CompanyStat, CoreBelief, Testimonial, TimelineEvent
from apps.blog.models import Category, Post
from apps.careers.models import JobOpening
from apps.contact.models import ContactMessage, Feedback
from apps.core.models import Menu, MenuItem, SiteSetting, SocialLink
from apps.pages.models import HeroSlide, PhilosophyBlock, ProjectCategory
from apps.press.models import PressItem
from apps.projects.models import (
    Amenity,
    GalleryImage,
    Location,
    Project,
    ProjectAmenity,
    Specification,
)

PICSUM = "https://picsum.photos/seed/{seed}/{w}/{h}"


class Command(BaseCommand):
    help = "Seed the database with demo content + free images."

    def add_arguments(self, parser):
        parser.add_argument("--no-images", action="store_true", help="Skip image downloads")
        parser.add_argument("--flush", action="store_true", help="Delete existing demo data first")

    def handle(self, *args, **opts):
        self.no_images = opts["no_images"]
        if opts["flush"]:
            self._flush()
        self.stdout.write(self.style.WARNING("Seeding demo content…"))
        self.seed_site()
        self.seed_menus()
        self.seed_pages()
        cats = self.seed_categories()
        locs = self.seed_locations()
        ams = self.seed_amenities()
        self.seed_projects(cats, locs, ams)
        self.seed_about()
        self.seed_blog()
        self.seed_press()
        self.seed_careers()
        self.seed_inbox()
        self.stdout.write(self.style.SUCCESS("✓ Seed complete."))

    # ---- helpers ----------------------------------------------------------
    def img(self, seed, w=1600, h=1000):
        """Return a ContentFile of a Picsum image, or None when --no-images."""
        if self.no_images:
            return None
        try:
            url = PICSUM.format(seed=seed, w=w, h=h)
            r = requests.get(url, timeout=25)
            r.raise_for_status()
            return ContentFile(r.content, name=f"{slugify(seed)}.jpg")
        except Exception as exc:  # noqa: BLE001
            self.stdout.write(self.style.ERROR(f"  image '{seed}' failed: {exc}"))
            return None

    def set_image(self, instance, field, seed, w=1600, h=1000):
        content = self.img(seed, w, h)
        if content:
            getattr(instance, field).save(content.name, content, save=True)

    def _flush(self):
        self.stdout.write(self.style.WARNING("Flushing demo data…"))
        for model in [
            GalleryImage, Specification, ProjectAmenity, Project, Amenity, Location,
            HeroSlide, PhilosophyBlock, ProjectCategory, TimelineEvent, CoreBelief,
            CompanyStat, Testimonial, Post, Category, PressItem, JobOpening,
            MenuItem, Menu, SocialLink, ContactMessage, Feedback,
        ]:
            model.objects.all().delete()

    # ---- site -------------------------------------------------------------
    def seed_site(self):
        s = SiteSetting.get_solo()
        s.company_name = "Rangs Properties"
        s.primary_color = "#F48220"
        s.address = "Rangs Babylonia, 246 Tejgaon I/A,\nDhaka 1208, Bangladesh"
        s.hotline = "16677"
        s.email = "info@rangsproperties.com"
        s.footer_about = (
            "Rangs Properties has been shaping the skyline of Bangladesh for over "
            "two decades — crafting homes and landmarks defined by architecture, "
            "engineering integrity and human-centred design."
        )
        s.meta_description = (
            "Rangs Properties — premium residential and commercial real estate "
            "developments across Bangladesh."
        )
        s.google_map_embed = "https://www.google.com/maps?q=Tejgaon+Dhaka&output=embed"
        s.save()
        self.set_image(s, "og_image", "rangs-og", 1200, 630)

        SocialLink.objects.all().delete()
        for i, (p, u) in enumerate([
            ("facebook", "https://facebook.com"),
            ("instagram", "https://instagram.com"),
            ("youtube", "https://youtube.com"),
            ("linkedin", "https://linkedin.com"),
        ]):
            SocialLink.objects.create(setting=s, platform=p, url=u, sort_order=i)
        self.stdout.write("  · site settings")

    def seed_menus(self):
        Menu.objects.all().delete()
        main = Menu.objects.create(key="main", title="Main Navigation")
        for i, (label, url) in enumerate([
            ("Home", "/"),
            ("About Us", "/about-us/"),
            ("Projects", "/projects/"),
            ("Stories", "/blog/"),
            ("Press & Media", "/press-and-media/"),
            ("Career", "/career/"),
            ("Contact", "/contact-us/"),
        ]):
            MenuItem.objects.create(menu=main, label=label, url=url, sort_order=i)

        footer = Menu.objects.create(key="footer", title="Footer")
        for i, (label, url) in enumerate([
            ("About Us", "/about-us/"),
            ("Projects", "/projects/"),
            ("Stories", "/blog/"),
            ("Career", "/career/"),
            ("Contact", "/contact-us/"),
        ]):
            MenuItem.objects.create(menu=footer, label=label, url=url, sort_order=i)
        self.stdout.write("  · menus")

    def seed_pages(self):
        # Hero slides
        slides = [
            ("Architecture that endures", "Landmark residences and commercial spaces designed for generations."),
            ("Where design meets life", "Thoughtful spaces shaped around how people truly live."),
            ("Building the skyline of tomorrow", "Two decades of engineering excellence and design integrity."),
            ("Crafted with intent", "Every detail considered — from foundation to finish."),
            ("Your address of distinction", "Premium developments in Dhaka's most sought-after locations."),
        ]
        for i, (h, sub) in enumerate(slides):
            slide = HeroSlide.objects.create(
                heading=h, subheading=sub, cta_label="Explore Projects",
                cta_url="/projects/", sort_order=i,
            )
            self.set_image(slide, "image", f"hero-{i}", 1920, 1080)

        # Philosophy R-A-N-G-S
        phil = [
            ("R", "Renaissance", "A rebirth of urban living — reimagining how spaces inspire, restore and elevate everyday life."),
            ("A", "Architecture", "Form and function in dialogue. Architecture that respects context while defining a new standard."),
            ("N", "Nurture", "Communities designed to nurture wellbeing — light, air, greenery and connection at the core."),
            ("G", "Geometry", "Precision in proportion. Geometry that brings order, rhythm and timeless balance to every façade."),
            ("S", "Signature", "A signature of trust. Craftsmanship and integrity that turn a building into a landmark."),
        ]
        for i, (letter, title, body) in enumerate(phil):
            b = PhilosophyBlock.objects.create(
                letter=letter, title=title, body=body,
                anchor=f"go-{slugify(title)}", sort_order=i,
            )
            self.set_image(b, "image", f"phil-{slugify(title)}", 1200, 1500)
        self.stdout.write("  · hero + philosophy")

    def seed_categories(self):
        data = [
            ("Completed", "Delivered landmarks ready to call home."),
            ("Ongoing", "Under construction, rising with precision."),
            ("Upcoming", "Future addresses, now taking shape."),
            ("Flagship", "Our most distinguished signature developments."),
        ]
        cats = []
        for i, (name, desc) in enumerate(data):
            c, _ = ProjectCategory.objects.get_or_create(
                slug=slugify(name),
                defaults={"name": name, "description": desc, "sort_order": i},
            )
            self.set_image(c, "image", f"cat-{slugify(name)}", 1000, 1300)
            cats.append(c)
        self.stdout.write("  · categories")
        return cats

    def seed_locations(self):
        names = [
            "Gulshan", "Dhanmondi", "Banani", "Uttara", "Bashundhara R/A",
            "Mirpur", "Tejgaon", "Baridhara", "Lalbagh", "Diabari",
            "Mohammadpur", "Motijheel", "Wari", "Khilgaon", "Cantonment",
        ]
        locs = [
            Location.objects.get_or_create(slug=slugify(n), defaults={"name": n})[0]
            for n in names
        ]
        self.stdout.write("  · locations")
        return locs

    def seed_amenities(self):
        names = [
            "Lobby Lounge", "5 Star Gym", "Landscaping", "Rooftop Garden",
            "Parking", "Generator", "Lift", "24/7 Security", "CCTV",
            "Intercom", "Community Hall", "Prayer Space",
        ]
        ams = []
        for n in names:
            a, _ = Amenity.objects.get_or_create(slug=slugify(n), defaults={"name": n})
            self.set_image(a, "icon", f"amenity-{slugify(n)}", 200, 200)
            ams.append(a)
        self.stdout.write("  · amenities")
        return ams

    def seed_projects(self, cats, locs, ams):
        adjectives = ["Babylonia", "Aurora", "Skyline", "Meridian", "Solace",
                      "Horizon", "Lumière", "Crest", "Atrium", "Serenity",
                      "Pinnacle", "Avenue", "Heights", "Court", "Pavilion",
                      "Residences", "Terrace", "Vista", "Galleria", "Enclave"]
        types = ["residential", "commercial", "mixed"]
        spec_labels = [
            ("Address", "{loc}, Dhaka"),
            ("Land Area", "{area} katha"),
            ("Building Height", "{floors} storeys (G+{f})"),
            ("Unit Size", "{size} sq ft"),
            ("No. of Units", "{units}"),
            ("Design Consultant", "Rangs Design Studio"),
        ]
        count = 20
        for i in range(count):
            name = f"Rangs {adjectives[i % len(adjectives)]}"
            slug = slugify(f"{name}-{i}")
            cat = cats[i % len(cats)]
            loc = random.choice(locs)
            ptype = types[i % 3]
            p = Project.objects.create(
                title=name, slug=slug, category=cat, project_type=ptype,
                location=loc,
                short_tagline=random.choice([
                    "Luxury living redefined", "A landmark address",
                    "Designed for distinction", "Where comfort meets craft",
                ]),
                design_philosophy=(
                    "Conceived as a dialogue between light and structure, this "
                    "development brings together refined materials, generous "
                    "proportions and a deep respect for its surroundings."
                ),
                year=random.randint(2015, 2027),
                is_featured=(i < 6),
                sort_order=i,
                meta_description=f"{name} — {cat.name.lower()} project in {loc.name}.",
            )
            self.set_image(p, "cover_image", f"proj-cover-{i}", 1920, 1100)
            self.set_image(p, "card_image", f"proj-card-{i}", 1000, 1300)

            # specs
            for j, (label, tmpl) in enumerate(spec_labels):
                value = tmpl.format(
                    loc=loc.name, area=random.randint(8, 40),
                    floors=random.randint(8, 30), f=random.randint(7, 29),
                    size=f"{random.randint(1200, 3200):,}",
                    units=random.randint(20, 240),
                )
                Specification.objects.create(project=p, label=label, value=value, sort_order=j)

            # gallery
            for g in range(random.randint(6, 8)):
                gi = GalleryImage(project=p, caption=f"{name} — view {g + 1}", sort_order=g)
                self.set_image(gi, "image", f"proj-{i}-gal-{g}", 1400, 1000)
                if self.no_images:
                    gi.save()

            # amenities
            for k, a in enumerate(random.sample(ams, random.randint(3, 6))):
                ProjectAmenity.objects.create(project=p, amenity=a, sort_order=k)

        self.stdout.write(f"  · {count} projects (+specs, gallery, amenities)")

    def seed_about(self):
        # Timeline 1996 -> 2026
        events = [
            (1996, "Foundation", "Rangs Properties is founded with a vision for quality urban living."),
            (2001, "First landmark", "Delivery of our first flagship residential tower in Dhanmondi."),
            (2006, "Commercial debut", "Expansion into premium commercial developments."),
            (2011, "1,000 families", "Crossing the milestone of 1,000 delivered homes."),
            (2016, "Design studio", "Launch of the in-house Rangs Design Studio."),
            (2020, "Green building", "Adoption of sustainable, green-certified construction."),
            (2023, "Flagship era", "Unveiling of our signature flagship portfolio."),
            (2026, "Today", "Building the skyline of tomorrow across 20+ locations."),
        ]
        for i, (yr, title, body) in enumerate(events):
            ev = TimelineEvent.objects.create(year=yr, title=title, body=body, sort_order=i)
            self.set_image(ev, "image", f"timeline-{yr}", 1200, 900)

        beliefs = [
            ("Design", "Design is not decoration — it is how a space makes you feel, every single day."),
            ("Construction", "Uncompromising construction quality, verified at every stage of the build."),
            ("Safety", "Earthquake-resilient engineering and rigorous safety standards as standard."),
            ("Signature", "A signature of craftsmanship that turns buildings into landmarks."),
            ("Lifestyle", "Communities designed around wellbeing, connection and everyday convenience."),
        ]
        for i, (title, body) in enumerate(beliefs):
            cb = CoreBelief.objects.create(title=title, slug=slugify(title), body=body, sort_order=i)
            self.set_image(cb, "image", f"belief-{slugify(title)}", 1200, 900)

        for i, (label, value, suffix) in enumerate([
            ("Projects Delivered", 100, "+"),
            ("Years of Experience", 28, "+"),
            ("Locations", 20, "+"),
            ("Sq Ft Built", 10, "M+"),
        ]):
            CompanyStat.objects.create(label=label, value=value, suffix=suffix, sort_order=i)

        testi = [
            ("Ayesha Rahman", "Rangs Babylonia, Tejgaon", "Moving into our Rangs home was the best decision we made. The attention to detail is extraordinary."),
            ("Tanvir Hossain", "Rangs Aurora, Gulshan", "From the lobby to the rooftop, everything feels considered. Truly a landmark to live in."),
            ("Nusrat Jahan", "Rangs Skyline, Banani", "The community here is wonderful and the build quality is exactly as promised."),
            ("Imran Chowdhury", "Rangs Meridian, Uttara", "Professional from day one. Handover was smooth and the finish is impeccable."),
        ]
        for i, (name, line, quote) in enumerate(testi):
            t = Testimonial.objects.create(
                name=name, project_line=line, quote=quote,
                video_url="https://youtube.com", sort_order=i,
            )
            self.set_image(t, "photo", f"person-{i}", 400, 400)
        self.stdout.write("  · about (timeline, beliefs, stats, testimonials)")

    def seed_blog(self):
        cats = [Category.objects.get_or_create(slug=slugify(n), defaults={"name": n})[0]
                for n in ["Design", "Lifestyle", "Company News", "Architecture"]]
        posts = [
            "Designing for daylight: why orientation matters",
            "Inside the making of a flagship lobby",
            "Five principles of resilient construction",
            "How green spaces transform vertical living",
            "The craft behind a signature façade",
            "A neighbourhood guide to Gulshan living",
        ]
        for i, title in enumerate(posts):
            p = Post.objects.create(
                title=title, slug=slugify(title), category=random.choice(cats),
                excerpt="A closer look at the ideas and craftsmanship shaping our developments.",
                body=(
                    "Great buildings begin with great ideas. In this story we explore "
                    "the thinking, the materials and the people behind the work.\n\n"
                    "From the first sketch to the final handover, every decision is "
                    "made with intent — because the spaces we build become the "
                    "backdrop of people's lives."
                ),
                author=random.choice(["Editorial Team", "Rangs Design Studio"]),
                published_at=timezone.now() - timedelta(days=i * 9),
                is_published=True,
            )
            self.set_image(p, "cover_image", f"blog-{i}", 1400, 900)
        self.stdout.write("  · blog")

    def seed_press(self):
        items = [
            ("Rangs Properties wins national design award", "news"),
            ("Groundbreaking ceremony for new flagship tower", "news"),
            ("Watch: a walkthrough of Rangs Aurora", "video"),
            ("Annual report 2025", "download"),
            ("Rangs featured in Architecture Today", "news"),
            ("Brochure: flagship collection", "download"),
        ]
        for i, (title, typ) in enumerate(items):
            it = PressItem.objects.create(
                title=title, slug=slugify(title), type=typ,
                source=random.choice(["The Daily Star", "Architecture Today", "Press Release"]),
                external_url="https://example.com" if typ != "download" else "",
                published_at=timezone.now() - timedelta(days=i * 14),
                body="Full coverage and details about this announcement.",
            )
            self.set_image(it, "cover_image", f"press-{i}", 1400, 900)
        self.stdout.write("  · press")

    def seed_careers(self):
        jobs = [
            ("Senior Architect", "Design", "Dhaka", "full_time"),
            ("Civil Engineer", "Engineering", "Dhaka", "full_time"),
            ("Sales Executive", "Sales & Marketing", "Gulshan", "full_time"),
            ("Interior Design Intern", "Design", "Tejgaon", "internship"),
        ]
        for title, dept, loc, emp in jobs:
            JobOpening.objects.create(
                title=title, slug=slugify(title), department=dept, location=loc,
                employment_type=emp,
                description=(
                    "We are looking for a talented professional to join our team "
                    "and contribute to landmark developments across Bangladesh."
                ),
                requirements=(
                    "- Relevant degree and experience\n"
                    "- Strong portfolio / track record\n"
                    "- Excellent communication and teamwork"
                ),
                deadline=date.today() + timedelta(days=30),
                is_open=True,
            )
        self.stdout.write("  · careers")

    def seed_inbox(self):
        ContactMessage.objects.create(
            name="Sample Visitor", email="visitor@example.com", phone="017xxxxxxxx",
            subject="General enquiry", message="I'd like more information about your projects.",
        )
        Feedback.objects.create(
            name="Sample User", email="user@example.com",
            message="Beautiful website — love the projects!", page_url="/",
        )
        self.stdout.write("  · sample inbox")
