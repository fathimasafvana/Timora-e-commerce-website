
from django.urls import path

from .views import (
    RegisterView,
    LoginView,
    RefreshView,
    ProfileView,
    AddressListCreateView,
    AddressDetailView
)
from .views import LogoutView

urlpatterns = [

    path('register/', RegisterView.as_view(), name='register'),

    path('login/', LoginView.as_view(), name='login'),

    path('refresh/', RefreshView.as_view(), name='refresh'),

    path('profile/', ProfileView.as_view(), name='profile'),

    path('addresses/', AddressListCreateView.as_view(), name='addresses'),

    path('addresses/<int:pk>/', AddressDetailView.as_view(), name='address-detail'),
    
    path('logout/', LogoutView.as_view(), name='logout'),

]
