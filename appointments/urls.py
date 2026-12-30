from django.urls import path
from . import views

urlpatterns = [
    # Auth URLs
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Clinic CRUD URLs
    path('', views.appointment_list, name='appointment_list'),
    path('book/', views.appointment_create, name='appointment_create'),
    path('edit/<int:id>/', views.appointment_update, name='appointment_update'),
    path('delete/<int:id>/', views.appointment_delete, name='appointment_delete'),
]
