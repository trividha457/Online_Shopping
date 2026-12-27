from django.urls import path
from .import views

urlpatterns = [
    path('home/',views.getproducts, name='home'),
    path('detail/', views.detailproduct),
    path('detail/<int:pk>/',views.detailproduct, name='detailurl'),
    
]