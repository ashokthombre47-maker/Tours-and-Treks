from django.urls import path
from . import views
from django.contrib.auth.decorators import login_required

urlpatterns = [
  path('', views.index, name='index'),
  path('navbar', views.navbar, name='navbar'), 
  path('aboutus/', views.aboutus, name='aboutus'), 
  path('tours/', views.tours, name='tours'),
  path('treks/', views.treks, name='treks'), 
  path('blog/', views.blog, name='blog'), 
  path('contact/', views.contact, name='contact'), 
  path('register/', views.register, name='register'), 

  # ret
  path('profile/', login_required(views.profile), name='profile'),
    
  # Authentication URLs
  path('register/', views.register, name='register'),
  path('login/', views.login_view, name='login'),
  path('logout/', views.logout_view, name='logout'),
    
    # Profile URL
  path('profile/', views.profile, name='profile'),
    
    # Home URL
  path('', views.index, name='index'),
    
    # API URLs for AJAX validation
  path('api/check-username/', views.check_username, name='check_username'),
  path('api/check-email/', views.check_email, name='check_email'),
  path('api/check-mobile/', views.check_mobile, name='check_mobile'),

    # Authentication URLs
  path('register/', views.register, name='register'),
  path('login/', views.login_view, name='login'),
  path('logout/', views.logout_view, name='logout'),
    
    # Profile URL
  path('profile/', views.profile, name='profile'),
    
    
    
    # API URLs for AJAX validation
  path('api/check-username/', views.check_username, name='check_username'),
  path('api/check-email/', views.check_email, name='check_email'),
  path('api/check-mobile/', views.check_mobile, name='check_mobile'),

    # ADD THESE NEW URLS:
  path('tours/<int:tour_id>/book/', views.book_tour, name='book_tour'),
  path('treks/<int:trek_id>/book/', views.book_trek, name='book_trek'),
  path('booking/confirmation/<int:booking_id>/', views.booking_confirmation, name='booking_confirmation'),
  path('my-bookings/', views.my_bookings, name='my_bookings'),
  path('booking/cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

  # booking urls
  # path('treks/<int:trek_id>/book/', views.book_trek, name='book_trek'),
  # path('tours/<int:tour_id>/book/', views.book_tour, name='book_tour'),
]

