from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import PharmaceuticalAgency, MedicalRepresentative, HospitalVisitQueue, VisitLog
from hospitals.models import Doctor, Hospital

@login_required
def agency_dashboard_view(request):
    try:
        agency = request.user.agency_profile
    except Exception:
        # Create a representative profile if user is rep
        rep = MedicalRepresentative.objects.filter(user=request.user).first()
        if not rep:
            agency = PharmaceuticalAgency.objects.first()
            if agency:
                rep = MedicalRepresentative.objects.create(agency=agency, user=request.user, name=request.user.username, phone_number=request.user.phone_number or '1234567890')
        
    doctors = Doctor.objects.select_related('department', 'department__hospital').filter(is_available=True)
    my_queues = HospitalVisitQueue.objects.filter(representative__user=request.user).select_related('doctor', 'hospital').order_by('-joined_at')
    
    return render(request, 'agencies/agency_queue.html', {
        'doctors': doctors,
        'my_queues': my_queues
    })

@login_required
def join_doctor_queue(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    rep = MedicalRepresentative.objects.filter(user=request.user).first()
    
    if not rep:
        agency = PharmaceuticalAgency.objects.first()
        if not agency:
            agency = PharmaceuticalAgency.objects.create(user=request.user, name=f"{request.user.username}'s Agency", registration_number=f"REG-{request.user.id}", contact_email=request.user.email or "rep@agency.com")
        rep = MedicalRepresentative.objects.create(agency=agency, user=request.user, name=request.user.username, phone_number=request.user.phone_number or '1234567890')
        
    # Check current queue length
    current_count = HospitalVisitQueue.objects.filter(doctor=doctor, status='WAITING').count()
    
    queue = HospitalVisitQueue.objects.create(
        representative=rep,
        hospital=doctor.department.hospital,
        doctor=doctor,
        queue_number=current_count + 1,
        status='WAITING'
    )
    
    messages.success(request, f"Joined queue for Dr. {doctor.name} at {doctor.department.hospital.name}. Your queue number is #{queue.queue_number}.")
    return redirect('agency_queue')
