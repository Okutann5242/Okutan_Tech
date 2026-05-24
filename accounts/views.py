from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, get_user_model
from django.contrib import messages

User = get_user_model()

def auth_view(request):
    # Kullanıcı zaten giriş yapmışsa, panele yolla
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        return redirect('client_dashboard')

    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        # --- GİRİŞ İŞLEMİ (LOGIN) ---
        if form_type == 'login':
            email = request.POST.get('email')
            password = request.POST.get('password')
            user = authenticate(request, username=email, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, "Hoş geldin!")
                # Adminse admin paneline, değilse müşteri paneline
                if user.is_staff:
                    return redirect('admin_dashboard')
                return redirect('client_dashboard')
            else:
                messages.error(request, "E-posta veya şifre hatalı.")

        # --- KAYIT İŞLEMİ (REGISTER) ---
        elif form_type == 'register':
            email = request.POST.get('email')
            password = request.POST.get('password')
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')

            if not User.objects.filter(username=email).exists():
                user = User.objects.create_user(
                    username=email, 
                    email=email, 
                    password=password, 
                    first_name=first_name, 
                    last_name=last_name
                )
                login(request, user)
                messages.success(request, "Hesabın başarıyla oluşturuldu!")
                return redirect('client_dashboard')
            else:
                messages.error(request, "Bu e-posta adresi zaten kayıtlı.")

    return render(request, 'accounts/registerlogin.html')