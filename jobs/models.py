from django.conf import settings
from django.db import models
from django.contrib.auth.models import User
from django.db import migrations



class Employer(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255, unique=True, default="Default Company")

    def __str__(self):
        return self.company_name
from django.contrib.auth.models import User  # Import the User model

class Job(models.Model):
    employer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='jobs', null=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    posted_at = models.DateTimeField(auto_now_add=True)
    # employer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='jobs')  # Add this line
    def __str__(self):
        return self.title


class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    job_seeker = models.ForeignKey(User, on_delete=models.CASCADE, related_name="applications")
    name = models.CharField(max_length=255)
    email = models.EmailField()
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)
    cover_letter = models.TextField()
    applied_at = models.DateTimeField(auto_now_add=True)

    # ✅ New field to track employer selection
    is_selected = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.job.title}"


    
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to='profile_pics/', default='default.jpg')

    def __str__(self):
        return f'{self.user.username} Profile'




class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username





from django.db import models

class Sign(models.Model):
    username = models.CharField(max_length=100)
    email = models.CharField(max_length=50)
    password1 = models.CharField(max_length=50, null=True, blank=True)
    password2 = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.username




from django.db import models
from django.contrib.auth.models import User
from .models import Job  # Assuming Job model is defined in the same app

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE, null=True, blank=True)  # ✅ add this
    message = models.TextField()
    read = models.BooleanField(default=False)  # optional but useful
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return f"Notification for {self.user.username}: {self.message}"



    
    