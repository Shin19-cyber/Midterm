from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, EventViewSet, LoginView

router = DefaultRouter()
router.register("events", EventViewSet, basename="event")
router.register("categories", CategoryViewSet, basename="category")

urlpatterns = [
    path("auth/login/", LoginView.as_view(), name="login"),
] + router.urls