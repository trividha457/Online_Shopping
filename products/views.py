from django.shortcuts import  render
from django.http import HttpResponse
from .models import Products

# Create your views here.

def getproducts(request):
    if request.method == 'GET':
        prd_qs = Products.objects.all()
    return render(request, 'products/home.html', {'products': prd_qs})


def detailproduct(request, pk):
   if request.method == 'GET':
      prd = Products.objects.get(prdno=pk)
      return render(request, 'products/detail.html', {'product': prd})

