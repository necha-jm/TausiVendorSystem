from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Vendor, Service, Booking, Payment, Review

from rest_framework import serializers
from .models import Booking, Vendor

class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        fields = ['id', 'name', 'description', 'image']

class BookingSummarySerializer(serializers.ModelSerializer):
    vendor = VendorSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'vendor', 'event_type', 'event_date', 'budget']


class BookingSerializer(serializers.ModelSerializer):
    vendor = VendorSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = [
            'id',
            'vendor',
            'user_name',
            'user_email',
            'user_phone',
            'event_type',
            'event_date',
            'guests_count',
            'event_duration_hours',
            'vendor_class',
            'specific_vendor_request',
            'location_city',
            'location_address',
            'equipment_needs',
            'menu_preferences',
            'theme_color',
            'special_requests',
            'budget',
            'created_at',
        ]

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','username','first_name','last_name','email']

class VendorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Vendor
        fields = '__all__'

class ServiceSerializer(serializers.ModelSerializer):
    vendor = VendorSerializer(read_only=True)
    vendor_id = serializers.PrimaryKeyRelatedField(write_only=True, queryset=Vendor.objects.all(), source='vendor')
    class Meta:
        model = Service
        fields = ['id','vendor','vendor_id','name','description','price','available','created_at']

class BookingSerializer(serializers.ModelSerializer):
    client = UserSerializer(read_only=True)
    client_id = serializers.PrimaryKeyRelatedField(write_only=True, queryset=User.objects.all(), source='client', required=False)
    class Meta:
        model = Booking
        fields = ['id','client','client_id','service','event_date','details','status','created_at']

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ['status','paid_at']

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

        from rest_framework import serializers
from .models import Service, Vendor

class ServiceSerializer(serializers.ModelSerializer):
    vendor_id = serializers.PrimaryKeyRelatedField(
        queryset=Vendor.objects.all(),
        source='vendor'  # maps vendor_id to vendor FK
    )

    class Meta:
        model = Service
        fields = ['id', 'vendor_id', 'name', 'description', 'price', 'available', 'created_at']

