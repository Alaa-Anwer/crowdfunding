from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views import View
from django.utils.decorators import method_decorator
from django.utils import timezone
from projects.models import Campaign
from .forms import DonationForm


@method_decorator(login_required, name='dispatch')
class MakeDonationView(View):
    def post(self, request, slug):
        campaign = get_object_or_404(Campaign, slug=slug)
        if campaign.owner == request.user:
            messages.error(request, 'You cannot donate to your own campaign.')
            return redirect('projects:campaign_detail', slug=slug)
        if campaign.status != 'active' or (campaign.end_date and campaign.end_date < timezone.now()):
            messages.error(request, 'This campaign is no longer accepting donations.')
            return redirect('projects:campaign_detail', slug=slug)

        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.user = request.user
            donation.campaign = campaign
            donation.save()
            messages.success(request, f'Thank you! Your donation of ${donation.amount} has been processed.')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, error)
        return redirect('projects:campaign_detail', slug=slug)
