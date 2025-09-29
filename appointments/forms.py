from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["provider_name", "appointment_time", "client_email"]
        widgets = {"appointment_time": forms.DateTimeInput(attrs={"type": "datetime-local"})}
