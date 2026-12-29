from rest_framework import serializers
from .models import CartItems,Cart
from products.models import Products

class CartNormalSerializer(serializers.Serializer):
    prdno=serializers.Integerfield()
    quantity = serializers.Integerfield()

    def create(self,validate_data):
        pno= validated_data['prdno']
        qty= validated_data['quantity']
        cno= validated_data['cartno']
        prdobj= Products.objects.get(prdno=pno)
        cartobj = Cart.objectsget(cartno=cno)

        CartItems.objects.create(cart = cno,products= pno,quentity=qty)
        
     