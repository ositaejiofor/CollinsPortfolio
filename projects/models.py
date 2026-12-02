from django.db import models
from django.utils.text import slugify


class Project(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"

    class VisualStyle(models.TextChoices):
        EAGLE = "eagle-visual", "Blue"
        WALLET = "wallet-visual", "Green"

    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    category = models.CharField(max_length=100)
    symbol = models.CharField(max_length=10, default="CE")
    summary = models.TextField()
    technologies = models.JSONField(default=list, blank=True)
    project_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    visual_style = models.CharField(
        max_length=30,
        choices=VisualStyle.choices,
        default=VisualStyle.EAGLE,
    )
    status = models.CharField(
        max_length=12,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    status_label = models.CharField(
        max_length=100,
        default="IN DEVELOPMENT",
    )
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "Portfolio project"
        verbose_name_plural = "Portfolio projects"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            candidate = base_slug
            counter = 2

            while Project.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{counter}"
                counter += 1

            self.slug = candidate

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
