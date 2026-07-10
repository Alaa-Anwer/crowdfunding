from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    phone = models.CharField(max_length=20, unique=True, verbose_name=_('Egyptian Mobile'))
    bio = models.TextField(max_length=500, blank=True, verbose_name=_('Bio'))
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name=_('Avatar'))
    email_verified = models.BooleanField(default=False)

    class Meta:
        verbose_name = _('User')
        verbose_name_plural = _('Users')

    def __str__(self):
        return f"{self.get_full_name() or self.username}"

    @property
    def total_raised(self):
        from donations.models import Donation
        return Donation.objects.filter(campaign__owner=self).aggregate(models.Sum('amount'))['amount__sum'] or 0

    @property
    def total_donated(self):
        from donations.models import Donation
        return Donation.objects.filter(user=self).aggregate(models.Sum('amount'))['amount__sum'] or 0

    @property
    def campaigns_count(self):
        return self.campaigns.count()
