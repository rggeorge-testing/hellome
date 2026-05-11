from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VendorViewSet, RequirementViewSet, score_vendors

router = DefaultRouter()
router.register("vendors", VendorViewSet, basename="vendor")
router.register("requirements", RequirementViewSet, basename="requirement")

urlpatterns = [
    path("", include(router.urls)),
    path("score/", score_vendors, name="score-vendors"),
]
