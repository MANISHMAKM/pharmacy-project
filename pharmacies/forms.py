from django import forms
from .models import Medicine

class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = ['name', 'generic_name', 'brand', 'category', 'description', 'price', 'stock_quantity', 'expiry_date', 'manufacturer', 'image', 'is_available']
        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }
