import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medication_system.settings')
django.setup()

from accounts.models import CustomUser
from pharmacies.models import Pharmacy, MedicineCategory, Medicine
from hospitals.models import Hospital, Department, Doctor
from agencies.models import PharmaceuticalAgency, MedicalRepresentative

def seed():
    # Categories
    cat1, _ = MedicineCategory.objects.get_or_create(name="Antibiotics", defaults={"description": "Antibacterial medications"})
    cat2, _ = MedicineCategory.objects.get_or_create(name="Painkillers", defaults={"description": "Analgesic and pain relief"})
    cat3, _ = MedicineCategory.objects.get_or_create(name="Cardiology", defaults={"description": "Heart and blood pressure"})

    # Pharmacy User & Pharmacy
    pharm_user, _ = CustomUser.objects.get_or_create(username="city_pharmacy", defaults={"email": "city@pharmacy.com", "role": "PHARMACY", "address": "123 Main Street"})
    pharm_user.set_password("pharmacy123")
    pharm_user.save()

    pharmacy, _ = Pharmacy.objects.get_or_create(user=pharm_user, defaults={"name": "City Care Pharmacy", "license_number": "LIC-998877", "address": "123 Main Street", "is_verified": True})

    # Medicines
    Medicine.objects.get_or_create(name="Amoxicillin 500mg", pharmacy=pharmacy, defaults={"generic_name": "Amoxicillin", "brand": "Amoxil", "category": cat1, "price": 12.50, "stock_quantity": 50, "expiry_date": "2027-12-31", "manufacturer": "Pharma Corp"})
    Medicine.objects.get_or_create(name="Paracetamol 650mg", pharmacy=pharmacy, defaults={"generic_name": "Acetaminophen", "brand": "Dolo", "category": cat2, "price": 5.00, "stock_quantity": 200, "expiry_date": "2028-06-30", "manufacturer": "HealthCare Ltd"})
    Medicine.objects.get_or_create(name="Atorvastatin 10mg", pharmacy=pharmacy, defaults={"generic_name": "Atorvastatin", "brand": "Lipitor", "category": cat3, "price": 25.00, "stock_quantity": 30, "expiry_date": "2026-11-30", "manufacturer": "Global Meds"})

    # Hospital User & Hospital
    hosp_user, _ = CustomUser.objects.get_or_create(username="metro_hospital", defaults={"email": "metro@hospital.com", "role": "HOSPITAL", "address": "456 Health Ave"})
    hosp_user.set_password("hospital123")
    hosp_user.save()

    hospital, _ = Hospital.objects.get_or_create(user=hosp_user, defaults={"name": "Metropolitan General Hospital", "address": "456 Health Ave", "contact_number": "+1234567890"})

    # Departments & Doctors
    dept, _ = Department.objects.get_or_create(hospital=hospital, name="Cardiology")
    Doctor.objects.get_or_create(department=dept, name="Sarah Jenkins", defaults={"specialization": "Cardiologist", "is_available": True})
    Doctor.objects.get_or_create(department=dept, name="Robert Chen", defaults={"specialization": "Interventional Cardiology", "is_available": True})

    print("Sample data successfully seeded!")

if __name__ == "__main__":
    seed()
