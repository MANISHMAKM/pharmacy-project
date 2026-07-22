from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter

# Import API ViewSets from apps
from accounts.api import UserViewSet
from accounts.views import register, dashboard, home
from pharmacies.views import medicine_search, add_medicine, edit_medicine, delete_medicine, drug_interaction_checker, pharmacy_analytics
from orders.views import add_to_cart, view_cart, remove_cart_item, checkout, customer_orders, pharmacy_orders, update_order_status
from hospitals.views import hospital_queue_manage, update_queue_status, update_doctor_status, doctor_appointments_view, book_appointment, create_eprescription
from agencies.views import agency_dashboard_view, join_doctor_queue
from customers.views import prescription_ocr_scan, medicine_reminders, delete_reminder
from customers.api import CustomerProfileViewSet, PrescriptionViewSet, FavouriteMedicineViewSet
from pharmacies.api import PharmacyViewSet, MedicineCategoryViewSet, MedicineViewSet, StockAlertViewSet
from hospitals.api import HospitalViewSet, DepartmentViewSet, DoctorViewSet, DoctorScheduleViewSet, MeetingSlotViewSet
from agencies.api import PharmaceuticalAgencyViewSet, MedicalRepresentativeViewSet, HospitalVisitQueueViewSet, VisitLogViewSet
from orders.api import CartViewSet, CartItemViewSet, OrderViewSet, OrderItemViewSet, InvoiceViewSet

router = DefaultRouter()

# Accounts
router.register(r'users', UserViewSet, basename='user')

# Customers
router.register(r'customer-profiles', CustomerProfileViewSet, basename='customerprofile')
router.register(r'prescriptions', PrescriptionViewSet, basename='prescription')
router.register(r'favourite-medicines', FavouriteMedicineViewSet, basename='favouritemedicine')

# Pharmacies
router.register(r'pharmacies', PharmacyViewSet, basename='pharmacy')
router.register(r'medicine-categories', MedicineCategoryViewSet, basename='medicinecategory')
router.register(r'medicines', MedicineViewSet, basename='medicine')
router.register(r'stock-alerts', StockAlertViewSet, basename='stockalert')

# Hospitals
router.register(r'hospitals', HospitalViewSet, basename='hospital')
router.register(r'departments', DepartmentViewSet, basename='department')
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'doctor-schedules', DoctorScheduleViewSet, basename='doctorschedule')
router.register(r'meeting-slots', MeetingSlotViewSet, basename='meetingslot')

# Agencies
router.register(r'agencies', PharmaceuticalAgencyViewSet, basename='agency')
router.register(r'medical-reps', MedicalRepresentativeViewSet, basename='medicalrep')
router.register(r'visit-queues', HospitalVisitQueueViewSet, basename='visitqueue')
router.register(r'visit-logs', VisitLogViewSet, basename='visitlog')

# Orders
router.register(r'carts', CartViewSet, basename='cart')
router.register(r'cart-items', CartItemViewSet, basename='cartitem')
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'order-items', OrderItemViewSet, basename='orderitem')
router.register(r'invoices', InvoiceViewSet, basename='invoice')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('register/', register, name='register'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/login/', auth_views.LoginView.as_view()),
    path('accounts/logout/', auth_views.LogoutView.as_view()),
    path('accounts/register/', register),
    path('dashboard/', dashboard, name='dashboard'),
    path('medicines/search/', medicine_search, name='medicine_search'),
    path('medicines/add/', add_medicine, name='add_medicine'),
    path('medicines/<int:pk>/edit/', edit_medicine, name='edit_medicine'),
    path('medicines/<int:pk>/delete/', delete_medicine, name='delete_medicine'),
    
    # Orders & Cart
    path('cart/add/<int:medicine_id>/', add_to_cart, name='add_to_cart'),
    path('cart/', view_cart, name='view_cart'),
    path('cart/remove/<int:item_id>/', remove_cart_item, name='remove_cart_item'),
    path('checkout/', checkout, name='checkout'),
    path('customer/orders/', customer_orders, name='customer_orders'),
    path('pharmacy/orders/', pharmacy_orders, name='pharmacy_orders'),
    path('pharmacy/orders/<int:order_id>/update/', update_order_status, name='update_order_status'),
    
    # Hospital & Agency Queues
    path('hospital/queues/', hospital_queue_manage, name='hospital_queue_manage'),
    path('hospital/queues/<int:queue_id>/update/', update_queue_status, name='update_queue_status'),
    path('hospital/doctors/<int:doctor_id>/status/', update_doctor_status, name='update_doctor_status'),
    path('agency/queue/', agency_dashboard_view, name='agency_queue'),
    path('agency/queue/join/<int:doctor_id>/', join_doctor_queue, name='join_doctor_queue'),

    # Clinical & Patient Care Tools
    path('clinical/drug-checker/', drug_interaction_checker, name='drug_checker'),
    path('clinical/prescription-ocr/', prescription_ocr_scan, name='prescription_ocr'),
    path('clinical/reminders/', medicine_reminders, name='medicine_reminders'),
    path('clinical/reminders/<int:pk>/delete/', delete_reminder, name='delete_reminder'),
    
    # Appointments
    path('hospitals/appointments/', doctor_appointments_view, name='doctor_appointments'),
    path('hospitals/appointments/book/<int:doctor_id>/', book_appointment, name='book_appointment'),
    path('hospitals/appointments/<int:appointment_id>/eprescription/', create_eprescription, name='create_eprescription'),
    
    # Analytics
    path('pharmacy/analytics/', pharmacy_analytics, name='pharmacy_analytics'),
    
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
