from django.contrib import admin
from django.urls import path
from django.shortcuts import render  # <-- Thêm import này

def home(request):
    return render(request, 'thaison-portfolio.html')  # <-- Dùng render để load template

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # trang chủ
]