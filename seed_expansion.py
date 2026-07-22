import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medication_system.settings')
django.setup()

from pharmacies.models import DrugInteraction
from hospitals.models import Hospital, HospitalResource

def seed_expansion():
    # Drug interactions
    DrugInteraction.objects.get_or_create(
        drug_a="Ibuprofen", drug_b="Aspirin",
        defaults={"severity": "HIGH", "description": "Concomitant use increases risk of gastrointestinal ulceration and bleeding."}
    )
    DrugInteraction.objects.get_or_create(
        drug_a="Amoxicillin", drug_b="Methotrexate",
        defaults={"severity": "MODERATE", "description": "Penicillins may decrease the renal excretion of methotrexate, increasing risk of toxicity."}
    )
    DrugInteraction.objects.get_or_create(
        drug_a="Warfarin", drug_b="Tramadol",
        defaults={"severity": "HIGH", "description": "May increase the anticoagulant effect of warfarin and increase bleeding risk."}
    )
    DrugInteraction.objects.get_or_create(
        drug_a="Metformin", drug_b="Cimetidine",
        defaults={"severity": "MODERATE", "description": "May increase plasma concentration of metformin."}
    )

    # Hospital Resources
    hospitals = Hospital.objects.all()
    for h in hospitals:
        HospitalResource.objects.get_or_create(
            hospital=h,
            defaults={
                "total_beds": 150,
                "available_beds": 62,
                "icu_beds": 20,
                "available_icu_beds": 8,
                "ventilators": 12,
                "available_ventilators": 4
            }
        )

    print("Expansion data (Drug Interactions & Hospital Resources) successfully seeded!")

if __name__ == "__main__":
    seed_expansion()
