from django.urls import path
from . import views

urlpatterns = [
    # Vitrin
    path('', views.home_view, name='home'),
   
    path('sss/', views.faq_view, name='faq'),
    
    # Müşteri Paneli
    path('panel/', views.client_dashboard_view, name='client_dashboard'),
    path('panel/siparis/', views.order_form_view, name='order_form'),
    path('panel/proje/', views.project_room_view, name='project_room'),
    path('panel/finans/', views.billing_view, name='billing'),
    path('panel/teklif/', views.proposal_view, name='proposal'),
    path('panel/destek/', views.ticket_view, name='ticket'),
    path('panel/magaza/', views.store_view, name='store'),
    path('panel/marka/', views.brand_hub_view, name='brand_hub'),
    
    # Yönetici (Admin)
    path('patron/', views.admin_dashboard_view, name='admin_dashboard'),
]

