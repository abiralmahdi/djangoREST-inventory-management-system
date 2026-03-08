# inventoryManagementSystem/urls.py
from django.contrib import admin
from django.urls import path, include  # include is needed to include app urls

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include URLs from the inventory app
    path('', include('home.urls')),  # routes API endpoints and any other views
]