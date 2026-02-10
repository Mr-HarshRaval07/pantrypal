from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import FoodItem
from datetime import date


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


@login_required
def notifications(request):
    items = FoodItem.objects.filter(user=request.user)

    expiring_items = [
        item for item in items
        if item.is_expiring_soon() or item.is_expired()
    ]

    return render(request, 'pantry/notifications.html', {
        'expiring_items': expiring_items
    })



@login_required
def add_item(request):
    if request.method == "POST":
        FoodItem.objects.create(
            user=request.user,
            name=request.POST['name'],
            quantity=request.POST['quantity'],
            expiry_date=request.POST['expiry_date']
        )
        return redirect('dashboard')

    return render(request, 'pantry/add_item.html')


@login_required
def edit_item(request, item_id):
    item = get_object_or_404(FoodItem, id=item_id, user=request.user)

    if request.method == "POST":
        item.name = request.POST['name']
        item.quantity = request.POST['quantity']
        item.expiry_date = request.POST['expiry_date']
        item.save()
        return redirect('dashboard')

    return render(request, 'pantry/edit_item.html', {'item': item})


@login_required
def delete_item(request, item_id):
    item = get_object_or_404(FoodItem, id=item_id, user=request.user)
    item.delete()
    return redirect('dashboard')

@login_required
def dashboard(request):
    items = FoodItem.objects.filter(user=request.user)

    total = items.count()
    expiring = sum(1 for i in items if i.is_expiring_soon())
    fresh = total - expiring

    expiring_items = [
        item.name for item in items
        if item.is_expiring_soon() or item.is_expired()
    ]

    return render(request, 'pantry/dashboard.html', {
        'items': items,
        'total': total,
        'expiring': expiring,
        'fresh': fresh,
        'expiring_items': expiring_items
    })

