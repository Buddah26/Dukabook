from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from .forms import CreateUserform
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import Customer, Order
from .forms import ProductForm
from django.shortcuts import render, redirect
from .forms import CombinedForm
from .models import Customer, Order

def customer_report(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    orders = Order.objects.filter(customer=customer)

    context = {
        'customer': customer,
        'orders': orders,
    }
    return render(request, 'customer_report.html', context)

def add_combined(request):
    if request.method == 'POST':
        form = CombinedForm(request.POST)
        if form.is_valid():
            # Save Customer
            customer = Customer.objects.create(
                name=form.cleaned_data['name'],
                phone=form.cleaned_data['phone'],
                Receipt_No=form.cleaned_data['Receipt_No'],
                Good_purchased=form.cleaned_data['Good_purchased'],
            )

            # Save Order
            Order.objects.create(
                customer=customer,
                products=form.cleaned_data['products'],
                total=form.cleaned_data['total'],
                status=form.cleaned_data['status'],
                date_added=form.cleaned_data['date_added']
            )

            return redirect('dashboard') 
    else:
        form = CombinedForm()
    
    return render(request, 'add_combined.html', {'form': form})

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_products')  
    else:
        form = ProductForm()

    return render(request, 'add_product.html', {'form': form})


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('products') 
    else:
        form = ProductForm()

    return render(request, 'add_product.html', {'form': form})



def update_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    form = OrderForm(request.POST or None, instance=order)
    if form.is_valid():
        form.save()
        return redirect('orders')  # or your dashboard page
    return render(request, 'update_order.html', {'form': form})

def delete_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.delete()
        return redirect('dashboard')
    return render(request, 'delete_order.html', {'order': order})

def dashboard(request):
    customers = Customer.objects.all()
    orders = Order.objects.all()
    total_Goods = orders.count()
    delivered = orders.filter(status="Delivered").count()
    pending = total_Goods - delivered

    return render(request, 'dashboard.html', {
        'customers': customers,
        'orders': orders,
        'total_Goods': total_Goods,
        'delivered': delivered,
        'pending': pending
    })
from .models import Product  
def product_list(request):
    products = Product.objects.all().order_by('-date_added')  
    return render(request, 'product_list.html', {'products': products})


def register(request):
    form = CreateUserform()
    if request.method == 'POST':
        form = CreateUserform(request.POST)
        if form.is_valid():
            form.save()
            user = form.cleaned_data.get('username')
            messages.success(request, 'account was created for' + user )
            return redirect('login')

    context = {'form':form}
    return render(request, 'register.html', context)

def loginPage(request):
    username = ''
    password = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

    user = authenticate(request, username=username, password=password)

    if user is not None: 
       login(request, user)
       return redirect('dashboard')
    else:
        messages.error(request, 'Invalid credentials')
    context={}
    return render(request, 'login.html', context)

def logoutUser(request):
    logout(request)
    return redirect('login') 

def sales(request):
    return render(request, 'addsales.html')

def orders(request):
    orders = Order.objects.all().order_by('-date_added')  # latest first
    return render(request, 'orders.html', {'orders': orders})


# views.py
from django.shortcuts import render, redirect
from .models import Order
from .forms import OrderForm

def add_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('orders')  # or wherever you want
    else:
        form = OrderForm()
    
    return render(request, 'add_order.html', {'form': form})
