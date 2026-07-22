from rest_framework import viewsets, permissions
from .models import CustomerProfile, Prescription, FavouriteMedicine
from .serializers import CustomerProfileSerializer, PrescriptionSerializer, FavouriteMedicineSerializer

class CustomerProfileViewSet(viewsets.ModelViewSet):
    queryset = CustomerProfile.objects.all()
    serializer_class = CustomerProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CustomerProfile.objects.filter(user=self.request.user)

class PrescriptionViewSet(viewsets.ModelViewSet):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Prescription.objects.filter(customer=self.request.user)

class FavouriteMedicineViewSet(viewsets.ModelViewSet):
    queryset = FavouriteMedicine.objects.all()
    serializer_class = FavouriteMedicineSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return FavouriteMedicine.objects.filter(customer=self.request.user)
