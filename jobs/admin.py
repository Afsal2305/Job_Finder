from django.contrib import admin
from .models import Employer, Job, Application, Notification
from jobs.models import UserProfile,Profile

# Register your models here
admin.site.register(Employer)
admin.site.register(Job)
admin.site.register(Application)
admin.site.register(UserProfile)
admin.site.register(Profile)
admin.site.register(Notification)



