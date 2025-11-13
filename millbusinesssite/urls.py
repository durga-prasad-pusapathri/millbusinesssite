from django.contrib import admin
from django.urls import path
from main.views import home, products, product_detail
from main import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("products/", products, name="products"),
    path("products/<str:name>/", product_detail, name="product_detail"),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
]



