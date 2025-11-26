from django.conf import settings
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    vendor = models.ForeignKey('Vendor', on_delete=models.CASCADE, null=True, blank=True)
    vendor_contact = models.CharField(max_length=100, blank=True, null=True)
    payment_method = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('product_detail', args=[self.slug])

    def __str__(self):
        return self.name


# VENDOR
class Vendor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    business_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    category = models.CharField(max_length=100)

    def __str__(self):
        return self.business_name

# CATEGORY
class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

# SERVICE
class Service(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.vendor.business_name}"
# BOOKING
class Booking(models.Model):
    EVENT_CHOICES = [
        ('wedding', 'Wedding'),
        ('birthday', 'Birthday'),
        ('corporate', 'Corporate Event'),
        ('party', 'Party'),
        ('conference', 'Conference'),
        ('other', 'Other'),
    ]

    VENDOR_CLASS_CHOICES = [
        ('premium', 'Premium'),
        ('standard', 'Standard'),
        ('economy', 'Economy'),
    ]

    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='bookings', null=True, blank=True)
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='bookings')
    
    user_name = models.CharField(max_length=100, default='Unknown User')
    user_email = models.EmailField(default='unknown@example.com')
    user_phone = models.CharField(max_length=20, default='0000000000')
    
    event_type = models.CharField(max_length=50, choices=EVENT_CHOICES, default='other')
    event_date = models.DateField(default='2025-11-19')  # or use timezone.now
    guests_count = models.PositiveIntegerField(default=0)
    event_duration_hours = models.PositiveIntegerField(default=0)
    vendor_class = models.CharField(max_length=50, choices=VENDOR_CLASS_CHOICES, default='standard')
    specific_vendor_request = models.CharField(max_length=100, blank=True, null=True)
    
    location_city = models.CharField(max_length=100, default='Unknown City')
    location_address = models.TextField(default='Unknown Address')
    
    equipment_needs = models.TextField(blank=True, null=True)
    menu_preferences = models.TextField(blank=True, null=True)
    theme_color = models.CharField(max_length=50, blank=True, null=True)
    special_requests = models.TextField(blank=True, null=True)
    
    # New fields for contact and payment (minimal disruption)
    vendor_contact = models.CharField(max_length=100, blank=True, null=True)
    payment_method = models.CharField(max_length=100, blank=True, null=True)
    
    booking_date = models.DateField(default='2025-11-19')
    budget = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        vendor_name = self.vendor.business_name if self.vendor else "Unassigned Vendor"
        return f"{self.user_name} booking {vendor_name} for {self.event_type}"


# PAYMENT
class Payment(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name="payment_record")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=50)
    status = models.CharField(max_length=30, default="PENDING")
    paid_at = models.DateTimeField(null=True, blank=True)

# REVIEW
class Review(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveIntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
