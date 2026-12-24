
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from django.db.models import Avg, Count
from decimal import Decimal

from .forms import RegisterForm, LoginForm
from .models import Product


def home(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'products': products})


def product_detail(request, product_id):
    product = get_object_or_404(
        Product.objects.select_related('seller').prefetch_related(
            'specifications',
            'reviews'
        ),
        id=product_id
    )

    real_reviews = product.reviews.filter(is_sample=False)

    rating_data = real_reviews.aggregate(
        average_rating=Avg('rating'),
        total_reviews=Count('id')
    )

    sample_reviews = product.reviews.filter(is_sample=True)

    return render(request, 'product_detail.html', {
        'product': product,
        'specifications': product.specifications.all(),
        'reviews': real_reviews,
        'sample_reviews': sample_reviews,
        'average_rating': rating_data['average_rating'],
        'total_reviews': rating_data['total_reviews'],
    })


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f"Welcome to ShopEase, {user.username}! Your account has been created."
            )
            return redirect('home')
        messages.error(
            request,
            "Please correct the errors below to create your account."
        )
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    next_url = request.POST.get('next') or request.GET.get('next', '')

    if request.method == 'POST':
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")

            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)

            return redirect('home')

        messages.error(request, "Invalid credentials. Please try again.")
    else:
        form = LoginForm(request=request)

    return render(request, 'login.html', {
        'form': form,
        'next': next_url
    })


@require_POST
def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(
            request,
            "You have been logged out successfully."
        )

    return redirect('home')


def add_to_cart(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)

        if product.stock <= 0:
            messages.error(request, "Product is out of stock.")
            return redirect('home')

        cart = request.session.get('cart', {})
        product_id = str(product.id)

        current_quantity = cart.get(product_id, 0)

        if current_quantity < product.stock:
            cart[product_id] = current_quantity + 1
            request.session['cart'] = cart
            messages.success(request, "Product added to cart!")
        else:
            messages.error(request, "Available stock limit reached.")

    return redirect('cart')


def cart(request):
    cart_data = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart_data.keys())

    cart_items = []
    total = Decimal('0.00')

    for product in products:
        quantity = cart_data.get(str(product.id), 0)
        subtotal = product.price * quantity

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

        total += subtotal

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


def remove_from_cart(request, product_id):
    if request.method == 'POST':
        cart_data = request.session.get('cart', {})
        cart_data.pop(str(product_id), None)
        request.session['cart'] = cart_data

    return redirect('cart')
