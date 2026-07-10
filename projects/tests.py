from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Category, Campaign, Bookmark

User = get_user_model()


class CampaignListViewTests(TestCase):
    def test_campaign_list_returns_200(self):
        response = self.client.get(reverse('projects:campaign_list'))
        self.assertEqual(response.status_code, 200)

    def test_campaign_list_uses_correct_template(self):
        response = self.client.get(reverse('projects:campaign_list'))
        self.assertTemplateUsed(response, 'projects/campaign_list.html')


class CampaignDetailViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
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
            creator=self.user,
            category=self.category
        )

    def test_campaign_detail_returns_200(self):
        response = self.client.get(
            reverse('projects:campaign_detail', args=[self.campaign.slug])
        )
        self.assertEqual(response.status_code, 200)

    def test_campaign_detail_uses_correct_template(self):
        response = self.client.get(
            reverse('projects:campaign_detail', args=[self.campaign.slug])
        )
        self.assertTemplateUsed(response, 'projects/campaign_detail.html')

    def test_campaign_detail_404_for_unknown_slug(self):
        response = self.client.get(
            reverse('projects:campaign_detail', args=['nonexistent'])
        )
        self.assertEqual(response.status_code, 404)


class CategoryDetailViewTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name='Test Category',
            slug='test-category'
        )

    def test_category_detail_returns_200(self):
        response = self.client.get(
            reverse('projects:category_detail', args=[self.category.slug])
        )
        self.assertEqual(response.status_code, 200)

    def test_category_detail_uses_correct_template(self):
        response = self.client.get(
            reverse('projects:category_detail', args=[self.category.slug])
        )
        self.assertTemplateUsed(response, 'projects/category_detail.html')


class BookmarkToggleTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='test@example.com',
            email='test@example.com',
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
            creator=self.user,
            category=self.category
        )

    def test_bookmark_requires_login(self):
        response = self.client.get(
            reverse('projects:bookmark', args=[self.campaign.slug])
        )
        self.assertNotEqual(response.status_code, 200)

    def test_bookmark_toggle_adds_and_removes(self):
        self.client.force_login(self.user)
        url = reverse('projects:bookmark', args=[self.campaign.slug])
        response = self.client.post(url)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            Bookmark.objects.filter(user=self.user, campaign=self.campaign).exists()
        )
        response = self.client.post(url)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            Bookmark.objects.filter(user=self.user, campaign=self.campaign).exists()
        )
