from django.urls import path
from vendor_info import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add_vendor', views.add_vendor, name="add_vendor"),
    path('all_vendors', views.all_vendors, name="all_vendors"),
    path('show_vendor/<int:id>', views.show_vendor, name="show_vendor"),
    path('delete_vendor/<int:id>', views.delete_vendor, name="delete_vendor"),
    path('signup', views.signup, name="signup"),
    path('user_login', views.user_login, name="user_login"),
    # path('dashboard/', views.dashboard, name='dashboard'),
    # path('user_logout/', views.user_logout, name='user_logout'),
]