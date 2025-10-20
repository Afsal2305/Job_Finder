from django.http import Http404
from django.shortcuts import render, get_object_or_404, redirect

from .forms import JobForm, LoginForm, SignUpForm
from .models import*
from django.contrib.auth import login as auth_login
from django.shortcuts import get_object_or_404
from .models import Application, Job

from django.contrib.auth.decorators import user_passes_test

def admin_required(view_func):
    decorated_view_func = login_required(user_passes_test(lambda u: u.is_superuser)(view_func))
    return decorated_view_func




def job_detail(request, job_id):
    job = get_object_or_404(Job, pk=job_id)
    return render(request, 'jobs/job_detail.html', {'job': job})



def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/job_list.html', {'jobs': jobs})




from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def sign_up(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password1 = form.cleaned_data['password1']
            password2 = form.cleaned_data['password2']

            # Check if passwords match
            if password1 != password2:
                form.add_error('password2', 'Passwords do not match')
                return render(request, 'jobs/sign_up.html', {'form': form})

            # Check if username already exists
            if User.objects.filter(username=username).exists():
                form.add_error('username', 'Username is already taken')
                return render(request, 'jobs/sign_up.html', {'form': form})

            # Check if email already exists
            if User.objects.filter(email=email).exists():
                form.add_error('email', 'Email is already registered')
                return render(request, 'jobs/sign_up.html', {'form': form})

            # Create the user
            user = User.objects.create_user(username=username, email=email, password=password1)
            user.save()

            return redirect('login')
    else:
        form = SignUpForm()

    return render(request, 'jobs/sign_up.html', {'form': form})


# def sign_up(request):
#     if request.method == "POST":
#         form = SignUpForm(request.POST)
#         if form.is_valid():
#             username = form.cleaned_data['username']
#             email = form.cleaned_data['email']
#             password1 = form.cleaned_data['password1']
#             password2 = form.cleaned_data['password2']

#             if password1 != password2:
#                 form.add_error('password2', 'Passwords do not match')
#                 return render(request, 'signup.html', {'form': form})

#             # Use Django's User model to save the user
#             user = User.objects.create_user(username=username, email=email, password=password1)
#             user.save()

#             return redirect('login')
#     else:
#         form = SignUpForm()

#     return render(request, 'jobs/sign_up.html', {'form': form})



from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if not user.is_active:  # ✅ check if admin removed user
                messages.error(request, 'Your account was removed by admin. You cannot log in.')
                return render(request, 'jobs/login.html')
            
            auth_login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password. Please try again.')
    
    return render(request, 'jobs/login.html')



from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)  # Log the user out
    return redirect('login')  # Redirect to login page or any other page like 'home'




from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Application, Job , Notification

@login_required(login_url='/login/')
def profile(request):
    # Fetch applications for the current user (as a job seeker)
    applications = Application.objects.filter(job_seeker=request.user)

    # Fetch jobs posted by the current user (as an employer)
    posted_jobs = Job.objects.filter(employer=request.user)

    # Fetch notifications for the current user (as a job seeker)
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')

    # Pass the applications, posted jobs, and notifications to the template
    return render(request, 'jobs/profile.html', {
        'user_applications': applications,
        'posted_jobs': posted_jobs,
        'notifications': notifications,
    })

@login_required
def clear_notifications(request):
    # Delete all notifications for the logged-in user
    Notification.objects.filter(user=request.user).delete()

    # Redirect back to the profile page after clearing notifications
    return redirect('profile')


def add_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()
            return redirect('job_list')
    else:
        form = JobForm()
    return render(request, 'jobs/add_job.html', {'form': form})



from django.shortcuts import get_object_or_404, redirect, render
from .models import Application, Job

from django.shortcuts import get_object_or_404, redirect, render
from .models import Application, Job, Notification
from django.contrib.auth.decorators import login_required

@login_required
@login_required
def apply_for_job(request, job_id):
    job = get_object_or_404(Job, pk=job_id)
    submitted = False

    if request.method == 'POST':
        resume_file = request.FILES.get('resume', None)
        
        application, created = Application.objects.get_or_create(
            job=job,
            job_seeker=request.user,
            defaults={
                'name': request.POST.get('name'),
                'email': request.POST.get('email'),
                'cover_letter': request.POST.get('cover_letter'),
            }
        )

        if created and resume_file:
            application.resume = resume_file
            application.save()
        elif not created:
            application.name = request.POST.get('name')
            application.email = request.POST.get('email')
            application.cover_letter = request.POST.get('cover_letter')
            if resume_file:
                application.resume = resume_file
            application.save()

        # 🔔 Notify Employer
        Notification.objects.create(
            user=job.employer,
            job=job,
            message=f"{request.user.username} applied for your job: {job.title}",
            read=False
        )

        # 🔔 Notify Job Seeker (confirmation only)
        # Notification.objects.create(
        #     user=request.user,
        #     job=job,
        #     message=f"Your application for '{job.title}' has been Shortlisted. we will contact you through email.",
        #     read=False
        # )

        submitted = True

    return render(request, 'jobs/apply_for_job.html', {
        'job': job,
        'submitted': submitted
    })


def delete_application(request, application_id):
    application = get_object_or_404(Application, id=application_id, job_seeker=request.user)
    if request.method == 'POST':
        application.delete()
        return redirect('profile')
    return redirect('profile')


# def delete_job(request, job_id):
#     job = get_object_or_404(Job, pk=job_id, employer=request.user)
    
#     if request.method == 'POST':
#         job.delete()
#         return redirect('profile')  # Redirect to profile or job list
    
#     return render(request, 'jobs/delete_job_confirm.html', {'job': job})
@login_required
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, employer=request.user)

    if request.method == "POST":
        job.delete()
        return redirect("profile")  # after deletion go back to profile

    # If GET → show confirmation page
    return render(request, "delete_job_confirmation.html", {"job": job})

def jobs_list(request):
    jobs = Job.objects.filter(employer=request.user)
    return render(request, 'jobs/jobs_list.html', {'jobs': jobs})
    
    
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, employer=request.user)
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('job_list')
    else:
        form = JobForm(instance=job)
    return render(request, 'jobs/edit_job.html', {'form': form})

# def delete_job(request, job_id):
#     job = get_object_or_404(Job, id=job_id, employer=request.user)
#     if request.method == 'POST':
#         job.delete()
#         return redirect('job_list')
#     return render(request, 'jobs/delete_job.html', {'job': job})


def edit_jobs(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('jobs_list')
    else:
        form = JobForm(instance=job)

    return render(request, 'jobs/edit_jobs.html', {'form': form})  


@login_required
def applicant_list(request, job_id):
    job = get_object_or_404(Job, pk=job_id, employer=request.user)  # ✅ Ensure employer owns the job
    applications = Application.objects.filter(job=job)
    return render(request, 'jobs/applicant_list.html', {'applications': applications, 'job': job})




def home(request):
    
 return render(request, 'jobs/home.html')



from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from .models import Job, User
from django.contrib.auth.decorators import login_required

@admin_required
def show_jobs(request):
    jobs = Job.objects.all()
    users = User.objects.all()
    applications = Application.objects.all()
    notifications = Notification.objects.all()
    return render(request, 'jobs/show_jobs.html', {
        'jobs': jobs,
        'users': users,
        'applications': applications,
        'notifications': notifications
    })
 # Updated template name

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Job

@csrf_exempt
def remove_job_from_list(request, job_id):
    if request.method == 'POST':
        try:
            job = Job.objects.get(id=job_id)
            job.delete()
            return JsonResponse({'status': 'success'}, status=200)
        except Job.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Job not found'}, status=404)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'}, status=400)

        
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

# Admin Login View
def admin_login(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                if user.is_superuser:  # Ensure only superusers can log in
                    login(request, user)
                    return redirect('show_jobs')  # Redirect to the admin dashboard
                else:
                    return render(request, 'jobs/admin_login.html', {
                        'form': form,
                        'error': 'You do not have admin privileges.'
                    })
        else:
            return render(request, 'jobs/admin_login.html', {
                'form': form,
                'error': 'Invalid username or password.'
            })

    return render(request, 'jobs/admin_login.html', {'form': form})





from django.views.decorators.http import require_POST

@require_POST
def admin_logout(request):
    logout(request)
    return redirect('admin_login')
 # Redirect to the job list page

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth.models import User

@csrf_exempt
def remove_user(request, user_id):
    if request.method == 'POST':
        try:
            user = User.objects.get(id=user_id)
            user.delete()   # ✅ permanently delete
            return JsonResponse({'status': 'success'}, status=200)
        except User.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'User not found'}, status=404)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)


@admin_required
def admin_job(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/admin_job.html', {'jobs': jobs})

@admin_required
def admin_user(request):
    users = User.objects.all()
    jobs = Job.objects.all()
    return render(request, 'jobs/admin_user.html', {'users': users, 'jobs': jobs})

from django.shortcuts import render, get_object_or_404, redirect
from .models import Job, Application, Notification
from django.contrib import messages

from django.http import JsonResponse

from django.http import JsonResponse
# def select_applicants(request, job_id):
#     if request.method == "POST":
#         selected_ids = request.POST.getlist("selected_applicants")
        
#         for app_id in selected_ids:
#             try:
#                 application = Application.objects.get(id=app_id, job_id=job_id)
#                 application.is_selected = True
#                 application.save()

#                 # 🔔 Notify the selected job seeker
#                 Notification.objects.create(
#                     user=application.job_seeker,
#                     job=application.job,
#                     message=f"You are Shortlisted for {application.job.title}. We will contact you through email.",
#                     read=False
#                 )
#             except Application.DoesNotExist:
#                 continue

#         return JsonResponse({"status": "success"})
    
#     return JsonResponse({"status": "error"}, status=400)
def select_applicants(request, job_id):
    if request.method == "POST":
        selected_ids = request.POST.getlist("selected_applicants")
        updated_ids = []

        for app_id in selected_ids:
            try:
                application = Application.objects.get(id=app_id, job_id=job_id)
                application.is_selected = True
                application.save()
                updated_ids.append(application.id)  # ✅ Track updated apps

                # 🔔 Notify the selected job seeker
                Notification.objects.create(
                    user=application.job_seeker,
                    job=application.job,
                    message=f"You are Shortlisted for {application.job.title}. We will contact you through email.",
                    read=False
                )
            except Application.DoesNotExist:
                continue

        return JsonResponse({
            "status": "success",
            "selected_ids": updated_ids  # ✅ send selected IDs to frontend
        })
    
    return JsonResponse({"status": "error"}, status=400)

# from django.http import JsonResponse

# def select_applicants(request, job_id):
#     if request.method == "POST":
#         selected_ids = request.POST.getlist("selected_applicants")
#         updated_ids = []

#         for app_id in selected_ids:
#             try:
#                 application = Application.objects.get(id=app_id, job_id=job_id)
#                 application.is_selected = True
#                 application.save()
#                 updated_ids.append(int(app_id))  # keep track of updated ones
#             except Application.DoesNotExist:
#                 continue

#         return JsonResponse({
#             "status": "success",
#             "selected_ids": updated_ids  # ✅ send selected IDs back
#         })

#     return JsonResponse({"status": "error"}, status=400)
