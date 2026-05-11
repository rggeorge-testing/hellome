from rest_framework import serializers
from .models import Vendor, Technology, Requirement


class TechnologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Technology
        fields = ["id", "name", "category"]


class VendorListSerializer(serializers.ModelSerializer):
    technologies = TechnologySerializer(many=True, read_only=True)

    class Meta:
        model = Vendor
        fields = [
            "id",
            "name",
            "description",
            "website",
            "unit_cost",
            "delivery_weeks",
            "form_factor",
            "range_km",
            "system_weight_kg",
            "technologies",
            "created_at",
        ]


class VendorDetailSerializer(serializers.ModelSerializer):
    technologies = TechnologySerializer(many=True, read_only=True)

    class Meta:
        model = Vendor
        fields = "__all__"


class RequirementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Requirement
        fields = ["id", "requirement_text", "category", "importance", "hard_requirement"]


class ScoredVendorSerializer(serializers.Serializer):
    vendor = VendorListSerializer()
    total_score = serializers.FloatField()
    score_breakdown = serializers.DictField()
