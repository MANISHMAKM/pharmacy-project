import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medication_system.settings')
django.setup()

from accounts.models import CustomUser
from agencies.models import PharmaceuticalAgency, MedicalRepresentative

def seed_agency():
    # Create Agency User
    agency_user, created = CustomUser.objects.get_or_create(
        username="agency_user",
        defaults={
            "email": "agency@pharma.com",
            "role": "AGENCY",
            "address": "789 Corporate Park, Suite 100",
            "phone_number": "+1987654321"
        }
    )
    agency_user.set_password("agency123")
    agency_user.save()

    # Create Agency Profile
    agency, _ = PharmaceuticalAgency.objects.get_or_create(
        user=agency_user,
        defaults={
            "name": "Apex Global Pharmaceuticals",
            "registration_number": "REG-991122",
            "contact_email": "apex@pharma.com"
        }
    )

    # Create Medical Representative
    rep_user, _ = CustomUser.objects.get_or_create(
        username="rep_john",
        defaults={
            "email": "john@pharma.com",
            "role": "AGENCY",
            "address": "City Medical Division",
            "phone_number": "+1987654322"
        }
    )
    rep_user.set_password("rep123")
    rep_user.save()

    MedicalRepresentative.objects.get_or_create(
        user=rep_user,
        agency=agency,
        defaults={
            "name": "John Doe (Apex Rep)",
            "phone_number": "+1987654322"
        }
    )

    print("Sample Agency Account ('agency_user' / 'agency123') and Rep Account ('rep_john' / 'rep123') successfully created!")

if __name__ == "__main__":
    seed_agency()
