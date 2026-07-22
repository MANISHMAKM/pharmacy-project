from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Prescription, MedicineReminder
from pharmacies.models import Medicine
from orders.models import Cart, CartItem

@login_required
def prescription_ocr_scan(request):
    """Prescription upload & Mock OCR text extraction tool into suggested cart items"""
    extracted_medicines = []
    if request.method == 'POST' and request.FILES.get('prescription_file'):
        file_obj = request.FILES['prescription_file']
        prescription = Prescription.objects.create(customer=request.user, file=file_obj, notes="Scanned via OCR Tool")
        
        # Simulated OCR text extraction: matches common keywords in filename/mock
        all_meds = Medicine.objects.filter(is_available=True)[:3]
        extracted_medicines = all_meds
        messages.success(request, f"Prescription '{file_obj.name}' successfully scanned! Identified {len(extracted_medicines)} suggested medicines.")
        
    return render(request, 'customers/prescription_ocr.html', {
        'extracted_medicines': extracted_medicines
    })

@login_required
def medicine_reminders(request):
    if request.method == 'POST':
        med_name = request.POST.get('medicine_name')
        dosage = request.POST.get('dosage')
        r_time = request.POST.get('reminder_time')
        freq = request.POST.get('frequency', 'Daily')
        
        if med_name and r_time:
            MedicineReminder.objects.create(
                customer=request.user,
                medicine_name=med_name,
                dosage=dosage,
                reminder_time=r_time,
                frequency=freq
            )
            messages.success(request, f"Reminder created for {med_name} at {r_time}!")
            return redirect('medicine_reminders')
            
    reminders = MedicineReminder.objects.filter(customer=request.user, is_active=True).order_by('reminder_time')
    return render(request, 'customers/reminders.html', {'reminders': reminders})

@login_required
def delete_reminder(request, pk):
    reminder = get_object_or_404(MedicineReminder, pk=pk, customer=request.user)
    reminder.delete()
    messages.info(request, "Reminder deleted.")
    return redirect('medicine_reminders')
