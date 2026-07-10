from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views import View
from django.utils.decorators import method_decorator
from django.db.models import Q, Count, Sum
from django.utils import timezone
from .models import Campaign, Category, Comment, Bookmark
from .forms import CampaignForm, CommentForm, CampaignSearchForm
from donations.forms import DonationForm


class CampaignListView(View):
    def get(self, request):
        form = CampaignSearchForm(request.GET)
        campaigns = Campaign.objects.filter(status='active').select_related('category', 'owner')

        if form.is_valid():
            query = form.cleaned_data.get('query', '')
            category = form.cleaned_data.get('category')
            status = form.cleaned_data.get('status')
            sort = form.cleaned_data.get('sort')

            if query:
                campaigns = campaigns.filter(
                    Q(title__icontains=query) |
                    Q(short_description__icontains=query) |
                    Q(full_description__icontains=query) |
                    Q(location__icontains=query) |
                    Q(owner__first_name__icontains=query) |
                    Q(owner__last_name__icontains=query)
                )
            if category:
                campaigns = campaigns.filter(category=category)
            if status:
                campaigns = campaigns.filter(status=status)

            if sort == 'oldest':
                campaigns = campaigns.order_by('created_at')
            elif sort == 'most_funded':
                campaigns = campaigns.order_by('-current_amount')
            elif sort == 'least_funded':
                campaigns = campaigns.order_by('current_amount')
            elif sort == 'ending_soon':
                campaigns = campaigns.filter(end_date__gte=timezone.now()).order_by('end_date')
            else:
                campaigns = campaigns.order_by('-created_at')
        else:
            campaigns = campaigns.order_by('-created_at')

        categories = Category.objects.annotate(count=Count('campaigns', filter=Q(campaigns__status='active')))

        context = {
            'campaigns': campaigns,
            'form': form,
            'categories': categories,
            'title': 'Explore Campaigns',
        }
        return render(request, 'projects/campaign_list.html', context)


class CampaignDetailView(View):
    def get(self, request, slug):
        campaign = get_object_or_404(Campaign.objects.select_related('category', 'owner'), slug=slug)
        donations = campaign.donations.select_related('user').order_by('-date')[:10]
        top_donors = campaign.donations.values('user__first_name', 'user__last_name', 'user__email').annotate(
            total=Sum('amount')).order_by('-total')[:5]
        comments = campaign.comments.select_related('user').order_by('-created_at')
        related = Campaign.objects.filter(category=campaign.category, status='active').exclude(id=campaign.id)[:4]
        gallery = campaign.additional_images.all()

        is_bookmarked = False
        if request.user.is_authenticated:
            is_bookmarked = Bookmark.objects.filter(user=request.user, campaign=campaign).exists()

        donation_form = DonationForm()
        comment_form = CommentForm()

        context = {
            'campaign': campaign,
            'donations': donations,
            'top_donors': top_donors,
            'comments': comments,
            'related_campaigns': related,
            'gallery': gallery,
            'donation_form': donation_form,
            'comment_form': comment_form,
            'is_bookmarked': is_bookmarked,
            'title': campaign.title,
        }
        return render(request, 'projects/campaign_detail.html', context)


@method_decorator(login_required, name='dispatch')
class CampaignCreateView(View):
    def get(self, request):
        form = CampaignForm()
        return render(request, 'projects/campaign_form.html', {'form': form, 'title': 'Start a Campaign', 'action': 'Create'})

    def post(self, request):
        form = CampaignForm(request.POST, request.FILES)
        if form.is_valid():
            campaign = form.save(commit=False)
            campaign.owner = request.user
            campaign.save()
            messages.success(request, 'Campaign created successfully!')
            return redirect('projects:campaign_detail', slug=campaign.slug)
        return render(request, 'projects/campaign_form.html', {'form': form, 'title': 'Start a Campaign', 'action': 'Create'})


@method_decorator(login_required, name='dispatch')
class CampaignUpdateView(View):
    def get(self, request, slug):
        campaign = get_object_or_404(Campaign, slug=slug)
        if campaign.owner != request.user:
            messages.error(request, 'You do not have permission to edit this campaign.')
            return redirect('projects:campaign_detail', slug=slug)
        form = CampaignForm(instance=campaign)
        return render(request, 'projects/campaign_form.html', {'form': form, 'campaign': campaign, 'title': 'Edit Campaign', 'action': 'Update'})

    def post(self, request, slug):
        campaign = get_object_or_404(Campaign, slug=slug)
        if campaign.owner != request.user:
            messages.error(request, 'You do not have permission to edit this campaign.')
            return redirect('projects:campaign_detail', slug=slug)
        form = CampaignForm(request.POST, request.FILES, instance=campaign)
        if form.is_valid():
            form.save()
            messages.success(request, 'Campaign updated successfully!')
            return redirect('projects:campaign_detail', slug=campaign.slug)
        return render(request, 'projects/campaign_form.html', {'form': form, 'campaign': campaign, 'title': 'Edit Campaign', 'action': 'Update'})


@method_decorator(login_required, name='dispatch')
class CampaignDeleteView(View):
    def post(self, request, slug):
        campaign = get_object_or_404(Campaign, slug=slug)
        if campaign.owner != request.user:
            messages.error(request, 'You do not have permission to delete this campaign.')
            return redirect('projects:campaign_detail', slug=slug)
        campaign.delete()
        messages.success(request, 'Campaign has been deleted.')
        return redirect('accounts:dashboard')


@method_decorator(login_required, name='dispatch')
class AddCommentView(View):
    def post(self, request, slug):
        campaign = get_object_or_404(Campaign, slug=slug)
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.campaign = campaign
            comment.save()
            messages.success(request, 'Comment added!')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
        return redirect('projects:campaign_detail', slug=slug)


@method_decorator(login_required, name='dispatch')
class ToggleBookmarkView(View):
    def get(self, request, slug):
        campaign = get_object_or_404(Campaign, slug=slug)
        bookmark, created = Bookmark.objects.get_or_create(user=request.user, campaign=campaign)
        if not created:
            bookmark.delete()
            messages.info(request, 'Bookmark removed.')
        else:
            messages.success(request, 'Campaign bookmarked!')
        return redirect('projects:campaign_detail', slug=slug)


class CategoryDetailView(View):
    def get(self, request, slug):
        category = get_object_or_404(Category, slug=slug)
        campaigns = Campaign.objects.filter(category=category, status='active').order_by('-created_at')
        context = {
            'category': category,
            'campaigns': campaigns,
            'title': category.name,
        }
        return render(request, 'projects/category_detail.html', context)
