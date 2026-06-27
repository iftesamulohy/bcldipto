from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    priority = 0.6
    changefreq = "monthly"

    def items(self):
        return [
            "pages:home",
            "about:about",
            "projects:list",
            "blog:list",
            "press:list",
            "careers:list",
            "contact:contact",
        ]

    def location(self, item):
        return reverse(item)


class ProjectSitemap(Sitemap):
    priority = 0.8
    changefreq = "weekly"

    def items(self):
        from apps.projects.models import Project

        return Project.objects.filter(is_active=True)

    def location(self, obj):
        return obj.get_absolute_url()


class PostSitemap(Sitemap):
    priority = 0.6
    changefreq = "weekly"

    def items(self):
        from apps.blog.models import Post

        return Post.objects.filter(is_published=True)

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return obj.get_absolute_url()


SITEMAPS = {
    "static": StaticViewSitemap,
    "projects": ProjectSitemap,
    "posts": PostSitemap,
}
