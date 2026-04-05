from django.db import models
from django.contrib.auth.models import User


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    id_proof_number = models.CharField(max_length=50)
    room_number = models.CharField(max_length=10)
    room_type = models.CharField(max_length=50)
    check_in = models.DateField()
    check_out = models.DateField()
    booking_time = models.DateTimeField(auto_now_add=True)

    food_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    service_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    gst_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    payment_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.customer_name} - Room {self.room_number}"


from django.db import models

class Feedback(models.Model):
    customer_name = models.CharField(max_length=100)
    room_number = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    rating = models.IntegerField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # auto timestamp

    def __str__(self):
        return f"{self.customer_name} - Room {self.room_number}"

    def __str__(self):
        return f"{self.customer_name} - {self.rating}★"