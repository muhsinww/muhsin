from django.shortcuts import render, redirect
from .forms import ProductForm
from .models import Product


def index(request):
    return render(request, 'index.html')


def product_add(request):

    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('product_read')

    else:
        form = ProductForm()

    return render(request, 'product_add.html', {'form': form})


def product_read(request):
    data = Product.objects.all()
    return render(request, 'product_read.html', {'data': data})