from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.getproducts, name="home"),
    path("detail/<int:pk>/", views.detailproduct, name="detailurl"),
    path("products/", views.products),
    path('products/<int:pno>/',views.modifyproducts),
]