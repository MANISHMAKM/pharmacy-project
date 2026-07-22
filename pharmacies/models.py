from django.db import models
from accounts.models import CustomUser

class Pharmacy(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='pharmacy_profile')
    name = models.CharField(max_length=255)
    license_number = models.CharField(max_length=100, unique=True)
    address = models.TextField()
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name

class MedicineCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.name

class Medicine(models.Model):
    pharmacy = models.ForeignKey(Pharmacy, on_delete=models.CASCADE, related_name='medicines')
    category = models.ForeignKey(MedicineCategory, on_delete=models.SET_NULL, null=True, related_name='medicines')
    name = models.CharField(max_length=255)
    generic_name = models.CharField(max_length=255)
    brand = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    expiry_date = models.DateField()
    manufacturer = models.CharField(max_length=255)
    image = models.ImageField(upload_to='medicines/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name} - {self.pharmacy.name}"
    
    def save(self, *args, **kwargs):
        if self.stock_quantity <= 0:
            self.is_available = False
        else:
            self.is_available = True
        super().save(*args, **kwargs)

class StockAlert(models.Model):
    pharmacy = models.ForeignKey(Pharmacy, on_delete=models.CASCADE, related_name='stock_alerts')
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='alerts')
    alert_threshold = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Alert for {self.medicine.name} at {self.pharmacy.name}"

class DrugInteraction(models.Model):
    SEVERITY_CHOICES = (
        ('HIGH', 'High Danger - Avoid Combination'),
        ('MODERATE', 'Moderate Caution Required'),
        ('MILD', 'Mild Interaction'),
    )
    drug_a = models.CharField(max_length=255) # Generic name or active ingredient
    drug_b = models.CharField(max_length=255)
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES, default='MODERATE')
    description = models.TextField()

    class Meta:
        unique_together = ('drug_a', 'drug_b')

    def __str__(self):
        return f"Interaction: {self.drug_a} + {self.drug_b} ({self.get_severity_display()})"

class ReturnRefund(models.Model):
    STATUS_CHOICES = (
        ('REQUESTED', 'Requested'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('REFUNDED', 'Refunded'),
    )
    # Lazy reference to Order
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, related_name='refund_requests')
    customer = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='REQUESTED')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Refund #{self.id} for Order #{self.order.id} ({self.get_status_display()})"
