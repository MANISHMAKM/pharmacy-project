from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Cart, CartItem, Order, OrderItem, Invoice
from pharmacies.models import Medicine, Pharmacy
from notifications.models import Notification

@login_required
def add_to_cart(request, medicine_id):
    medicine = get_object_or_404(Medicine, id=medicine_id)
    if not medicine.is_available or medicine.stock_quantity <= 0:
        messages.error(request, f"{medicine.name} is currently out of stock.")
        return redirect('medicine_search')
        
    cart, _ = Cart.objects.get_or_create(customer=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, medicine=medicine)
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
        messages.success(request, f"Updated {medicine.name} quantity in your cart.")
    else:
        messages.success(request, f"Added {medicine.name} to your cart.")
        
    return redirect('view_cart')

@login_required
def view_cart(request):
    cart, _ = Cart.objects.get_or_create(customer=request.user)
    items = cart.items.select_related('medicine', 'medicine__pharmacy').all()
    
    total = sum(item.medicine.price * item.quantity for item in items)
    
    return render(request, 'orders/cart.html', {
        'cart': cart,
        'items': items,
        'total': total
    })

@login_required
def remove_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__customer=request.user)
    medicine_name = cart_item.medicine.name
    cart_item.delete()
    messages.info(request, f"Removed {medicine_name} from cart.")
    return redirect('view_cart')

@login_required
def checkout(request):
    cart = get_object_or_404(Cart, customer=request.user)
    items = cart.items.select_related('medicine', 'medicine__pharmacy').all()
    
    if not items.exists():
        messages.warning(request, "Your cart is empty.")
        return redirect('medicine_search')
        
    total = sum(item.medicine.price * item.quantity for item in items)
    pharmacy = items.first().medicine.pharmacy
    
    if request.method == 'POST':
        address = request.POST.get('shipping_address', request.user.address or '')
        if not address:
            messages.error(request, "Shipping address is required.")
            return render(request, 'orders/checkout.html', {'items': items, 'total': total})
            
        # Create order
        order = Order.objects.create(
            customer=request.user,
            pharmacy=pharmacy,
            total_amount=total,
            shipping_address=address,
            status='PENDING'
        )
        
        # Create order items and deduct stock
        for item in items:
            OrderItem.objects.create(
                order=order,
                medicine=item.medicine,
                quantity=item.quantity,
                price=item.medicine.price
            )
            # Deduct stock
            item.medicine.stock_quantity = max(0, item.medicine.stock_quantity - item.quantity)
            item.medicine.save()
            
        # Clear cart
        cart.items.all().delete()
        
        # Generate Invoice
        Invoice.objects.create(
            order=order,
            invoice_number=f"INV-{order.id:06d}"
        )
        
        # Create In-App Notification for Pharmacy & Customer
        Notification.objects.create(
            user=pharmacy.user,
            title=f"New Order Received #{order.id}",
            message=f"New order #{order.id} placed by {request.user.username} for ₹{total}."
        )
        Notification.objects.create(
            user=request.user,
            title=f"Order Placed #{order.id}",
            message=f"Your order #{order.id} for ₹{total} at {pharmacy.name} is now PENDING."
        )
        
        messages.success(request, f"Order #{order.id} placed successfully!")
        return redirect('customer_orders')
        
    return render(request, 'orders/checkout.html', {
        'items': items,
        'total': total,
        'pharmacy': pharmacy
    })

@login_required
def customer_orders(request):
    orders = Order.objects.filter(customer=request.user).prefetch_related('items__medicine').order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})

@login_required
def pharmacy_orders(request):
    try:
        pharmacy = request.user.pharmacy_profile
    except Exception:
        messages.error(request, "You must be logged in as a Pharmacy.")
        return redirect('dashboard')
        
    orders = Order.objects.filter(pharmacy=pharmacy).prefetch_related('items__medicine', 'customer').order_by('-created_at')
    return render(request, 'orders/pharmacy_orders.html', {'orders': orders, 'pharmacy': pharmacy})

@login_required
def update_order_status(request, order_id):
    try:
        pharmacy = request.user.pharmacy_profile
    except Exception:
        messages.error(request, "Unauthorized")
        return redirect('dashboard')
        
    order = get_object_or_404(Order, id=order_id, pharmacy=pharmacy)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            
            # Send Notification to Customer
            Notification.objects.create(
                user=order.customer,
                title=f"Order Status Update #{order.id}",
                message=f"Your order #{order.id} at {pharmacy.name} status is now {order.get_status_display()}."
            )
            
            messages.success(request, f"Order #{order.id} status updated to {order.get_status_display()}.")
            
    return redirect('pharmacy_orders')
