from django.contrib import admin
from .models import Pharmacy, MedicineCategory, Medicine, StockAlert, DrugInteraction, ReturnRefund

admin.site.register(Pharmacy)
admin.site.register(MedicineCategory)
admin.site.register(Medicine)
admin.site.register(StockAlert)
admin.site.register(DrugInteraction)
admin.site.register(ReturnRefund)
