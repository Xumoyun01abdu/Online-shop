from django.shortcuts import render, redirect

from .models import Category, Customer, Product, Order
# Create your views here.


def index(request):
    context = {
        'categories': Category.objects.all(),
        'products': Product.objects.all(),
    }
    return render(request, 'index.html', context)

def create(request):
    if request.method == 'POST':
        category_name = request.POST.get('category')
        category = Category(name=category_name)
        category.save()
        return redirect('index')

    return render(request, 'create.html')


