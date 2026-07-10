from django import forms
from django.core.validators import MinValueValidator
from .models import Campaign, CampaignImage, Category, Comment
from django.utils import timezone
from django.forms import modelformset_factory


class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = ('title', 'category', 'cover_image', 'short_description', 'full_description',
                  'target_amount', 'start_date', 'end_date', 'location', 'status')
        widgets = {
            'start_date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'end_date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'short_description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'full_description': forms.Textarea(attrs={'rows': 8, 'class': 'form-control'}),
            'target_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'cover_image': forms.FileInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean_end_date(self):
        end_date = self.cleaned_data.get('end_date')
        start_date = self.cleaned_data.get('start_date')
        if end_date and start_date and end_date <= start_date:
            raise forms.ValidationError('End date must be after start date.')
        if end_date and end_date < timezone.now():
            raise forms.ValidationError('End date cannot be in the past.')
        return end_date

    def clean_target_amount(self):
        amount = self.cleaned_data.get('target_amount')
        if amount and amount <= 0:
            raise forms.ValidationError('Target amount must be greater than zero.')
        return amount


class CampaignImageForm(forms.ModelForm):
    class Meta:
        model = CampaignImage
        fields = ('image', 'caption')
        widgets = {
            'caption': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Optional caption'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }


CampaignImageFormSet = modelformset_factory(CampaignImage, form=CampaignImageForm, extra=3, can_delete=True)


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Write a comment...'}),
        }


class CampaignSearchForm(forms.Form):
    query = forms.CharField(required=False, widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'Search campaigns...'}))
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False,
                                       empty_label='All Categories',
                                       widget=forms.Select(attrs={'class': 'form-select'}))
    status = forms.ChoiceField(choices=[('', 'All')] + list(Campaign.Status.choices), required=False,
                                widget=forms.Select(attrs={'class': 'form-select'}))
    sort = forms.ChoiceField(choices=[
        ('', 'Latest'),
        ('oldest', 'Oldest'),
        ('most_funded', 'Most Funded'),
        ('least_funded', 'Least Funded'),
        ('ending_soon', 'Ending Soon'),
    ], required=False, widget=forms.Select(attrs={'class': 'form-select'}))
