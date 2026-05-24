from django import forms
from .models import bookings

class BookingForm(forms.ModelForm):
    class Meta:
        model = bookings
        fields = ['p_name', 'p_email', 'p_phone', 'doc_name', 'booking_date', 'booking_time']
        widgets = {
            'booking_date': forms.DateInput(attrs={'type': 'date'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time'}),
        }
        labels = {
            'p_name': 'Patient Name',
            'p_email': 'Patient Email',
            'p_phone': 'Patient Phone',
            'doc_name': 'Doctor Name',
            'booking_date': 'Booking Date',
            'booking_time': 'Booking Time',
        }