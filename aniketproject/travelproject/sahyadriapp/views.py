from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
import json
from .models import Tour, Trek, Booking
from .forms import BookingForm
from .forms import CustomUserCreationForm, CustomAuthenticationForm
from .models import CustomUser

# Simple function-based views (easier to implement)
def index(request):
    return render(request, 'index.html')

def navbar(request):
    return render(request, 'navbar.html')

def aboutus(request):
    return render (request,'aboutus.html')

def tours(request):
    all_tours = Tour.objects.all()
    return render(request, 'tours.html', {'tours': all_tours})

def treks(request):
    all_treks = Trek.objects.all() 
    return render(request, 'treks.html', {'treks': all_treks})

def blog(request):
    return render (request,'blog.html')

def contact(request):
    return render (request,'contact.html')

def book_tour(request, tour_id):
    # Your booking logic here
    tour = get_object_or_404(Tour, id=tour_id)
    
# registration karnya sathi 
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Auto login after registration
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to Sahyadri Tours!')
            return redirect('index')
        else:
            # Pass form errors to template
            return render(request, 'register.html', {'form': form})
    else:
        # GET request - show empty form
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})


# login karnyasathi
def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            # Check if username is email
            if '@' in username:
                try:
                    user = CustomUser.objects.get(email=username)
                    username = user.username
                except CustomUser.DoesNotExist:
                    messages.error(request, 'Invalid email or password.')
                    return render(request, 'login.html', {'form': form})
            
            user = authenticate(username=username, password=password)
            
            if user is not None:
                if user.is_active:
                    login(request, user)
                    messages.success(request, f'Welcome back, {user.first_name}!')
                    
                    # Redirect to next page if exists
                    next_url = request.GET.get('next', 'index')
                    return redirect(next_url)
                else:
                    messages.error(request, 'Your account is inactive.')
            else:
                messages.error(request, 'Invalid username/email or password.')
        else:
            messages.error(request, 'Invalid username/email or password.')
    else:
        # GET request - show empty form
        form = CustomAuthenticationForm()
    
    return render(request, 'login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')

@login_required
def profile(request):
    user = request.user
    return render(request, 'profile.html', {'user': user})

def index(request):
    return render(request, 'index.html')

# API views for AJAX validation
def check_username(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('username', '')
        exists = CustomUser.objects.filter(username=username).exists()
        return JsonResponse({'exists': exists, 'valid': not exists})

def check_email(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        email = data.get('email', '')
        exists = CustomUser.objects.filter(email=email).exists()
        return JsonResponse({'exists': exists, 'valid': not exists})

def check_mobile(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        mobile_no = data.get('mobile_no', '')
        exists = CustomUser.objects.filter(mobile_no=mobile_no).exists()
        valid = len(mobile_no) == 10 and mobile_no.isdigit()
        return JsonResponse({'exists': exists, 'valid': valid and not exists})
    
# ===============================-==================================================0==========================




# Booking sathi 
@login_required
def book_tour(request, tour_id):
    tour = get_object_or_404(Tour, id=tour_id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.tour = tour
            booking.total_price = tour.price * booking.number_of_people
            booking.status = 'Confirmed'
            booking.save()
            
            messages.success(request, f'Your booking for {tour.name} is confirmed!')
            return redirect('booking_confirmation', booking_id=booking.id)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BookingForm()
    
    return render(request, 'book_tour.html', {
        'tour': tour,
        'form': form
    })

@login_required
def book_trek(request, trek_id):
    trek = get_object_or_404(Trek, id=trek_id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.trek = trek
            booking.total_price = trek.price * booking.number_of_people
            booking.status = 'Confirmed'
            booking.save()
            
            messages.success(request, f'Your booking for {trek.name} is confirmed!')
            return redirect('booking_confirmation', booking_id=booking.id)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BookingForm()
    
    return render(request, 'book_trek.html', {
        'trek': trek,
        'form': form
    })

@login_required
def booking_confirmation(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    return render(request, 'booking_confirmation.html', {'booking': booking})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    return render(request, 'my_bookings.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if request.method == 'POST':
        booking.status = 'Cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully!')
        return redirect('my_bookings')
    return render(request, 'cancel_booking.html', {'booking': booking})

@login_required
def profile(request):
    user = request.user
    
    # Calculate statistics
    total_bookings = user.booking_set.count()
    confirmed_bookings = user.booking_set.filter(status='Confirmed').count()
    pending_bookings = user.booking_set.filter(status='Pending').count()
    
    # Calculate total spent
    total_spent = 0
    for booking in user.booking_set.all():
        if booking.total_price:
            total_spent += booking.total_price
    
    context = {
        'user': user,
        'total_bookings': total_bookings,
        'confirmed_bookings': confirmed_bookings,
        'pending_bookings': pending_bookings,
        'total_spent': total_spent,
    }
    
    if request.method == 'POST':
        # Update user profile
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.mobile_no = request.POST.get('mobile_no', user.mobile_no)
        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    return render(request, 'profile.html', context)

# Profile sathi 

@login_required
def profile(request):
    if request.method == 'POST':
        # Handle profile update
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.mobile_no = request.POST.get('mobile_no', user.mobile_no)
        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    # GET request - show profile
    user = request.user
    
    # Calculate booking statistics
    bookings = user.booking_set.all()
    total_bookings = bookings.count()
    confirmed_bookings = bookings.filter(status='Confirmed').count()
    pending_bookings = bookings.filter(status='Pending').count()
    
    # Calculate total spent
    total_spent = sum(booking.total_price for booking in bookings if booking.total_price)
    
    context = {
        'user': user,
        'total_bookings': total_bookings,
        'confirmed_bookings': confirmed_bookings,
        'pending_bookings': pending_bookings,
        'total_spent': total_spent,
    }
    
    return render(request, 'profile.html', context)