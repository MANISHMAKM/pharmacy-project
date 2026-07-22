from django.contrib import admin
from .models import (Hospital, Department, Doctor, DoctorSchedule, MeetingSlot, 
                    Appointment, Consultation, EPrescription, EPrescriptionItem, 
                    DoctorReview)

admin.site.register(Hospital)
admin.site.register(Department)
admin.site.register(Doctor)
admin.site.register(DoctorSchedule)
admin.site.register(MeetingSlot)
admin.site.register(Appointment)
admin.site.register(Consultation)
admin.site.register(EPrescription)
admin.site.register(EPrescriptionItem)
admin.site.register(DoctorReview)
