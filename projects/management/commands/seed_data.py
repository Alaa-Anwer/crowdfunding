from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from projects.models import Category, Campaign, Comment, Bookmark
from donations.models import Donation
import random

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed the database with realistic sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        User.objects.filter(is_superuser=False).delete()
        Category.objects.all().delete()
        Campaign.objects.all().delete()
        Donation.objects.all().delete()
        Comment.objects.all().delete()
        Bookmark.objects.all().delete()

        categories_data = [
            {'name': 'Medical', 'icon': 'bi-hospital', 'description': 'Healthcare and medical treatment campaigns'},
            {'name': 'Education', 'icon': 'bi-book', 'description': 'Educational and learning initiatives'},
            {'name': 'Business', 'icon': 'bi-briefcase', 'description': 'Business startups and entrepreneurship'},
            {'name': 'Technology', 'icon': 'bi-cpu', 'description': 'Tech innovations and digital projects'},
            {'name': 'Charity', 'icon': 'bi-gift', 'description': 'Charitable causes and community support'},
            {'name': 'Emergency', 'icon': 'bi-exclamation-triangle', 'description': 'Emergency relief and crisis support'},
            {'name': 'Animals', 'icon': 'bi-heart', 'description': 'Animal welfare and rescue campaigns'},
            {'name': 'Community', 'icon': 'bi-people', 'description': 'Community development and social projects'},
            {'name': 'Environment', 'icon': 'bi-tree', 'description': 'Environmental conservation and sustainability'},
        ]

        for cat_data in categories_data:
            Category.objects.create(**cat_data)
        self.stdout.write(self.style.SUCCESS(f'Created {len(categories_data)} categories'))

        users_data = [
            {'first_name': 'Ahmed', 'last_name': 'Hassan', 'email': 'ahmed@example.com', 'phone': '01010000001'},
            {'first_name': 'Mona', 'last_name': 'Ali', 'email': 'mona@example.com', 'phone': '01010000002'},
            {'first_name': 'Khaled', 'last_name': 'Youssef', 'email': 'khaled@example.com', 'phone': '01010000003'},
            {'first_name': 'Nour', 'last_name': 'Mohamed', 'email': 'nour@example.com', 'phone': '01010000004'},
            {'first_name': 'Sara', 'last_name': 'Ibrahim', 'email': 'sara@example.com', 'phone': '01010000005'},
            {'first_name': 'Omar', 'last_name': 'Mahmoud', 'email': 'omar@example.com', 'phone': '01010000006'},
            {'first_name': 'Laila', 'last_name': 'Abdelrahman', 'email': 'laila@example.com', 'phone': '01010000007'},
            {'first_name': 'Yassin', 'last_name': 'Mostafa', 'email': 'yassin@example.com', 'phone': '01010000008'},
            {'first_name': 'Donia', 'last_name': 'Sherif', 'email': 'donia@example.com', 'phone': '01010000009'},
            {'first_name': 'Mariam', 'last_name': 'George', 'email': 'mariam@example.com', 'phone': '01010000010'},
        ]

        users = []
        for u_data in users_data:
            user = User.objects.create_user(
                username=u_data['email'],
                email=u_data['email'],
                first_name=u_data['first_name'],
                last_name=u_data['last_name'],
                phone=u_data['phone'],
                password='Test123!',
                bio=f"{u_data['first_name']} is an active member of the GiveHope community."
            )
            users.append(user)
        self.stdout.write(self.style.SUCCESS(f'Created {len(users)} users'))

        categories = list(Category.objects.all())

        campaigns_data = [
            {
                'title': 'Help Ahmed Beat Cancer',
                'category': 'Medical',
                'short_description': 'Support Ahmed in his battle against cancer with urgently needed medical treatment.',
                'full_description': 'Ahmed is a 34-year-old father of two who was diagnosed with stage 3 lymphoma. He needs chemotherapy and targeted therapy which is not fully covered by insurance. His family is raising funds to cover the remaining medical expenses. Every donation brings him one step closer to recovery and a chance to watch his children grow up.',
                'target': 50000,
                'current': 38500,
                'location': 'Cairo, Egypt',
                'featured': True,
            },
            {
                'title': 'Build a School in Rural Village',
                'category': 'Education',
                'short_description': 'Help us build a primary school for 200 children in a remote village.',
                'full_description': 'Children in this rural village have to walk 5 kilometers every day to reach the nearest school. We are raising funds to build a fully-equipped primary school with 6 classrooms, a library, and a playground. The school will provide education to over 200 children and create jobs for local teachers. Let us give these children the gift of education.',
                'target': 75000,
                'current': 52000,
                'location': 'Luxor, Egypt',
                'featured': True,
            },
            {
                'title': 'Tech Startup: Smart Farming',
                'category': 'Technology',
                'short_description': 'Revolutionizing Egyptian agriculture with AI-powered smart farming solutions.',
                'full_description': 'Our startup is developing an IoT-based smart farming system that uses AI to optimize irrigation, fertilization, and pest control. We aim to help small farmers increase their crop yield by 40% while reducing water usage by 30%. We need funding for prototyping, field testing, and initial production.',
                'target': 100000,
                'current': 45000,
                'location': 'Alexandria, Egypt',
                'featured': True,
            },
            {
                'title': 'Emergency Flood Relief',
                'category': 'Emergency',
                'short_description': 'Providing emergency aid to families affected by recent floods.',
                'full_description': 'Recent floods have displaced hundreds of families, destroying homes and livelihoods. We are raising funds to provide emergency shelter, food, clean water, and medical supplies to affected families. Your contribution will directly help families rebuild their lives after this devastating natural disaster.',
                'target': 60000,
                'current': 42000,
                'location': 'Aswan, Egypt',
                'featured': True,
            },
            {
                'title': 'Animal Rescue Shelter',
                'category': 'Animals',
                'short_description': 'Building a safe haven for abandoned and injured animals.',
                'full_description': 'Our animal rescue shelter provides medical care, rehabilitation, and adoption services for abandoned and injured animals. We are raising funds to expand our facility, hire more staff, and purchase necessary medical equipment. Help us give these innocent animals a second chance at life.',
                'target': 35000,
                'current': 18000,
                'location': 'Giza, Egypt',
                'featured': False,
            },
            {
                'title': 'Local Bakery Business Expansion',
                'category': 'Business',
                'short_description': 'Help a family-owned bakery expand and create local jobs.',
                'full_description': 'A family-run bakery in downtown Cairo is looking to expand its operations. We need funds to purchase new equipment, renovate the space, and hire additional staff. This expansion will create 15 new jobs and allow us to serve our growing customer base with traditional Egyptian breads and pastries.',
                'target': 25000,
                'current': 15000,
                'location': 'Cairo, Egypt',
                'featured': False,
            },
            {
                'title': 'Clean Water for Our Community',
                'category': 'Community',
                'short_description': 'Installing water purification systems in underserved communities.',
                'full_description': 'Many communities in Upper Egypt lack access to clean drinking water. We are raising funds to install water purification systems that will serve thousands of families. Each system can purify 1000 liters of water per day, preventing waterborne diseases and improving quality of life.',
                'target': 40000,
                'current': 31000,
                'location': 'Minya, Egypt',
                'featured': True,
            },
            {
                'title': 'Green Cairo: Urban Forest Project',
                'category': 'Environment',
                'short_description': 'Planting 10,000 trees across Cairo to combat pollution and climate change.',
                'full_description': 'Cairo is one of the most polluted cities in the world. We are launching an urban forest project to plant 10,000 native trees across the city. Trees will be planted in public parks, along streets, and in schoolyards. This project will improve air quality, reduce temperatures, and create green spaces for communities.',
                'target': 30000,
                'current': 12000,
                'location': 'Cairo, Egypt',
                'featured': False,
            },
            {
                'title': 'Support Orphanage Renovation',
                'category': 'Charity',
                'short_description': 'Renovating an orphanage to provide a better living environment for children.',
                'full_description': 'An orphanage housing 50 children is in desperate need of renovation. The building has leaking roofs, outdated plumbing, and inadequate heating. We are raising funds to completely renovate the facility, create new bedrooms, a study room, and a safe outdoor play area. Every child deserves a safe and nurturing home.',
                'target': 55000,
                'current': 0,
                'location': 'Tanta, Egypt',
                'featured': False,
            },
            {
                'title': 'Scholarship Fund for Girls Education',
                'category': 'Education',
                'short_description': 'Providing scholarships for underprivileged girls to complete their education.',
                'full_description': 'Thousands of girls in rural Egypt drop out of school due to financial constraints. Our scholarship program covers school fees, textbooks, uniforms, and transportation for girls from low-income families. Help us break the cycle of poverty through education. Each $500 scholarship supports one girl for an entire academic year.',
                'target': 80000,
                'current': 25000,
                'location': 'Sohag, Egypt',
                'featured': False,
            },
            {
                'title': 'Heart Surgery for Baby Youssef',
                'category': 'Medical',
                'short_description': 'Emergency heart surgery for a 6-month-old baby with congenital heart defect.',
                'full_description': 'Baby Youssef was born with a congenital heart defect that requires immediate surgery. His family cannot afford the $20,000 surgery cost. Without this operation, his chances of survival diminish every day. We are urgently raising funds for his life-saving heart surgery at a specialized cardiac center.',
                'target': 20000,
                'current': 0,
                'location': 'Mansoura, Egypt',
                'featured': False,
            },
            {
                'title': 'Support Local Artisans Market',
                'category': 'Community',
                'short_description': 'Creating a marketplace for local artisans to sell their handmade products.',
                'full_description': 'We are creating a community marketplace where local artisans can sell their handmade products directly to customers. The marketplace will feature traditional crafts, handmade textiles, pottery, and jewelry. Funds will be used to rent space, build stalls, and create a marketing campaign to attract visitors and support local talent.',
                'target': 15000,
                'current': 8000,
                'location': 'Fayoum, Egypt',
                'featured': False,
            },
        ]

        created_campaigns = []
        for i, c_data in enumerate(campaigns_data):
            category = Category.objects.get(name=c_data['category'])
            owner = users[i % len(users)]
            start = timezone.now() - timedelta(days=random.randint(5, 30))
            end = start + timedelta(days=random.randint(30, 90))

            campaign = Campaign.objects.create(
                title=c_data['title'],
                category=category,
                short_description=c_data['short_description'],
                full_description=c_data['full_description'],
                target_amount=c_data['target'],
                current_amount=c_data['current'],
                start_date=start,
                end_date=end,
                location=c_data['location'],
                owner=owner,
                status='active',
                featured=c_data['featured'],
            )
            created_campaigns.append(campaign)

        self.stdout.write(self.style.SUCCESS(f'Created {len(created_campaigns)} campaigns'))

        donations_data = []
        for campaign in created_campaigns:
            if campaign.current_amount > 0:
                num_donations = random.randint(3, 8)
                for _ in range(num_donations):
                    donor = random.choice([u for u in users if u != campaign.owner])
                    amount = random.randint(10, 500)
                    Donation.objects.create(
                        user=donor,
                        campaign=campaign,
                        amount=amount,
                        anonymous=random.choice([True, False]),
                    )
        self.stdout.write(self.style.SUCCESS(f'Created donations'))

        for campaign in created_campaigns:
            num_comments = random.randint(1, 4)
            for _ in range(num_comments):
                commenter = random.choice(users)
                texts = [
                    'Amazing initiative! I am so happy to support this.',
                    'This is exactly what our community needs. Great work!',
                    'Every little bit helps. Donated and shared!',
                    'I have seen the impact firsthand. Keep going!',
                    'So proud to be part of this community.',
                    'May Allah bless everyone involved in this noble cause.',
                    'This touched my heart. Sending love and support!',
                    'Incredible project with real impact. Keep pushing forward!',
                ]
                Comment.objects.create(
                    user=commenter,
                    campaign=campaign,
                    text=random.choice(texts),
                    created_at=timezone.now() - timedelta(hours=random.randint(1, 72)),
                )
        self.stdout.write(self.style.SUCCESS(f'Created comments'))

        for campaign in created_campaigns[:5]:
            for user in random.sample(users, random.randint(2, 4)):
                Bookmark.objects.create(user=user, campaign=campaign)
        self.stdout.write(self.style.SUCCESS(f'Created bookmarks'))

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
