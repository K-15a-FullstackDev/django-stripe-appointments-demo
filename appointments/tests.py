from django.test import TestCase
from django.utils import timezone
from .models import Appointment

class AppointmentModelTest(TestCase):
    def test_str_contains_provider(self):
        a = Appointment.objects.create(
            provider_name="Dr. Singh",
            appointment_time=timezone.now(),
            client_email="a@b.com",
        )
        self.assertIn("Dr. Singh", str(a))
