from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from django.conf import settings
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name=_('Name'))
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    icon = models.CharField(max_length=50, default='bi-heart', verbose_name=_('Icon Class'))
    description = models.TextField(max_length=300, blank=True, verbose_name=_('Description'))

    class Meta:
        verbose_name = _('Category')
        verbose_name_plural = _('Categories')
        ordering = ('name',)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    @property
    def campaigns_count(self):
        return self.campaigns.filter(status='active').count()


class Campaign(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'draft', _('Draft')
        ACTIVE = 'active', _('Active')
        COMPLETED = 'completed', _('Completed')
        EXPIRED = 'expired', _('Expired')

    title = models.CharField(max_length=200, verbose_name=_('Title'))
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='campaigns', verbose_name=_('Category'))
    cover_image = models.ImageField(upload_to='campaigns/', verbose_name=_('Cover Image'))
    short_description = models.CharField(max_length=300, verbose_name=_('Short Description'))
    full_description = models.TextField(verbose_name=_('Full Description'))
    target_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name=_('Target Amount'))
    current_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name=_('Current Amount'))
    start_date = models.DateTimeField(default=timezone.now, verbose_name=_('Start Date'))
    end_date = models.DateTimeField(verbose_name=_('End Date'))
    location = models.CharField(max_length=200, blank=True, verbose_name=_('Location'))
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='campaigns', verbose_name=_('Owner'))
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT, verbose_name=_('Status'))
    featured = models.BooleanField(default=False, verbose_name=_('Featured'))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Campaign')
        verbose_name_plural = _('Campaigns')
        ordering = ('-created_at',)

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)
            slug = base
            counter = 1
            while Campaign.objects.filter(slug=slug).exists():
                slug = f"{base}-{counter}"
                counter += 1
            self.slug = slug
        if self.end_date and self.end_date < timezone.now() and self.status == 'active':
            self.status = self.Status.EXPIRED
        if self.current_amount >= self.target_amount and self.status == 'active':
            self.status = self.Status.COMPLETED
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    @property
    def progress_percent(self):
        if self.target_amount > 0:
            return min(int((self.current_amount / self.target_amount) * 100), 100)
        return 0

    @property
    def remaining_amount(self):
        remaining = self.target_amount - self.current_amount
        return max(remaining, 0)

    @property
    def days_remaining(self):
        if self.end_date and self.end_date > timezone.now():
            delta = self.end_date - timezone.now()
            return delta.days
        return 0

    @property
    def is_active(self):
        return self.status == 'active' and self.end_date and self.end_date > timezone.now() and self.current_amount < self.target_amount

    @property
    def donor_count(self):
        return self.donations.values('user').distinct().count()

    @property
    def total_donors(self):
        return self.donations.count()


class CampaignImage(models.Model):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='additional_images', verbose_name=_('Campaign'))
    image = models.ImageField(upload_to='campaigns/gallery/', verbose_name=_('Image'))
    caption = models.CharField(max_length=200, blank=True, verbose_name=_('Caption'))

    class Meta:
        verbose_name = _('Campaign Image')
        verbose_name_plural = _('Campaign Images')

    def __str__(self):
        return f"Image for {self.campaign.title}"


class Comment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments', verbose_name=_('User'))
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='comments', verbose_name=_('Campaign'))
    text = models.TextField(max_length=1000, verbose_name=_('Comment'))
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Comment')
        verbose_name_plural = _('Comments')
        ordering = ('-created_at',)

    def __str__(self):
        return f"Comment by {self.user.first_name} on {self.campaign.title}"


class Bookmark(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookmarks')
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='bookmarks')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'campaign')
        verbose_name = _('Bookmark')
        verbose_name_plural = _('Bookmarks')

    def __str__(self):
        return f"{self.user.first_name} bookmarked {self.campaign.title}"
