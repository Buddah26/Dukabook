from django.urls import path
from .import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('customer_report/<int:customer_id>/', views.customer_report, name='customer_report'),
    path('dashboard/',views.dashboard, name="dashboard"),
    path('login/',views.loginPage, name='login'),
    path('logout/',views.logoutUser, name='logout'),
    path('products/',views.product_list, name='products'),
    path('orders/',views.orders, name='orders'),
    path('delete/<int:pk>/', views.delete_order, name='delete_order'),
    path('sales/',views.sales, name='sales'),
    path('add-entry/', views.add_combined, name='add_combined'),
    path('add_product/', views.add_product, name='add_product'),
    path('update/<int:pk>/', views.update_order, name='update_order'),
    path('orders/add/', views.add_order, name='add_order'),
    path('register/',views.register, name='register')
]