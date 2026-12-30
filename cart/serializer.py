from rest_framework import serializers
from .models import CartItems,Cart
from products.models import Products
from rest_framework.exceptions import ValidationError
from products.serializer import prdserializer

class CartNormalSerializer(serializers.Serializer):
    prdno=serializers.Integerfield()
    quantity = serializers.Integerfield()

    def validate(self,validated_data):
        qty=validated_data['quantity']
        if qty <=0:
            raise ValidationError('negative quentity is not aloowed')
        return validated_data



    def create(self,validate_data):
        pno= validated_data['prdno']
        qty= validated_data['quantity']
        cno= validated_data['cartno']
        prdobj= Products.objects.get(prdno=pno)
        cartobj = Cart.objectsget(cartno=cno)

        cartitem=CartItems.objects.create(cart = cartobj,products= prdjob ,quentity=qty)
        return cartitem

class CartItemSerializer(serializers.ModelSerializer):
    product = prdSerializer()
    class Meta:
        model = CartItems
        fields=['cartitemno','cart','product']
         
     