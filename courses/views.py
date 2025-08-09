from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import SignUpForm, StudentProfileForm, InstructorProfileForm
from .models import StudentProfile, InstructorProfile
from django.contrib import messages

def home(request):
    if request.user.is_authenticated:
        return redirect('courses:profile_detail', username=request.user.username)
    return render(request, 'courses/home.html')

def signup(request):
    if request.user.is_authenticated:
        return redirect('courses:profile_detail', username=request.user.username)

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            # Create new user
            user = form.save()
            role = form.cleaned_data.get('role')

            # Create profile based on role
            if role == 'student':
                StudentProfile.objects.get_or_create(user=user)
            elif role == 'instructor':
                InstructorProfile.objects.get_or_create(user=user)

            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect('courses:profile_detail', username=user.username)
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = SignUpForm()

    return render(request, 'registration/signup.html', {'form': form})

@login_required
def profile_detail(request, username):
    user_obj = get_object_or_404(User, username=username)
    context = {'user_obj': user_obj}
    if hasattr(user_obj, 'studentprofile'):
        context['progresses'] = user_obj.studentprofile.progresses.all()
    return render(request, 'courses/profile_detail.html', context)

@login_required
def edit_profile(request):
    user = request.user
    if hasattr(user, 'studentprofile'):
        profile = user.studentprofile
        ProfileForm = StudentProfileForm
    else:
        profile = user.instructorprofile
        ProfileForm = InstructorProfileForm

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('courses:profile_detail', username=user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'courses/edit_profile.html', {'form': form})
