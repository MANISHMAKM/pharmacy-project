from django.db import models
from accounts.models import CustomUser

class CustomerProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='customer_profile')
    date_of_birth = models.DateField(blank=True, null=True)
    blood_group = models.CharField(max_length=10, blank=True, null=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"

class Prescription(models.Model):
    customer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='prescriptions')
    file = models.FileField(upload_to='prescriptions/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"Prescription for {self.customer.username} on {self.uploaded_at.date()}"

class FavouriteMedicine(models.Model):
    customer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='favourite_medicines')
    medicine = models.ForeignKey('pharmacies.Medicine', on_delete=models.CASCADE, related_name='favourited_by')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('customer', 'medicine')

    def __str__(self):
        return f"{self.customer.username} -> {self.medicine.name}"

class MedicineReminder(models.Model):
    customer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='reminders')
    medicine_name = models.CharField(max_length=255)
    dosage = models.CharField(max_length=100) # e.g. "1 Tablet"
    reminder_time = models.TimeField()
    frequency = models.CharField(max_length=50, default='Daily')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reminder: {self.medicine_name} for {self.customer.username} at {self.reminder_time}"
