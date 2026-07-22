from django.db import models
from accounts.models import CustomUser
from hospitals.models import Doctor, Hospital

class PharmaceuticalAgency(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='agency_profile')
    name = models.CharField(max_length=255)
    registration_number = models.CharField(max_length=100, unique=True)
    contact_email = models.EmailField()
    
    def __str__(self):
        return self.name

class MedicalRepresentative(models.Model):
    agency = models.ForeignKey(PharmaceuticalAgency, on_delete=models.CASCADE, related_name='representatives')
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='rep_profile', null=True, blank=True)
    name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    
    def __str__(self):
        return f"{self.name} ({self.agency.name})"

class HospitalVisitQueue(models.Model):
    STATUS_CHOICES = (
        ('WAITING', 'Waiting'),
        ('IN_MEETING', 'In Meeting'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    )
    representative = models.ForeignKey(MedicalRepresentative, on_delete=models.CASCADE, related_name='queues')
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='queues')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='queues')
    joined_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='WAITING')
    queue_number = models.PositiveIntegerField(blank=True, null=True)
    
    class Meta:
        ordering = ['joined_at']

    def __str__(self):
        return f"Queue {self.queue_number} - {self.representative.name} for Dr. {self.doctor.name}"

class VisitLog(models.Model):
    queue = models.OneToOneField(HospitalVisitQueue, on_delete=models.CASCADE, related_name='visit_log')
    notes = models.TextField(blank=True, null=True)
    completed_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Log for {self.queue.representative.name} visiting Dr. {self.queue.doctor.name}"
