from django.shortcuts import render
from django.views import View
from django.db.models import Count, Sum, Q
from django.utils import timezone
from projects.models import Campaign, Category


class HomeView(View):
    def get(self, request):
        featured = Campaign.objects.filter(featured=True, status='active').select_related('category', 'owner')[:6]
        popular = Campaign.objects.filter(status='active').annotate(
            num_donors=Count('donations')
        ).order_by('-num_donors', '-current_amount')[:8]
        latest = Campaign.objects.filter(status='active').order_by('-created_at')[:8]
        categories = Category.objects.annotate(
            count=Count('campaigns', filter=Q(campaigns__status='active'))
        ).order_by('name')

        total_campaigns = Campaign.objects.filter(status='active').count()
        total_raised = Campaign.objects.filter(status='active').aggregate(Sum('current_amount'))['current_amount__sum'] or 0
        total_donors = Campaign.objects.filter(status='active').aggregate(
            total=Count('donations', distinct=True))['total'] or 0
        active_campaigns = Campaign.objects.filter(
            status='active', end_date__gte=timezone.now()
        ).count()

        context = {
            'featured_campaigns': featured,
            'popular_campaigns': popular,
            'latest_campaigns': latest,
            'categories': categories,
            'total_campaigns': total_campaigns,
            'total_raised': total_raised,
            'total_donors': total_donors,
            'active_campaigns': active_campaigns,
            'title': 'Home - GiveHope Crowdfunding',
        }
        return render(request, 'core/home.html', context)
