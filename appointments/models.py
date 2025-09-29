from django.db import models

class Appointment(models.Model):
    provider_name = models.CharField(max_length=120)
    appointment_time = models.DateTimeField()
    client_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-appointment_time"]

    def __str__(self):
        return f"{self.provider_name} @ {self.appointment_time} ({self.client_email})"
