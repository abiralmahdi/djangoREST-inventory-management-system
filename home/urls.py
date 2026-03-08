# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('api/products/', views.product_list, name='product-list'),
    path('api/products/create/', views.product_create, name='product-create'),
    path('api/products/<str:sku>/', views.product_detail, name='product-detail'),
    path('api/products/<str:sku>/update/', views.product_update, name='product-update'),
    path('api/products/<str:sku>/delete/', views.product_delete, name='product-delete'),
    path("api/login/", views.login_view, name="login"),
]