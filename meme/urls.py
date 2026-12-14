from django.urls import path
from . import views

urlpatterns = [
    path("", views.APIRootView.as_view(), name = "api-root"),
    path('generate/', views.MemeGeneratorView.as_view(), name="meme-generator"),
    path("health/", views.HealthCheckAPIView.as_view(), name="health-check"),
]