# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.home, name='home'),
#     path('job_list', views.job_list, name='job_list'),
#     path('job/<int:job_id>/', views.job_detail, name='job_detail'),
#     path('signup/', views.sign_up, name='sign_up'),
#     path('profile/', views.profile, name='profile'),
#     path('add-job/', views.add_job, name='add_job'),
#     path('login/', views.login_view, name='login'),
#     path('apply/<int:job_id>/', views.apply_for_job, name='apply_for_job'),
#     path('delete_application/<int:application_id>/', views.delete_application, name='delete_application'),
#     path('delete_job/<int:job_id>/', views.delete_job, name='delete_job'),
#     path('jobs-list/', views.jobs_list, name='jobs_list'),  # Add this line
#     path('edit-job/<int:job_id>/', views.edit_jobs, name='edit_job'),
#      path('applicants/<int:job_id>/', views.applicant_list, name='applicant_list'),
#     path('select_applicants/<int:job_id>/', views.select_applicants, name='select_applicants'),
#     path('clear_notifications/', views.clear_notifications, name='clear_notifications'),
#     path('delete_application/<int:application_id>/', views.delete_application, name='delete_application'),

#     path('logout/',views.logout_view, name='logout'),

#     path('jobs/', views.show_jobs, name='show_jobs'),
# # Mapping to show_jobs view

#     # URL to remove a specific job from the list (only for authenticated users)



#     path('jobs/remove/<int:job_id>/', views.remove_job_from_list, name='remove_job_from_list'),



#     # URL for the admin login page
#     path('log_in/', views.admin_login, name='admin_login'),  # Mapping to admin_login view

#     # URL to log out the admin user
#     path('log_out/', views.admin_logout, name='admin_logout'),  
#     path('user/remove/<int:user_id>/', views.remove_user, name='remove_user'),
#     path('admin_job',views.admin_job,name='admin_job'),
#     path('admin_user',views.admin_user,name='admin_user')
 
# ]# Mapping to remove_user view


from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('job_list/', views.job_list, name='job_list'),
    path('job/<int:job_id>/', views.job_detail, name='job_detail'),
    path('signup/', views.sign_up, name='sign_up'),
    path('profile/', views.profile, name='profile'),
    path('add-job/', views.add_job, name='add_job'),
    path('login/', views.login_view, name='login'),
    path('apply/<int:job_id>/', views.apply_for_job, name='apply_for_job'),
    path('delete_application/<int:application_id>/', views.delete_application, name='delete_application'),
    path('edit-job/<int:job_id>/', views.edit_jobs, name='edit_job'),
    path('applicants/<int:job_id>/', views.applicant_list, name='applicant_list'),
    path('select_applicants/<int:job_id>/', views.select_applicants, name='select_applicants'),
    path('clear_notifications/', views.clear_notifications, name='clear_notifications'),
    path('logout/', views.logout_view, name='logout'),

    # Jobs display and removal
    path('jobs/', views.show_jobs, name='show_jobs'),
    path('jobs/remove/<int:job_id>/', views.remove_job_from_list, name='remove_job_from_list'),

    # Admin login/logout
    path('log_in/', views.admin_login, name='admin_login'),
    path('log_out/', views.admin_logout, name='admin_logout'),

    # Admin user management
    path('user/remove/<int:user_id>/', views.remove_user, name='remove_user'),
    path('admin_job/', views.admin_job, name='admin_job'),
    path('admin_user/', views.admin_user, name='admin_user'),

    # Extra job listing
    path('jobs-list/', views.jobs_list, name='jobs_list'),
]
