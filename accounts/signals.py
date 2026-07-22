from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser
from customers.models import CustomerProfile
from pharmacies.models import Pharmacy
from hospitals.models import Hospital
from agencies.models import PharmaceuticalAgency

@receiver(post_save, sender=CustomUser)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.role == 'CUSTOMER':
            CustomerProfile.objects.get_or_create(user=instance)
        elif instance.role == 'PHARMACY':
            Pharmacy.objects.get_or_create(user=instance, defaults={'name': f"{instance.username}'s Pharmacy", 'address': instance.address or '', 'license_number': f"LIC-{instance.id}"})
        elif instance.role == 'HOSPITAL':
            Hospital.objects.get_or_create(user=instance, defaults={'name': f"{instance.username}'s Hospital", 'address': instance.address or '', 'contact_number': instance.phone_number or ''})
        elif instance.role == 'AGENCY':
            PharmaceuticalAgency.objects.get_or_create(user=instance, defaults={'name': f"{instance.username}'s Agency", 'registration_number': f"REG-{instance.id}", 'contact_email': instance.email or 'agency@example.com'})
