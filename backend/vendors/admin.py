from django.contrib import admin
from .models import Vendor, Technology, Requirement


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ["name", "category"]
    list_filter = ["category"]


@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ["name", "unit_cost", "delivery_weeks", "form_factor", "range_km", "system_weight_kg"]
    list_filter = ["technologies"]
    filter_horizontal = ["technologies"]
    search_fields = ["name", "description"]


@admin.register(Requirement)
class RequirementAdmin(admin.ModelAdmin):
    list_display = ["requirement_text", "category", "importance", "hard_requirement"]
    list_filter = ["hard_requirement", "category"]
