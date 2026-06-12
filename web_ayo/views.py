from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Hotel

def homepage_view(request):
    query = request.GET.get('q', '').strip().lower()
    
    all_hotels = list(Hotel.objects.all())
    
    if query:
        hotels = [h for h in all_hotels if query in h.name.lower()]
        hotel_murah = [h for h in hotels if h.price < 250000]
        
    else:
        hotels = all_hotels
        hotel_murah = [h for h in all_hotels if h.price < 250000]

    context = {
        'hotels': hotels,
        'hotels_promo': hotel_murah,
        'query': request.GET.get('q', ''),
    }
    return render(request, 'homepage.html', context)

# Detail hotel
def detail_view(request, id):
    hotel_pilihan = get_object_or_404(Hotel, pk=id) 
    return render(request, 'halaman-detail.html', {'hotel': hotel_pilihan})

# Register
def register_view(request):
    if request.method == 'POST':
        
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username sudah dipakai!')
            return redirect('register')
        
    
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, 'Akun berhasil dibuat! Silakan login.')
        return redirect('login')

    return render(request, 'register.html')

# Login
def login_view(request):
    if request.method == 'POST':
        
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('homepage')
        else:
            messages.error(request, 'Username atau password salah!')
            return redirect('login')

    return render(request, 'login.html')

# Logout
def logout_view(request):
    logout(request)
    return redirect('login')