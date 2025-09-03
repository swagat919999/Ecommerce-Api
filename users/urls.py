from django.urls import path, include
from rest_framework.routers import DefaultRouter
# Remove broken imports
# from .views import UserViewSet, ProfileViewSet

router = DefaultRouter()
# Comment out or remove these until the views exist
# router.register(r'users', UserViewSet)
# router.register(r'profiles', ProfileViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
