
from django import forms
from .models import Booking

class BookingRequestForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['service', 'user_name', 'user_email', 'user_phone', 'event_type', 'event_date', 'guests_count', 'event_duration_hours'] # service will be selected automatically from the view


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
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
        ]
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'location_address': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Full address or venue'}),
            'equipment_needs': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Sound system, stage, lighting, etc.'}),
            'menu_preferences': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Catering preferences'}),
            'special_requests': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Any other requests'}),
        }
