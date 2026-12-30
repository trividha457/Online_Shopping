from django.shortcuts import get_object_or_404, render, redirect
from django.views import View
from . models import Cart,CartItems
from products.models import Products
from django.contrib.auth.models import User
from rest_framework.views import APIView
from .serializer import CartNormalSerialzer,\
CartItemSerializer
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,\ HTTP_201_CREATED
HTTP_400_BAD_REQUEST


# Create your views here.
class CartView(View):
    def get(self,request,pk=None):
        userobj= User.objects.get(id=1);
        cart_qs=Cart.objects.filter(user= userobj)
        if len(cart_qs)==0:
           return render(request,'cart/cart.html',{'cartitems':None,'cartno':None})
        
        else:
          cartitems_qs= CartItems.objects.filter(cart=cart_qs[0])

      
          cartitems= []
          for item in cartitems_qs:
             item_details={}
             item_details['cartitemno']=item.cartitemno
             item_details['cartno']=item.cartitemno
             item_details['cart']=item.cart
             item_details['product']=item.products
             item_details['quantity']=item.quantity
             item_details['amount']=item.products.price * item.quantity
             cartitems.append(item_details)


              
          return render(request,'cart/cart.html',{"cartitems":cartitems,'cartno':cart_qs[0].cartno})

           
    def post(self,request,pk):
       qty = int(request.POST['qty'])
       userobj=User.objects.get(id=1);
       cart_qs= Cart.objects.filter(user = userobj)
       productobj = Products.objects.get(prdno=pk)

       if len(cart_qs)==0:
          cartobj=Cart.objects.create(user=userobj)
          CartItems.objects.create(cart=cartobj,products=productobj,quantity=qty)

       else:
          CartItems.objects.create(cart=cart_qs[0],products=productobj,quantity=qty)

       return redirect('cartitemsurl')


class ModifyCart(View):
   def post(self,request,pk):
      cartitemobj=get_object_or_404(
         CartItems,
         cartitemno=pk,
         cart__user_id=1,
      )
      cartitemobj.delete()
      return redirect('cartitemsurl')

class CartApiView(APIView):
   def get(self,request):
      pass
   def post(self,request):
     s_obj= CartNormalSerializer(data=request.data)
     if s_obj.is_valid()== True:
        uesrobj= User.objects.get(id=1)
        cart_qs=Cart.objects.filter(user=userobj)
        if len(cart_qs==0):
          cartobj= Cart.objects.create(user=userobj)
        s_obj.validated_data['cartno']=cartobj.cartno if len(cart_qs)==0 else cart_qs[0].cartno
        s_obj.save()
        return Response(status=HTTP_201_CREATED)


     else:
        return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)   

class CartModifyAPIView(APIView):
   def get(self,request,pk):
      cartobj=Cart.objects.get(cartno=pk)
      cartitems_qs= CartItems.objects.filter(cart=cartobj)
      s_obj = CartItemSerializer(cartitems_qs,mant=True)
      return Response(s_obj.data,status=HTTP_200_OK)

   def put(self,request,pk):
      pass
   def delete(self,request,pk):
      pass


