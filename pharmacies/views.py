from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count
from .models import Medicine, MedicineCategory, Pharmacy, DrugInteraction, ReturnRefund
from .forms import MedicineForm
from orders.models import Order, OrderItem

def medicine_search(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    
    medicines = Medicine.objects.filter(is_available=True)
    
    if query:
        medicines = medicines.filter(
            Q(name__icontains=query) | 
            Q(generic_name__icontains=query) | 
            Q(brand__icontains=query)
        )
    if category_id:
        medicines = medicines.filter(category_id=category_id)
        
    categories = MedicineCategory.objects.all()
    
    return render(request, 'pharmacies/medicine_list.html', {
        'medicines': medicines,
        'categories': categories,
        'query': query,
        'selected_category': category_id
    })

def drug_interaction_checker(request):
    drug1 = request.GET.get('drug1', '').strip()
    drug2 = request.GET.get('drug2', '').strip()
    
    interaction = None
    all_interactions = DrugInteraction.objects.all()
    
    if drug1 and drug2:
        interaction = DrugInteraction.objects.filter(
            (Q(drug_a__icontains=drug1) & Q(drug_b__icontains=drug2)) |
            (Q(drug_a__icontains=drug2) & Q(drug_b__icontains=drug1))
        ).first()
        
    return render(request, 'pharmacies/drug_checker.html', {
        'drug1': drug1,
        'drug2': drug2,
        'interaction': interaction,
        'sample_interactions': all_interactions
    })

@login_required
def add_medicine(request):
    try:
        pharmacy = request.user.pharmacy_profile
    except Pharmacy.DoesNotExist:
        return redirect('dashboard')
        
    if request.method == 'POST':
        form = MedicineForm(request.POST, request.FILES)
        if form.is_valid():
            medicine = form.save(commit=False)
            medicine.pharmacy = pharmacy
            medicine.save()
            return redirect('dashboard')
    else:
        form = MedicineForm()
        
    return render(request, 'pharmacies/medicine_form.html', {'form': form, 'title': 'Add New Medicine'})

@login_required
def edit_medicine(request, pk):
    try:
        pharmacy = request.user.pharmacy_profile
    except Pharmacy.DoesNotExist:
        return redirect('dashboard')
        
    medicine = get_object_or_404(Medicine, pk=pk, pharmacy=pharmacy)
    
    if request.method == 'POST':
        form = MedicineForm(request.POST, request.FILES, instance=medicine)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = MedicineForm(instance=medicine)
        
    return render(request, 'pharmacies/medicine_form.html', {'form': form, 'title': 'Edit Medicine'})

@login_required
def delete_medicine(request, pk):
    try:
        pharmacy = request.user.pharmacy_profile
    except Pharmacy.DoesNotExist:
        return redirect('dashboard')
        
    medicine = get_object_or_404(Medicine, pk=pk, pharmacy=pharmacy)
    medicine_name = medicine.name
    medicine.delete()
    messages.info(request, f"Deleted {medicine_name}.")
    return redirect('dashboard')

@login_required
def pharmacy_analytics(request):
    try:
        pharmacy = request.user.pharmacy_profile
    except Exception:
        messages.error(request, "Pharmacy access required.")
        return redirect('dashboard')
        
    orders = Order.objects.filter(pharmacy=pharmacy)
    total_revenue = orders.aggregate(Sum('total_amount'))['total_amount__sum'] or 0.00
    total_orders_count = orders.count()
    completed_orders = orders.filter(status='DELIVERED').count()
    
    # Top sold medicines
    top_items = OrderItem.objects.filter(order__pharmacy=pharmacy).values(
        'medicine__name'
    ).annotate(total_qty=Sum('quantity')).order_by('-total_qty')[:5]
    
    labels = [item['medicine__name'] for item in top_items] or ["Amoxicillin", "Paracetamol", "Azithromycin"]
    data = [item['total_qty'] for item in top_items] or [12, 25, 8]
    
    return render(request, 'pharmacies/analytics.html', {
        'pharmacy': pharmacy,
        'total_revenue': total_revenue,
        'total_orders_count': total_orders_count,
        'completed_orders': completed_orders,
        'chart_labels': labels,
        'chart_data': data
    })
