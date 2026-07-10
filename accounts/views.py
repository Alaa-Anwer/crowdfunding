from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views import View
from django.utils.decorators import method_decorator
from .forms import UserRegistrationForm, UserLoginForm, UserProfileForm
from projects.models import Campaign
from donations.models import Donation


class RegisterView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('accounts:dashboard')
        form = UserRegistrationForm()
        return render(request, 'accounts/register.html', {'form': form, 'title': 'Create Account'})

    def post(self, request):
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = form.cleaned_data['email']
            user.email = form.cleaned_data['email']
            user.save()
            login(request, user)
            messages.success(request, f'Welcome {user.first_name}! Your account has been created.')
            return redirect('accounts:dashboard')
        return render(request, 'accounts/register.html', {'form': form, 'title': 'Create Account'})


class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('accounts:dashboard')
        form = UserLoginForm()
        return render(request, 'accounts/login.html', {'form': form, 'title': 'Sign In'})

    def post(self, request):
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                next_url = request.GET.get('next', 'accounts:dashboard')
                return redirect(next_url)
            messages.error(request, 'Invalid email or password.')
        return render(request, 'accounts/login.html', {'form': form, 'title': 'Sign In'})


class LogoutView(View):
    def get(self, request):
        logout(request)
        messages.info(request, 'You have been logged out.')
        return redirect('core:home')


@method_decorator(login_required, name='dispatch')
class DashboardView(View):
    def get(self, request):
        user = request.user
        campaigns = Campaign.objects.filter(owner=user).order_by('-created_at')
        donations_received = Donation.objects.filter(campaign__owner=user).order_by('-date')[:10]
        recent_donations = Donation.objects.filter(user=user).order_by('-date')[:10]

        total_raised = sum(c.current_amount for c in campaigns)
        total_campaigns = campaigns.count()
        active_campaigns = campaigns.filter(status='active').count()

        context = {
            'campaigns': campaigns,
            'donations_received': donations_received,
            'recent_donations': recent_donations,
            'total_raised': total_raised,
            'total_campaigns': total_campaigns,
            'active_campaigns': active_campaigns,
            'title': 'Dashboard',
        }
        return render(request, 'accounts/dashboard.html', context)


@method_decorator(login_required, name='dispatch')
class ProfileUpdateView(View):
    def get(self, request):
        form = UserProfileForm(instance=request.user)
        return render(request, 'accounts/profile.html', {'form': form, 'title': 'Edit Profile'})

    def post(self, request):
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('accounts:dashboard')
        return render(request, 'accounts/profile.html', {'form': form, 'title': 'Edit Profile'})
