from rest_framework import serializers
from .models import PharmaceuticalAgency, MedicalRepresentative, HospitalVisitQueue, VisitLog

class PharmaceuticalAgencySerializer(serializers.ModelSerializer):
    class Meta:
        model = PharmaceuticalAgency
        fields = '__all__'

class MedicalRepresentativeSerializer(serializers.ModelSerializer):
    agency_name = serializers.CharField(source='agency.name', read_only=True)
    class Meta:
        model = MedicalRepresentative
        fields = '__all__'

class HospitalVisitQueueSerializer(serializers.ModelSerializer):
    representative_name = serializers.CharField(source='representative.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    hospital_name = serializers.CharField(source='hospital.name', read_only=True)
    
    class Meta:
        model = HospitalVisitQueue
        fields = '__all__'

class VisitLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitLog
        fields = '__all__'
