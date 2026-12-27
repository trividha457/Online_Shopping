from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from cart.models import Cart,CartItems
from .models import Orders, OrderItems
from django.contrib.auth.models import User
from django.db.models import Sum

class OrderView(View):
    def get(self,request,pk):
        return redirect('cartitemurl')
    def post(self, request, pk):
        cartobj = Cart.objects.get(cartno=pk)
        cartitems_qs = CartItems.objects.filter(cart=cartobj)
        userobj = User.objects.get( id=1)
        orderobj = Orders.objects.create(user=userobj)

        for item in cartitems_qs:
            OrderItems.objects.create(
                order=orderobj,
                product=item.products,
                quentity=item.quantity,
                amount=item.quantity * item.products.price,
            )

        cartobj.delete()
        return redirect('generatebillurl', pk=orderobj.orderno)


def generatebill(request, pk):
    if request.method =='GET':
        orderobj = Orders.objects.get( orderno=pk)
        orderitems_qs = OrderItems.objects.filter(order=orderobj)
        total=OrderItems.objects.filter(order=pk).aggregate(Sum('amount'))['amount__sum']
        return render(request, 'orders/bill.html', {'orderitems': orderitems_qs,'total':total})


