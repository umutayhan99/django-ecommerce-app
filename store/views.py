from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import Category, product,Customer, Order


# Create your views here.

def mainpage(request):
    

    categories = Category.objects.all()
    category_id = request.GET.get('category')

    if category_id:
        products = product.objects.filter(category_id=category_id)


    else:
        products=product.objects.all()


    context = {'products': products, 'categories': categories}

    return render(request, 'store/mainpage.html', context)




def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    p_id = str(product_id)
    cart[p_id] = cart.get(p_id, 0) + 1
    request.session['cart'] = cart
    return redirect(request.META.get('HTTP_REFERER', 'homepage'))

def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_price = 0
    invalid_ids = []

    for product_id, quantity in cart.items():
        item = product.objects.filter(id=int(product_id)).first()
        if item:
            subtotal = item.price * quantity
            total_price += subtotal
            cart_items.append({
                'product': item,
                'quantity': quantity,
                'subtotal': subtotal
            })
        else:
            invalid_ids.append(product_id)

    if invalid_ids:
        for p_id in invalid_ids:
            del cart[p_id]
        request.session['cart'] = cart

    context = {
        'cart_items': cart_items,
        'total_price': total_price
    }
    return render(request, 'store/cart.html', context)

def decrease_cart(request, product_id):
    cart = request.session.get('cart', {})
    p_id = str(product_id)
    if p_id in cart:
        if cart[p_id] > 1:
            cart[p_id] -= 1
        else:
            del cart[p_id]
        request.session['cart'] = cart
    return redirect('cart_detail')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    p_id = str(product_id)
    if p_id in cart:
        del cart[p_id]
        request.session['cart'] = cart
    return redirect('cart_detail')

def signup(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if Customer.objects.filter(email=email).exists():
            return render(request, 'store/signup.html', {'error': 'Bu e-posta adresi zaten kayıtlı.'})

        customer = Customer(
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            email=email,
            password=make_password(password)
        )
        customer.save()
        return redirect('homepage')

    return render(request, 'store/signup.html')
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        customer = Customer.objects.filter(email=email).first()
        if customer and check_password(password, customer.password):
            request.session['customer'] = customer.id
            return redirect('homepage')
        else:
            return render(request, 'store/login.html', {'error': 'E-posta veya şifre hatalı.'})

    return render(request, 'store/login.html')

def logout_view(request):
    request.session.clear()
    return redirect('homepage')


def checkout(request):
    if request.method == 'POST':
        customer_id = request.session.get('customer')
        if not customer_id:
            return redirect('login')

        address = request.POST.get('address')
        phone = request.POST.get('phone')
        cart = request.session.get('cart', {})
        customer = Customer.objects.get(id=customer_id)

        for product_id, quantity in cart.items():
            item = product.objects.get(id=int(product_id))
            order = Order(
                customer=customer,
                product=item,
                price=item.price,
                address=address,
                phone=phone,
                quantity=quantity
            )
            order.save()

        request.session['cart'] = {}
        return redirect('orders')

def orders_view(request):
    customer_id = request.session.get('customer')
    if not customer_id:
        return redirect('login')

    orders = Order.objects.filter(customer_id=customer_id).order_by('-date', '-id')
    return render(request, 'store/orders.html', {'orders': orders})

def product_detail(request, product_id):
    item = product.objects.get(id=product_id)
    return render(request, 'store/product_detail.html', {'product': item})