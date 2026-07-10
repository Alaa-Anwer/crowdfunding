from django.db import models
from django.conf import settings
from django.db.models import F
from django.utils.translation import gettext_lazy as _
from projects.models import Campaign


class Donation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='donations', verbose_name=_('User'))
    campaign = models.ForeignKey('projects.Campaign', on_delete=models.CASCADE, related_name='donations', verbose_name=_('Campaign'))
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name=_('Amount'))
    date = models.DateTimeField(auto_now_add=True, verbose_name=_('Date'))
    anonymous = models.BooleanField(default=False, verbose_name=_('Anonymous'))

    class Meta:
        verbose_name = _('Donation')
        verbose_name_plural = _('Donations')
        ordering = ('-date',)

    def __str__(self):
        return f"{self.user.first_name} donated {self.amount} to {self.campaign.title}"

    def save(self, *args, **kwargs):
        if not self.pk:
            Campaign.objects.filter(pk=self.campaign_id).update(current_amount=F('current_amount') + self.amount)
        super().save(*args, **kwargs)
