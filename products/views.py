
from django.shortcuts import render, redirect
from .forms import ProductForm
from .models import Product
from django.db.models import Sum

from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required


def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'products/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('login')


@login_required
def add_product(request):

    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('add_product')

    else:
        form = ProductForm()

    return render(request, 'products/add_product.html', {'form': form})


@login_required
def product_list(request):

    search_query = request.GET.get('q')

    if search_query:
        products = Product.objects.filter(
            product_name__icontains=search_query
        )
    else:
        products = Product.objects.all()

    return render(request, 'products/product_list.html', {
        'products': products,
        'search_query': search_query
    })


@login_required
def update_product(request, id):

    product = Product.objects.get(product_id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()
            return redirect('product_list')

    else:
        form = ProductForm(instance=product)

    return render(request, 'products/update_product.html', {'form': form})


@login_required
def delete_product(request, id):

    product = Product.objects.get(product_id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'products/delete_product.html', {'product': product})


@login_required
def dashboard(request):

    total_products = Product.objects.count()

    total_quantity = Product.objects.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    low_stock = Product.objects.filter(quantity__lte=5).count()

    return render(request, 'products/dashboard.html', {
        'total_products': total_products,
        'total_quantity': total_quantity,
        'low_stock': low_stock
    })
