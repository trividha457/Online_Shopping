from django.urls import path
from . import views



urlpatterns=[
    path('createorder/<int:pk>/',views.OrderView.as_view(),name='createorderurl'),
    path('generatebill/<int:pk>/',views.generatebill,name='generatebillurl')
    
]