from django.shortcuts import render

# ==========================================
# 1. VİTRİN & KİMLİK DOĞRULAMA
# ==========================================
def home_view(request):
    return render(request, 'home.html')



# ==========================================
# 2. MÜŞTERİ PANELİ VE OPERASYONLAR
# ==========================================
def client_dashboard_view(request):
    return render(request, 'dashboard.html')

def order_form_view(request):
    return render(request, 'talep.html')

def project_room_view(request):
    return render(request, 'workspace.html')

def billing_view(request):
    return render(request, 'finans.html')

def proposal_view(request):
    return render(request, 'teklif.html')

def ticket_view(request):
    return render(request, 'ticket.html')

def store_view(request):
    return render(request, 'eklenti.html')

def brand_hub_view(request):
    return render(request, 'markamerkez.html')

def faq_view(request):
    return render(request, 'sss.html')

# ==========================================
# 3. YÖNETİCİ KOKPİTİ
# ==========================================
def admin_dashboard_view(request):
    return render(request, 'admiin.html')