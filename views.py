from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Vendor, Booking, Payment, Review
from .serializers import VendorSerializer, ServiceSerializer, BookingSerializer, PaymentSerializer, ReviewSerializer, UserSerializer
# Instead of importing Vendor, Booking, Service many times
from .models import Vendor, Service, Booking, Payment, Review

from django.shortcuts import render, get_object_or_404
from .models import Category, Vendor
from django.shortcuts import render, get_object_or_404
from .models import Vendor, Booking
from .forms import BookingForm

from .serializers import BookingSerializer
from django.shortcuts import render, redirect
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate
from .models import Vendor
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Vendor
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Vendor
from django.contrib.auth import logout
from .models import Vendor, Service, Booking
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Vendor, Service

from django.shortcuts import render, get_object_or_404, redirect
from .models import Service, Booking, Vendor
from .forms import BookingRequestForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Booking
from .models import Service, Booking
from .forms import BookingRequestForm

def services_ui(request):
    services = Service.objects.filter(available=True)
    return render(request, 'services_ui.html', {'services': services})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == "POST":
        customer_name = request.POST.get('name')
        customer_email = request.POST.get('email')
        customer_phone = request.POST.get('phone')
        Booking.objects.create(
            user_name=customer_name,
            user_email=customer_email,
            user_phone=customer_phone,
            product=product
        )
        return redirect('booking_success')

    return render(request, 'product_detail.html', {'product': product})

def booking_success(request):
    return render(request, 'booking_success.html')
    return render(request, 'booking_success.html')
def request_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)

    if request.method == 'POST':
        form = BookingRequestForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.service = service
            booking.vendor = service.vendor
            booking.save()
            return redirect('thank_you')
    else:
        form = BookingRequestForm()

    return render(request, 'request_service.html', {'form': form, 'service': service})
def service_list(request):
    services = Service.objects.filter(available=True)
    return render(request, 'services_list.html', {'services': services})


@login_required(login_url='login')
def request_service(request, service_id):
    """Allow user to request/book a service"""
    service = get_object_or_404(Service, id=service_id)
    if request.method == 'POST':
        booking = Booking.objects.create(
            client=request.user,
            vendor=service.vendor,
            service=service,
            status='PENDING'
        )
        messages.success(request, f"Service '{service.name}' requested successfully!")
        return redirect('service_list')

    return render(request, 'request_service.html', {'service': service})


def vendor_auth(request):
    return render(request, 'combined.html')

@login_required(login_url='vendor_login')
def vendor_profile(request):
    vendor = get_object_or_404(Vendor, user=request.user)

    if request.method == 'POST':
        # Update profile
        vendor.user.first_name = request.POST.get('full_name')
        vendor.phone = request.POST.get('phone')
        vendor.category = request.POST.get('category')
        vendor.business_name = request.POST.get('business_name')
        vendor.user.save()
        vendor.save()
        return redirect('vendor_profile')

    context = {
        "vendor": vendor
    }
    return render(request, 'vendor_profile.html', context)


@login_required(login_url='vendor_login')
def vendor_services(request):
    vendor = get_object_or_404(Vendor, user=request.user)
    services = Service.objects.filter(vendor=vendor)

    if request.method == 'POST':
        # Handle Add Service
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')

        Service.objects.create(
            vendor=vendor,
            name=name,
            description=description,
            price=price
        )
        return redirect('vendor_services')

    context = {
        "vendor": vendor,
        "services": services
    }
    return render(request, 'vendor_services.html', context)


@login_required(login_url='vendor_login')
def edit_service(request, service_id):
    vendor = get_object_or_404(Vendor, user=request.user)
    service = get_object_or_404(Service, id=service_id, vendor=vendor)

    if request.method == 'POST':
        service.name = request.POST.get('name')
        service.description = request.POST.get('description')
        service.price = request.POST.get('price')
        service.save()
        return redirect('vendor_services')

    context = {
        "service": service
    }
    return render(request, 'edit_service.html', context)


@login_required(login_url='vendor_login')
def delete_service(request, service_id):
    vendor = get_object_or_404(Vendor, user=request.user)
    service = get_object_or_404(Service, id=service_id, vendor=vendor)
    service.delete()
    return redirect('vendor_services')

@login_required(login_url='vendor_login')
def vendor_bookings(request):
    try:
        vendor = Vendor.objects.get(user=request.user)
    except Vendor.DoesNotExist:
        return redirect('vendor_register')

    # Get all bookings for services owned by this vendor
    bookings = Booking.objects.filter(service__vendor=vendor).order_by('-booking_date')

    context = {
        "vendor": vendor,
        "bookings": bookings
    }
    return render(request, 'vendor_bookings.html', context)

def vendor_logout(request):
    logout(request)
    return redirect('vendor_auth')


@login_required(login_url='vendor_login')
def vendor_dashboard(request):
    try:
        vendor = Vendor.objects.get(user=request.user)
    except Vendor.DoesNotExist:
        return redirect('vendor_register')  # redirect if no vendor profile

    context = {
        "vendor": vendor
    }
    return render(request, 'vendor_dashboard.html', context)

def vendor_register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        category = request.POST.get('category', '').strip()
        business_name = request.POST.get('business_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()

        if password != confirm_password:
            return render(request, 'vendor_auth.html', {"error": "Passwords do not match!"})

        user = User.objects.create_user(
            username=email,
            email=email,
            first_name=full_name,
            password=password
        )

        Vendor.objects.create(
            user=user,
            business_name=business_name,
            category=category,
            phone=phone
        )

        return redirect('vendor_login')

    return render(request, 'vendor_auth.html')

def vendor_login(request):
    if request.user.is_authenticated:
        return redirect('vendor_dashboard')

    if request.method == 'POST':
        category_name = request.POST.get('category', '').strip()
        business_name = request.POST.get('business_name', '').strip()
        password = request.POST.get('password', '').strip()

        # Check if vendor exists with this business name and category
        try:
            vendor = Vendor.objects.get(name=business_name, category__name=category_name)
        except Vendor.DoesNotExist:
            messages.error(request, "Vendor not found for this business name and category!")
            return render(request, 'vendor_auth.html')

        # Get the associated user
        user = vendor.user

        # Authenticate user
        user = authenticate(username=user.username, password=password)
        if user is None:
            messages.error(request, "Invalid password!")
            return render(request, 'vendor_auth.html')

        # Login the user
        login(request, user)
        return redirect('vendor_dashboard')

    # GET request
    return render(request, 'vendor_auth.html')


def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # You can save to DB, send email, or log it
        print("---- CONTACT FORM ----")
        print("Name:", name)
        print("Email:", email)
        print("Subject:", subject)
        print("Message:", message)

        messages.success(request, "Your message has been sent successfully!")

        return redirect("contact")

    return render(request, "contact.html")


def bookings_page(request):
    vendors = Vendor.objects.all()  # show all vendors
    form = BookingForm()  # empty form
    return render(request, 'bookings_page.html', {'vendors': vendors, 'form': form})


def all_bookings(request):
    bookings = Booking.objects.all().order_by('-created_at')  # latest first
    return render(request, 'all_bookings.html', {'bookings': bookings})

def book_vendor(request, id):
    vendor = get_object_or_404(Vendor, id=id)

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.vendor = vendor
            booking.save()
            return render(request, 'booking_success.html', {'vendor': vendor, 'booking': booking})
    else:
        form = BookingForm()

    return render(request, 'book_vendor.html', {'vendor': vendor, 'form': form})

def book_vendor(request, id):
    vendor = get_object_or_404(Vendor, id=id)
    # You can add booking logic here
    return render(request, 'book_vendor.html', {'vendor': vendor})

def category_vendors(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    vendors = Vendor.objects.filter(category=category)
    return render(request, 'service_detail.html', {'vendors': vendors, 'category': category})



def home(request):
    return render(request, 'index.html')

def service_detail(request, service_name):
    # Filter vendors by the correct field
    vendors = Vendor.objects.filter(category=service_name)
    return render(request, 'service_detail.html', {'vendors': vendors, 'service': service_name})


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]

class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # create vendor linked to current user
        serializer.save(user=self.request.user, verified=False)

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.select_related('vendor').all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # vendor_id is provided in payload
        serializer.save()

class BookingViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Booking.
    - Authenticated users can create, view, and pay for bookings.
    """
    queryset = Booking.objects.select_related('vendor').all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        """
        Link the booking to the requesting user and set default status.
        """
        serializer.save(client=self.request.user, status="PENDING")

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def pay(self, request, pk=None):
        """
        Simple payment action:
        - Uses Booking.budget as the amount
        - Creates a Payment object and marks it as paid
        - Updates booking status to CONFIRMED
        """
        booking = self.get_object()

        if booking.status == "CONFIRMED":
            return Response(
                {"detail": "Booking is already confirmed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Use budget as payment amount
        amount = booking.budget

        # Create Payment object
        payment = Payment.objects.create(
            booking=booking,
            amount=amount,
            method=request.data.get('method', 'MPESA'),  # default to MPESA
            status="PENDING"
        )

        # Simulate payment success
        payment.mark_paid()  # assuming mark_paid() updates payment.status
        booking.status = "CONFIRMED"
        booking.save()

        return Response(
            {"payment_id": payment.id, "status": payment.status, "booking_status": booking.status},
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_bookings(self, request):
        """
        Returns only bookings of the currently logged-in user.
        """
        user_bookings = Booking.objects.filter(client=request.user)
        serializer = self.get_serializer(user_bookings, many=True)
        return Response(serializer.data)


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related('booking').all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
