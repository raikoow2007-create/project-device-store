from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),            
    path('detail/', views.detail, name='detail'),  
    path('software/', views.software, name='software'),
    path('products/', views.products, name='products'),
    path('products/category/<int:category_id>/', views.products, name='products_by_category'),
    path('sign-in/', views.login_view, name='sign-in'),
    path('cart/', views.cart, name='cart'),
    path('api/product/<int:product_id>/', views.get_product_details, name='api_product_details'),
]
