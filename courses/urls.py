from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('edit/', views.edit_profile, name='edit_profile'),
    path('<str:username>/', views.profile_detail, name='profile_detail'),
]
