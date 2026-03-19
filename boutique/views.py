from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .models import Categorie, Parfum, Commande
from .cart import Cart
from django.db.models import Q
from decimal import Decimal

def home(request, category_slug=None):
    categories = Categorie.objects.all()
    category = None
    parfums = Parfum.objects.all()
    if category_slug:
        category = get_object_or_404(Categorie, slug=category_slug)
        parfums = parfums.filter(categorie=category)
    query = request.GET.get('q')
    if query:
        parfums = parfums.filter(Q(nom__icontains=query) | Q(description__icontains=query))
    cart = Cart(request)
    return render(request, 'boutique/index.html', {
        'categories': categories, 'category': category, 'parfums': parfums, 'cart_count': len(cart)
    })

def cart_detail(request):
    cart = Cart(request)
    cart_items = []
    total = Decimal('0.00')
    for p_id, item in cart.cart.items():
        try:
            parfum = Parfum.objects.get(id=p_id)
            subtotal = parfum.prix * item['quantity']
            total += subtotal
            cart_items.append({'parfum': parfum, 'quantity': item['quantity'], 'total': subtotal})
        except Parfum.DoesNotExist: continue
    return render(request, 'boutique/cart.html', {'cart_items': cart_items, 'total': total, 'cart_count': len(cart)})

def checkout(request):
    cart = Cart(request)
    if len(cart) == 0: return redirect('home')
    total_checkout = sum(Parfum.objects.get(id=p_id).prix * item['quantity'] for p_id, item in cart.cart.items())
    
    if request.method == 'POST':
        mode = request.POST.get('payment_method')
        commande = Commande.objects.create(
            user=request.user if request.user.is_authenticated else None,
            nom_complet=request.POST.get('nom'), 
            email=request.POST.get('email'), 
            adresse=request.POST.get('adresse'), 
            total=total_checkout,
            mode_paiement=mode,
            paye=False
        )
        cart.clear()
        if mode == 'PayPal':
            return render(request, 'boutique/paiement_paypal.html', {'commande': commande})
        else:
            return render(request, 'boutique/instructions.html', {'commande': commande, 'mode': mode})
    return render(request, 'boutique/checkout.html', {'total': total_checkout, 'cart_count': len(cart)})

def inscription(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(); login(request, user)
            return redirect('home')
    else: form = UserCreationForm()
    return render(request, 'boutique/inscription.html', {'form': form})

@login_required
def mon_compte(request):
    commandes = Commande.objects.filter(user=request.user).order_by('-date_creation')
    return render(request, 'boutique/mon_compte.html', {'commandes': commandes})

def order_success(request): return render(request, 'boutique/success.html')
def add_to_cart(request, parfum_id):
    cart = Cart(request); cart.add(parfum_id)
    return redirect('cart_detail' if 'cart' in request.META.get('HTTP_REFERER', '') else 'home')
def remove_from_cart(request, parfum_id):
    cart = Cart(request); cart.remove(parfum_id); return redirect('cart_detail')
def decrement_cart(request, parfum_id):
    cart = Cart(request); cart.decrement(parfum_id); return redirect('cart_detail')
