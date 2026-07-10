from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from projects.models import Category, Campaign

User = get_user_model()


class DonationPageTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='donor@example.com',
            email='donor@example.com',
            password='testpass123'
        )
        self.creator = User.objects.create_user(
            username='creator@example.com',
            email='creator@example.com',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Test Category',
            slug='test-category'
        )
        self.campaign = Campaign.objects.create(
            title='Test Campaign',
            slug='test-campaign',
            description='A test campaign',
            goal=10000,
            creator=self.creator,
            category=self.category
        )

    def test_donate_requires_login(self):
        response = self.client.get(
            reverse('donations:donate', args=[self.campaign.slug])
        )
        self.assertNotEqual(response.status_code, 200)

    def test_donate_page_returns_200_for_authenticated(self):
        self.client.force_login(self.user)
        response = self.client.get(
            reverse('donations:donate', args=[self.campaign.slug])
        )
        self.assertEqual(response.status_code, 200)

    def test_donate_page_uses_correct_template(self):
        self.client.force_login(self.user)
        response = self.client.get(
            reverse('donations:donate', args=[self.campaign.slug])
        )
        self.assertTemplateUsed(response, 'donations/make_donation.html')

    def test_donate_404_for_unknown_campaign(self):
        self.client.force_login(self.user)
        response = self.client.get(
            reverse('donations:donate', args=['nonexistent'])
        )
        self.assertEqual(response.status_code, 404)
