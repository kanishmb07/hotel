from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('booking/', views.booking_view, name='booking'),
    path('booking-history/', views.booking_history, name='booking_history'),
    path('download-bill/<int:booking_id>/', views.download_bill, name='download_bill'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('home/', views.home_view, name='home'),
    path('feedback-login/', views.feedback_login_view, name='feedback_login'),
    path('feedback-form/', views.feedback_form_view, name='feedback_form'),
    path("hotel-feedback/", views.hotel_feedback_view, name="hotel_feedback"),
]