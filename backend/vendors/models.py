import uuid
from django.db import models


class Technology(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)  # "C-UAS", "EW", "Logistics", "Power", "AI/ML"

    class Meta:
        ordering = ["category", "name"]
        verbose_name_plural = "technologies"

    def __str__(self):
        return f"{self.name} ({self.category})"


# Ordered from least to most portable — useful for ordinal comparisons in scoring
FORM_FACTOR_CHOICES = [
    ("fixed", "Fixed Site"),
    ("vehicle_mounted", "Vehicle-Mounted"),
    ("semi_portable", "Semi-Portable"),
    ("man_portable", "Man-Portable"),
    ("sidearm", "Sidearm / Wearable"),
]


class Vendor(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    description = models.TextField()
    website = models.URLField(blank=True, null=True)

    # Real-world performance data. All fields are nullable — data isn't always available.
    unit_cost = models.IntegerField(null=True, blank=True)          # USD per unit
    delivery_weeks = models.IntegerField(null=True, blank=True)     # weeks to first delivery
    form_factor = models.CharField(
        max_length=20, choices=FORM_FACTOR_CHOICES, null=True, blank=True
    )
    range_km = models.FloatField(null=True, blank=True)             # detection/defeat range in km
    system_weight_kg = models.FloatField(null=True, blank=True)     # total system weight in kg

    technologies = models.ManyToManyField(Technology, blank=True, related_name="vendors")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Requirement(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    requirement_text = models.TextField()
    category = models.CharField(max_length=50)
    importance = models.IntegerField(default=3)  # 1-5, 5 = most important
    hard_requirement = models.BooleanField(default=False)  # hard stop if True

    class Meta:
        ordering = ["-hard_requirement", "-importance"]

    def __str__(self):
        prefix = "[REQUIRED] " if self.hard_requirement else ""
        return f"{prefix}{self.requirement_text[:60]}"
