import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medication_system.settings')
django.setup()

from pharmacies.models import Pharmacy, MedicineCategory, Medicine

def seed_more_medicines():
    # Fetch or create pharmacy
    pharmacy = Pharmacy.objects.first()
    if not pharmacy:
        print("No pharmacy found to attach medicines to.")
        return

    # Categories
    antibiotics, _ = MedicineCategory.objects.get_or_create(name="Antibiotics")
    painkillers, _ = MedicineCategory.objects.get_or_create(name="Painkillers")
    cardiology, _ = MedicineCategory.objects.get_or_create(name="Cardiology")
    diabetic, _ = MedicineCategory.objects.get_or_create(name="Diabetic Care")
    allergy, _ = MedicineCategory.objects.get_or_create(name="Allergy & Cold")
    gastro, _ = MedicineCategory.objects.get_or_create(name="Gastrointestinal")

    medicines_data = [
        # Antibiotics
        {"name": "Azithromycin 500mg", "generic": "Azithromycin", "brand": "Zithromax", "cat": antibiotics, "price": 18.00, "stock": 45, "expiry": "2027-10-15", "mfg": "Pfizer"},
        {"name": "Ciprofloxacin 500mg", "generic": "Ciprofloxacin", "brand": "Cipro", "cat": antibiotics, "price": 14.20, "stock": 60, "expiry": "2027-08-20", "mfg": "Bayer"},
        {"name": "Augmentin 625mg", "generic": "Amoxicillin + Clavulanic Acid", "brand": "Augmentin", "cat": antibiotics, "price": 22.50, "stock": 35, "expiry": "2027-05-10", "mfg": "GSK"},
        
        # Painkillers
        {"name": "Ibuprofen 400mg", "generic": "Ibuprofen", "brand": "Advil", "cat": painkillers, "price": 6.50, "stock": 150, "expiry": "2028-03-15", "mfg": "Abbott"},
        {"name": "Tramadol 50mg", "generic": "Tramadol", "brand": "Ultram", "cat": painkillers, "price": 15.00, "stock": 25, "expiry": "2026-12-01", "mfg": "Sun Pharma"},
        {"name": "Naproxen 500mg", "generic": "Naproxen", "brand": "Aleve", "cat": painkillers, "price": 8.99, "stock": 80, "expiry": "2028-01-20", "mfg": "Roche"},

        # Diabetic
        {"name": "Metformin 500mg", "generic": "Metformin HCl", "brand": "Glucophage", "cat": diabetic, "price": 9.50, "stock": 200, "expiry": "2028-09-30", "mfg": "Merck"},
        {"name": "Glimepiride 2mg", "generic": "Glimepiride", "brand": "Amaryl", "cat": diabetic, "price": 11.00, "stock": 90, "expiry": "2027-11-15", "mfg": "Sanofi"},
        
        # Cardiology
        {"name": "Losartan 50mg", "generic": "Losartan Potassium", "brand": "Cozaar", "cat": cardiology, "price": 16.50, "stock": 70, "expiry": "2027-07-10", "mfg": "Merck"},
        {"name": "Amlodipine 5mg", "generic": "Amlodipine Besylate", "brand": "Norvasc", "cat": cardiology, "price": 7.80, "stock": 120, "expiry": "2028-04-05", "mfg": "Pfizer"},

        # Allergy
        {"name": "Cetirizine 10mg", "generic": "Cetirizine HCl", "brand": "Zyrtec", "cat": allergy, "price": 4.50, "stock": 180, "expiry": "2028-12-15", "mfg": "J&J"},
        {"name": "Loratadine 10mg", "generic": "Loratadine", "brand": "Claritin", "cat": allergy, "price": 5.99, "stock": 110, "expiry": "2028-08-10", "mfg": "Bayer"},

        # Gastro
        {"name": "Omeprazole 20mg", "generic": "Omeprazole", "brand": "Prilosec", "cat": gastro, "price": 12.00, "stock": 85, "expiry": "2027-09-25", "mfg": "AstraZeneca"},
        {"name": "Pantoprazole 40mg", "generic": "Pantoprazole Sodium", "brand": "Protonix", "cat": gastro, "price": 13.50, "stock": 95, "expiry": "2027-06-18", "mfg": "Pfizer"},
    ]

    for item in medicines_data:
        Medicine.objects.get_or_create(
            name=item["name"],
            pharmacy=pharmacy,
            defaults={
                "generic_name": item["generic"],
                "brand": item["brand"],
                "category": item["cat"],
                "price": item["price"],
                "stock_quantity": item["stock"],
                "expiry_date": item["expiry"],
                "manufacturer": item["mfg"],
                "is_available": True
            }
        )

    print(f"Successfully added {len(medicines_data)} medicines to {pharmacy.name}!")

if __name__ == "__main__":
    seed_more_medicines()
