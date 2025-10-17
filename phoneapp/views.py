from django.shortcuts import render
from django.http import HttpResponse
from .models import *



def pros(request):
    pros =Products.objects.all()
    context = {
        "pros":pros
    }
    return render(request, 'index.html',context)

def category(request, pk):
    pros = Products.objects.filter(category=pk)
    cats = Categories.objects.all()
    context = {
        "pros":pros,
        "cats":cats,
        'product_name':"Product Name"
    }
    return render(request, 'category.html', context=context)

def supp(request):
    supp = Suppliers.objects.all()
    context = {
        "supp":supp
    }
    return render(request, 'supp.html', context)

def product_detail(request, pk):
    product = Products.objects.get(id=pk)
    return render(request, 'product_detail.html', {'product': product})


def test(request):
    return HttpResponse('salom dunyo')