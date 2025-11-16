from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from products.forms import ProductForm
from products.models import Product
from django.contrib import messages

@login_required
def index(request):
    user = request.user
    products = Product.objects.filter(company=user.company, is_active=True)
    is_viewer = (user.role == "viewer")

    if request.method == "POST":
        if is_viewer:
            messages.warning(request, "Viewers cannot create products.")
            return redirect("/")
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.company = user.company
            product.created_by = user
            product.save()
            messages.success(request, f"Product '{product.name}' created successfully!")
            return redirect("/")
    else:
        form = ProductForm()

    return render(request, "index.html", {
        "form": form,
        "products": products,
        "is_viewer": is_viewer,
    })
