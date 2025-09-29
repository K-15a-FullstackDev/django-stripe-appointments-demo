from django.urls import path
from . import views

app_name = "appointments"
urlpatterns = [
    path("new/", views.appointment_create, name="new"),
    path("success/", views.payment_success, name="success"),
    path("cancel/", views.payment_cancel, name="cancel"),
]
