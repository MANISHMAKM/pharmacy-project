from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import PharmaceuticalAgency, MedicalRepresentative, HospitalVisitQueue, VisitLog
from .serializers import (PharmaceuticalAgencySerializer, MedicalRepresentativeSerializer,
                          HospitalVisitQueueSerializer, VisitLogSerializer)

class PharmaceuticalAgencyViewSet(viewsets.ModelViewSet):
    queryset = PharmaceuticalAgency.objects.all()
    serializer_class = PharmaceuticalAgencySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class MedicalRepresentativeViewSet(viewsets.ModelViewSet):
    queryset = MedicalRepresentative.objects.all()
    serializer_class = MedicalRepresentativeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['agency']
    search_fields = ['name']

class HospitalVisitQueueViewSet(viewsets.ModelViewSet):
    queryset = HospitalVisitQueue.objects.all()
    serializer_class = HospitalVisitQueueSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['representative', 'hospital', 'doctor', 'status']
    ordering_fields = ['joined_at', 'queue_number']

class VisitLogViewSet(viewsets.ModelViewSet):
    queryset = VisitLog.objects.all()
    serializer_class = VisitLogSerializer
    permission_classes = [permissions.IsAuthenticated]
