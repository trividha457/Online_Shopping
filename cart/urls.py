from django.urls import path
from . import views



urlpatterns = [
    path('add-cart/<int:pk>/',views.CartView.as_view(),name='addtocarturl'),
    path('cartitems/',views.CartView.as_view(),name='cartitemsurl'),
    path('delete/<int:pk>/',views.ModifyCart.as_view(),name="deleteurl"),
    path('cart/',views.CartApiView.as_view())
    path('cart/<int:pk>/',views.CartModifyAPIView.as_view())
]