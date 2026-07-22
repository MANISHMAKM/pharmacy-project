from django.contrib import admin
from .models import CustomerProfile, Prescription, FavouriteMedicine, MedicineReminder

admin.site.register(CustomerProfile)
admin.site.register(Prescription)
admin.site.register(FavouriteMedicine)
admin.site.register(MedicineReminder)
