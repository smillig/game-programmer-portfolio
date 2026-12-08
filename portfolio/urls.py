from django.urls import path
from .views import home, contact, projects, resume, rayjolt, tcmg, driving_to_grandmas

urlpatterns = [
    path("", home, name="home"),
    path("contact/", contact, name="contact"),
    path("projects/", projects, name="projects"),
    path("resume/", resume, name="resume"),
    path("projects/rayjolt-pool/", rayjolt, name="rayjolt"),
    path("projects/tcmg/", tcmg, name="tcmg"),
    path("projects/driving-to-grandmas/", driving_to_grandmas, name="driving_to_grandmas"),
]
