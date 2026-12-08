from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods
from .forms import CustomerForm
from .models import Customer

def home(request):
    return render(request, 'customers/home.html')

def customer_list(request):
    customers = Customer.objects.order_by('id')
    return render(request, 'customers/customer_list.html', {'customers': customers})

@require_http_methods(['GET', 'POST'])
def add_customer(request):
    form = CustomerForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Customer added successfully.')
        return redirect('customer_list')
    return render(request, 'customers/add_customer.html', {'form': form})

@require_http_methods(['GET', 'POST'])
def edit_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    form = CustomerForm(request.POST if request.method == 'POST' else None, instance=customer)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Customer updated successfully.')
        return redirect('customer_list')
    return render(request, 'customers/edit_customer.html', {'form': form, 'customer': customer})

@require_http_methods(['GET', 'POST'])
def delete_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        messages.success(request, 'Customer deleted successfully.')
        return redirect('customer_list')
    return render(request, 'customers/delete_customer.html', {'customer': customer})
