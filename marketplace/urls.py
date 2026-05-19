from django.urls import path
from .views import apply_job
from django.urls import path
from . import views

urlpatterns = [
    path("", views.marketplace_home, name="marketplace_home"),  # 👈 ADD THIS
    path("apply/<int:job_id>/", views.apply_job, name="apply_job"),
]

