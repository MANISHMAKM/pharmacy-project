from django.contrib import admin
from .models import PharmaceuticalAgency, MedicalRepresentative, HospitalVisitQueue, VisitLog

admin.site.register(PharmaceuticalAgency)
admin.site.register(MedicalRepresentative)
admin.site.register(HospitalVisitQueue)
admin.site.register(VisitLog)
