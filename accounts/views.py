from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from customers.models import CustomerProfile
from pharmacies.models import Pharmacy
from hospitals.models import Hospital
from agencies.models import PharmaceuticalAgency

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create corresponding profile based on role
            if user.role == 'CUSTOMER':
                CustomerProfile.objects.create(user=user)
            elif user.role == 'PHARMACY':
                Pharmacy.objects.create(user=user, name=f"{user.username}'s Pharmacy", address=user.address or '')
            elif user.role == 'HOSPITAL':
                Hospital.objects.create(user=user, name=f"{user.username}'s Hospital", address=user.address or '')
            elif user.role == 'AGENCY':
                PharmaceuticalAgency.objects.create(user=user, name=f"{user.username}'s Agency", contact_email=user.email)
            
            login(request, user)
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def dashboard(request):
    role = request.user.role
    if role == 'CUSTOMER':
        from orders.models import Order
        from customers.models import Prescription, FavouriteMedicine
        orders = Order.objects.filter(customer=request.user).prefetch_related('items__medicine', 'pharmacy').order_by('-created_at')
        prescriptions = Prescription.objects.filter(customer=request.user).order_by('-uploaded_at')
        favourites = FavouriteMedicine.objects.filter(customer=request.user).select_related('medicine')
        return render(request, 'dashboards/customer.html', {
            'orders': orders,
            'prescriptions': prescriptions,
            'favourites': favourites
        })
    elif role == 'PHARMACY':
        from orders.models import Order
        from pharmacies.models import Medicine
        pharmacy = getattr(request.user, 'pharmacy_profile', None)
        orders = Order.objects.filter(pharmacy=pharmacy).order_by('-created_at') if pharmacy else []
        medicines = Medicine.objects.filter(pharmacy=pharmacy) if pharmacy else []
        return render(request, 'dashboards/pharmacy.html', {
            'orders': orders,
            'medicines': medicines
        })
    elif role == 'HOSPITAL':
        return render(request, 'dashboards/hospital.html')
    elif role == 'AGENCY':
        from agencies.models import MedicalRepresentative, HospitalVisitQueue, PharmaceuticalAgency
        from hospitals.models import Doctor
        agency = getattr(request.user, 'agency_profile', None)
        reps = MedicalRepresentative.objects.filter(agency=agency) if agency else MedicalRepresentative.objects.filter(user=request.user)
        my_queues = HospitalVisitQueue.objects.filter(representative__in=reps).select_related('doctor', 'hospital', 'representative').order_by('-joined_at')
        available_doctors = Doctor.objects.select_related('department', 'department__hospital').filter(is_available=True)
        return render(request, 'dashboards/agency.html', {
            'agency': agency,
            'reps': reps,
            'my_queues': my_queues,
            'available_doctors': available_doctors
        })
    else:
        return render(request, 'dashboards/admin.html')

def home(request):
    return render(request, 'home.html')
