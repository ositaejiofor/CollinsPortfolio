from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("offline/", views.offline, name="offline"),
    path("service-worker.js", views.service_worker, name="service_worker"),
    path("manifest.webmanifest", views.pwa_manifest, name="pwa_manifest"),
    path("", views.home, name="home"),
]
