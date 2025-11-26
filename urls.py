from django.urls import path, include
from rest_framework import routers
from . import views  # import your viewsets from views.py
from .views import service_list, request_service

# Create DRF router and register your viewsets
router = routers.DefaultRouter()
router.register(r'vendors', views.VendorViewSet)
router.register(r'services', views.ServiceViewSet)
router.register(r'reviews', views.ReviewViewSet)
from django.urls import path, include
from rest_framework.routers import DefaultRouter


router = DefaultRouter()



# URL patterns
urlpatterns = [
    path('api/', include(router.urls)),
    # All API routes
    path('services/', service_list, name='service_list'),
    path('service/request/<int:service_id>/', request_service, name='request_service'),
    path('service/<str:service_name>/', views.service_detail, name='service_detail'),
    path('category/<int:category_id>/', views.category_vendors, name='category_vendors'),
    path('book/vendor/<int:id>/', views.book_vendor, name='book_vendor'),
    path('book/vendor/<int:id>/', views.book_vendor, name='book_vendor'),
    path('bookings/', views.all_bookings, name='all_bookings'),  # new
    path('bookings/', views.bookings_page, name='bookings_page'),
    path('book/vendor/<int:vendor_id>/', views.book_vendor, name='book_vendor'),
    path('vendor/login/', views.vendor_login, name='vendor_login'),
    path('vendor/register/', views.vendor_register, name='vendor_register'),
    path('vendor/dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
   path('vendor/bookings/', views.vendor_bookings, name='vendor_bookings'),
   path('vendor/services/', views.vendor_services, name='vendor_services'),
   path('vendor/service/edit/<int:service_id>/', views.edit_service, name='edit_service'),
   path('vendor/service/delete/<int:service_id>/', views.delete_service, name='delete_service'),
   path('vendor/profile/', views.vendor_profile, name='vendor_profile'),
   path('vendor/logout/', views.vendor_logout, name='vendor_logout'),
   path('vendor/auth/', views.vendor_auth, name='vendor_auth'),
   path('vendor/login/', views.vendor_login, name='vendor_login'),
   path('vendor/register/', views.vendor_register, name='vendor_register'),
   path('vendor/bookings/', views.vendor_bookings, name='vendor_bookings'),
   path("contact/", views.contact_view, name="contact"),
   path('products/', views.product_list, name='product_list'),
   path('products/<int:pk>/', views.product_detail, name='product_detail'),
   path('booking/success/', views.booking_success, name='booking_success'),
   path('services-ui/', views.services_ui, name='services_ui'),

]

