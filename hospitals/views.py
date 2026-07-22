from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import (Hospital, Doctor, Department, Appointment, Consultation, 
                    EPrescription, EPrescriptionItem, DoctorReview)
from agencies.models import HospitalVisitQueue, VisitLog
from notifications.models import Notification

@login_required
def hospital_queue_manage(request):
    try:
        hospital = request.user.hospital_profile
    except Exception:
        return redirect('agency_queue')
        
    queues = HospitalVisitQueue.objects.filter(hospital=hospital).select_related('representative', 'doctor', 'doctor__department').order_by('joined_at')
    doctors = Doctor.objects.filter(department__hospital=hospital)
    
    return render(request, 'hospitals/hospital_dashboard_queue.html', {
        'hospital': hospital,
        'queues': queues,
        'doctors': doctors
    })

@login_required
def update_queue_status(request, queue_id):
    queue = get_object_or_404(HospitalVisitQueue, id=queue_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(HospitalVisitQueue.STATUS_CHOICES):
            queue.status = new_status
            queue.save()
            
            if new_status == 'COMPLETED':
                VisitLog.objects.get_or_create(queue=queue, defaults={'notes': 'Meeting completed successfully.'})
                
            messages.success(request, f"Queue status updated to {queue.get_status_display()}.")
            
    return redirect('hospital_queue_manage')

@login_required
def update_doctor_status(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Doctor.STATUS_CHOICES):
            doctor.status = new_status
            doctor.save()
            
            # Notify agencies/reps in queue if doctor becomes AVAILABLE
            if new_status == 'AVAILABLE':
                waiting_queues = HospitalVisitQueue.objects.filter(doctor=doctor, status='WAITING')
                for q in waiting_queues:
                    if q.representative.user:
                        Notification.objects.create(
                            user=q.representative.user,
                            title=f"Doctor Available: Dr. {doctor.name}",
                            message=f"Dr. {doctor.name} at {doctor.department.hospital.name} is now Available for meetings."
                        )
                        
            messages.success(request, f"Dr. {doctor.name} status updated to {doctor.get_status_display()}.")
            
    return redirect('hospital_queue_manage')

@login_required
def doctor_appointments_view(request):
    doctors = Doctor.objects.select_related('department', 'department__hospital').filter(is_available=True)
    my_appointments = Appointment.objects.filter(patient=request.user).select_related('doctor', 'doctor__department__hospital').order_by('-appointment_date')
    
    return render(request, 'hospitals/appointments.html', {
        'doctors': doctors,
        'appointments': my_appointments
    })

@login_required
def book_appointment(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    if request.method == 'POST':
        date = request.POST.get('appointment_date')
        time = request.POST.get('appointment_time')
        symptoms = request.POST.get('symptoms', '')
        
        if date and time:
            app = Appointment.objects.create(
                patient=request.user,
                doctor=doctor,
                appointment_date=date,
                appointment_time=time,
                symptoms=symptoms
            )
            messages.success(request, f"Appointment booked with Dr. {doctor.name} on {date} at {time}!")
            return redirect('doctor_appointments')
            
    return render(request, 'hospitals/book_appointment.html', {'doctor': doctor})

@login_required
def create_eprescription(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    
    if request.method == 'POST':
        instructions = request.POST.get('instructions', '')
        med_names = request.POST.getlist('med_name')
        dosages = request.POST.getlist('dosage')
        durations = request.POST.getlist('duration')
        
        consultation, _ = Consultation.objects.get_or_create(
            appointment=appointment,
            defaults={'diagnosis': 'General Medical Checkup', 'doctor_notes': instructions}
        )
        
        epres = EPrescription.objects.create(
            consultation=consultation,
            patient=appointment.patient,
            doctor=appointment.doctor,
            instructions=instructions
        )
        
        for m_name, dos, dur in zip(med_names, dosages, durations):
            if m_name.strip():
                EPrescriptionItem.objects.create(
                    eprescription=epres,
                    medicine_name=m_name,
                    dosage=dos or '1-0-1',
                    duration_days=int(dur) if dur.isdigit() else 5
                )
                
        appointment.status = 'COMPLETED'
        appointment.save()
        messages.success(request, f"E-Prescription issued for patient {appointment.patient.username}!")
        return redirect('doctor_appointments')
        
    return render(request, 'hospitals/create_eprescription.html', {'appointment': appointment})
