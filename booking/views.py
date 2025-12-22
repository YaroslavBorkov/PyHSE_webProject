from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Room, Booking
from datetime import date

def home(request):
    rooms = Room.objects.all()
    today = date.today()
    
    for room in rooms:
        today_booking = Booking.objects.filter(room=room, date=today).first()
        room.is_free = not today_booking
        if today_booking:
            room.booked_by = today_booking.user.username
    
    return render(request, 'home.html', {'rooms': rooms})

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('home')
    return render(request, 'register.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        
        if user:
            login(request, user)
            return redirect('home')
    
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def book(request, room_id):
    room = Room.objects.get(id=room_id)
    
    if request.method == 'POST':
        booking_date = request.POST['date']
        
        if not Booking.objects.filter(room=room, date=booking_date).exists():
            Booking.objects.create(room=room, user=request.user, date=booking_date)
            return redirect('home')
    
    return render(request, 'book.html', {'room': room})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'my.html', {'bookings': bookings})
