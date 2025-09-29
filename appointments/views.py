import stripe
from django.conf import settings
from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import AppointmentForm

def appointment_create(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appt = form.save()

            stripe.api_key = settings.STRIPE_SECRET_KEY
            session = stripe.checkout.Session.create(
                mode="payment",
                payment_method_types=["card"],
                line_items=[{
                    "price_data": {
                        "currency": "usd",
                        "product_data": {"name": f"Appointment with {appt.provider_name}"},
                        "unit_amount": 2000,
                    },
                    "quantity": 1,
                }],
                customer_email=appt.client_email,
                success_url=request.build_absolute_uri(reverse("appointments:success")),
                cancel_url=request.build_absolute_uri(reverse("appointments:cancel")),
            )
            return redirect(session.url, code=303)
    else:
        form = AppointmentForm()

    return render(request, "appointments/appointment_form.html", {"form": form})

def payment_success(request):
    return render(request, "appointments/success.html")

def payment_cancel(request):
    return render(request, "appointments/cancel.html")
