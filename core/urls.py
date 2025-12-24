from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventCreateView, AlertViewSet
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# Router for ViewSets (Alerts)
router = DefaultRouter()
router.register(r'alerts', AlertViewSet, basename='alert')

urlpatterns = [
    # JWT Authentication Endpoints
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Event Ingestion (POST)
    path('events/', EventCreateView.as_view(), name='event-create'),

    # Alert APIs (GET, PATCH) - Router handles /alerts/ and /alerts/<id>/
    path('', include(router.urls)),
]