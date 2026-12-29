from django.shortcuts import render
from .models import Products
from rest_framework.decorators import api_view
from .serializer import prdSerializer
from rest_framework.response import Response
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_201_CREATED,
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND,
)





# Create your views here.

def getproducts(request):
    if request.method == 'GET':
        prd_qs = Products.objects.all()
    return render(request, 'products/home.html', {'products': prd_qs})


def detailproduct(request, pk):
   if request.method == 'GET':
      prd = Products.objects.get(prdno=pk)
      return render(request, 'products/detail.html', {'product': prd})

@api_view(['GET','POST'])
def products(request):
    if request.method =='GET':
        products_qs=Products.objects.all()
        s_obj=prdSerializer(products_qs,many=True)
        return Response(s_obj.data,status=HTTP_200_OK)
    if request.method =='POST':
        s_obj=prdSerializer(data=request.data)

        if s_obj.is_valid()== True:
            s_obj.save()
            return Response(status=HTTP_201_CREATED) 
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
def modifyproducts(request,pno):
    if request.method=="GET":
        try:
            product=get_object_or_404(products,pk=pno)
        except Products.DoesNotExist:
            return Response(status=HTTP_404_NOT_FOUND)
        s_obj=prdSerializer(product)
        return Response(s_obj.data,status=HTTP_200_OK)
    if request.method=="PUT":
        product=get_object_or_404_NOT_FOUND(products,pk=pno)
        s_obj= prdSerializer(product,data=request.data,partial=True)
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(s_obj.error,status=HTTP_400_BAD_REQUEST)

    if request.method=='DELETE':
        product=get_object_or_404_NOT_FOUND(products,pk=pno)
        product.delete()
        return Response(status=HTTP_200_OK)







