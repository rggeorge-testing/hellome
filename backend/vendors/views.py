from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Vendor, Requirement
from .serializers import (
    VendorListSerializer,
    VendorDetailSerializer,
    RequirementSerializer,
    ScoredVendorSerializer,
)
from .scoring import rank_vendors


class VendorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Vendor.objects.prefetch_related("technologies").all()

    def get_serializer_class(self):
        if self.action == "retrieve":
            return VendorDetailSerializer
        return VendorListSerializer


class RequirementViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Requirement.objects.all()
    serializer_class = RequirementSerializer


@api_view(["POST"])
def score_vendors(request):
    weights = request.data.get("weights", {})

    if not isinstance(weights, dict):
        return Response(
            {"error": "weights must be an object"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    # Note: no prefetch_related here — technologies are fetched lazily per vendor
    vendors = Vendor.objects.all()
    ranked = rank_vendors(vendors, weights)

    serializer = ScoredVendorSerializer(ranked, many=True)
    return Response(serializer.data)
