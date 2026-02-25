from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

class CustomUser(AbstractUser):
    # Additional fields for user registration
    mobile_no = models.CharField(
        max_length=15, 
        blank=True, 
        null=True,
        verbose_name='Mobile Number'
    )
    
    # Add default value for address field
    address = models.TextField(
        max_length=500, 
        verbose_name='Address',
        blank=True,  # Add this
        default=''   # Add default value
    )
    
    # Profile picture (optional)
    # profile_picture = models.ImageField(
    #     upload_to='profile_pics/',
    #     null=True,
    #     blank=True,
    #     verbose_name='Profile Picture'
    # )
    
    # Date of birth (optional)
    # date_of_birth = models.DateField(null=True, blank=True, verbose_name='Date of Birth')
    
    # Emergency contact
    emergency_contact = models.CharField(
        max_length=10,
        validators=[RegexValidator(r'^\d{10}$', 'Enter a valid 10-digit mobile number.')],
        null=True,
        blank=True,
        verbose_name='Emergency Contact'
    )
    
    # User preferences for notifications
    email_notifications = models.BooleanField(default=True, verbose_name='Email Notifications')
    sms_notifications = models.BooleanField(default=True, verbose_name='SMS Notifications')
    
    # Account verification
    email_verified = models.BooleanField(default=False, verbose_name='Email Verified')
    mobile_verified = models.BooleanField(default=False, verbose_name='Mobile Verified')
    
    # Account status
    is_active = models.BooleanField(default=True, verbose_name='Active')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Updated At')
    
    # Add related_name to avoid clashes
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='customuser_set',
        related_query_name='user'
    )
    
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='customuser_set',
        related_query_name='user'
    )
    
    def __str__(self):
        return f"{self.username} - {self.email}"
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-date_joined']
        swappable = 'AUTH_USER_MODEL'


# ============================----------------------------

class Tour(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in days")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    date = models.DateField()
    available_seats = models.IntegerField()
    image = models.ImageField(upload_to='tours/', blank=True, null=True)
    
    def __str__(self):
        return self.name

class Trek(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    difficulty = models.CharField(max_length=50, choices=[
        ('Easy', 'Easy'),
        ('Moderate', 'Moderate'),
        ('Difficult', 'Difficult'),
    ])
    duration = models.IntegerField(help_text="Duration in days")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    date = models.DateField()
    max_participants = models.IntegerField()
    image = models.ImageField(upload_to='treks/', blank=True, null=True)
    
    def __str__(self):
        return self.name

class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
        ('Completed', 'Completed'),
    ]
    
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    tour = models.ForeignKey(Tour, on_delete=models.SET_NULL, null=True, blank=True)
    trek = models.ForeignKey(Trek, on_delete=models.SET_NULL, null=True, blank=True)
    booking_date = models.DateTimeField(auto_now_add=True)
    booking_for_date = models.DateField()
    number_of_people = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    special_requirements = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    payment_status = models.BooleanField(default=False)
    
    def __str__(self):
        if self.tour:
            return f"{self.user.email} - {self.tour.name}"
        elif self.trek:
            return f"{self.user.email} - {self.trek.name}"
        else:
            return f"{self.user.email} - Booking #{self.id}"