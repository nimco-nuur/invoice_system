from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Customer, Invoice

def add_customer(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")

        Customer.objects.create(
            name=name,
            phone=phone,
            email=email
        )
        return redirect('add_customer')

    customers = Customer.objects.all()
    return render(request, "core/add_customer.html", {"customers": customers})

# def dashboard(request):
#     return render(request, "core/dashboard.html", {
#         "customers": Customer.objects.count(),
#         "orders": Order.objects.count(),
#         "payments": Payment.objects.count(),
#     })
