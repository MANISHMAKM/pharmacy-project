from rest_framework import viewsets, filters, permissions
from django_filters.rest_framework import DjangoFilterBackend
from .models import Pharmacy, Medicine, MedicineCategory, StockAlert
from .serializers import PharmacySerializer, MedicineSerializer, MedicineCategorySerializer, StockAlertSerializer

class PharmacyViewSet(viewsets.ModelViewSet):
    queryset = Pharmacy.objects.all()
    serializer_class = PharmacySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'address']

class MedicineCategoryViewSet(viewsets.ModelViewSet):
    queryset = MedicineCategory.objects.all()
    serializer_class = MedicineCategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class MedicineViewSet(viewsets.ModelViewSet):
    queryset = Medicine.objects.all()
    serializer_class = MedicineSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'pharmacy', 'is_available']
    search_fields = ['name', 'generic_name', 'brand']
    ordering_fields = ['price', 'expiry_date']

class StockAlertViewSet(viewsets.ModelViewSet):
    queryset = StockAlert.objects.all()
    serializer_class = StockAlertSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only show alerts for the logged-in pharmacy
        if getattr(self.request.user, 'role', '') == 'PHARMACY':
            return StockAlert.objects.filter(pharmacy__user=self.request.user)
        return StockAlert.objects.none()
