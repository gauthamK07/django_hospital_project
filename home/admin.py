from django.contrib import admin

# Register your models here.

from .models import Departments, Doctors, bookings
admin.site.register(Departments)
admin.site.register(Doctors)

class BookingAdmin(admin.ModelAdmin):
    list_display = ('p_name', 'p_email', 'p_phone', 'doc_name', 'booking_date', 'booking_time', 'booked_on')

admin.site.register(bookings, BookingAdmin)