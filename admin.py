from django.contrib import admin
from .models import Vendor, Service, Booking, Payment, Review

admin.site.register(Vendor)
admin.site.register(Service)
admin.site.register(Booking)
admin.site.register(Payment)
admin.site.register(Review)
