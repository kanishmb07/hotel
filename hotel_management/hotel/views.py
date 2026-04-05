from datetime import datetime
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import Feedback
from .models import Booking, Feedback
def hotel_feedback_view(request):
    feedback_list = Feedback.objects.all().order_by("-created_at")  # latest first
    return render(request, "hotel_feedback.html", {"feedbacks": feedback_list})
def feedback_login_view(request):
    if request.method == "POST":
        name = request.POST["customer_name"]
        room = request.POST["room_number"]
        phone = request.POST["phone"]

        booking = Booking.objects.filter(
            customer_name=name,
            room_number=room,
            phone=phone
        ).first()

        if booking:
            request.session["guest_name"] = name
            request.session["guest_room"] = room
            return redirect("/feedback-form/")

    return render(request, "feedback_login.html")


from django.contrib import messages

def feedback_form_view(request):
    if request.method == "POST":
        # get info from session or login form
        guest_name = request.session.get("guest_name", "Guest")
        guest_room = request.session.get("guest_room", "0")
        guest_phone = request.session.get("guest_phone", "0000000000")

        rating = request.POST.get("rating")
        message = request.POST.get("message")

        if not rating or not message:
            messages.error(request, "Please fill all fields!")
            return redirect("/feedback-form/")

        Feedback.objects.create(
            customer_name=guest_name,
            room_number=guest_room,
            phone=guest_phone,
            rating=int(rating),
            message=message
        )

        messages.success(request, "Feedback submitted successfully!")
        return redirect("/feedback-login/")  # back to customer login

    return render(request, "feedback_form.html")
def home_view(request):
    return render(request, 'home.html')

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('signup')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        return redirect('login')

    return render(request, 'signup.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('/home/')

        messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


@login_required
def booking_view(request):
    
    if request.method == 'POST':
        room_prices = {
            'Standard': 1000,
            'AC': 2000,
            'Deluxe': 3500
        }
        payment_status = request.POST['payment_status']
        payment_method = request.POST['payment_method']

        room_type = request.POST['room_type']
        check_in = datetime.now().date()
        check_out = datetime.strptime(request.POST['check_out'], '%Y-%m-%d').date()

        days = max((check_out - check_in).days, 1)
        room_total = days * room_prices.get(room_type, 1000)

        food_charge = float(request.POST.get('food_charge', 0) or 0)
        service_charge = float(request.POST.get('service_charge', 0) or 0)

        subtotal = room_total + food_charge + service_charge
        gst = subtotal * 0.18
        total = subtotal + gst

        Booking.objects.create(
            user=request.user,
            customer_name=request.POST['customer_name'],
            phone=request.POST['phone'],
            email=request.POST['email'],
            id_proof_number=request.POST['id_proof_number'],
            room_number=request.POST['room_number'],
            room_type=room_type,
            check_in=check_in,
            check_out=check_out,
            food_charge=food_charge,
            service_charge=service_charge,
            gst_amount=gst,
            total_amount=total,
            payment_paid='payment_paid' in request.POST
        )

        return redirect('booking_history')

    return render(request, 'booking.html')


@login_required
def booking_history(request):
    records = Booking.objects.filter(user=request.user).order_by('-booking_time')
    return render(request, 'booking_history.html', {'records': records})


@login_required
def download_bill(request, booking_id):
    booking = Booking.objects.get(id=booking_id, user=request.user)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="bill_{booking.id}.pdf"'

    pdf = canvas.Canvas(response)

    y = 800
    lines = [
        "HOTEL INVOICE",
        f"Customer: {booking.customer_name}",
        f"Room Number: {booking.room_number}",
        f"Room Type: {booking.room_type}",
        f"Check In: {booking.check_in}",
        f"Check Out: {booking.check_out}",
        f"Food Charge: ₹{booking.food_charge}",
        f"Service Charge: ₹{booking.service_charge}",
        f"GST: ₹{booking.gst_amount}",
        f"Total: ₹{booking.total_amount}",
    ]

    for line in lines:
        pdf.drawString(100, y, line)
        y -= 25

    pdf.save()
    return response


@login_required
def feedback_view(request):
    reviews = Feedback.objects.all().order_by('-created_at')
    return render(request, "feedback.html", {"reviews": reviews})