# 🎯 GiveHope - Crowdfunding Platform

A modern, production-quality crowdfunding web application built with Django 5, inspired by GoFundMe, Kickstarter, and Crowdfunding.com.

## ✨ Features

### 🎨 Modern UI/UX
- Dark-themed, professional design with smooth animations
- Responsive layout (mobile-friendly)
- Hero section with animated stats
- Beautiful campaign cards with hover effects
- Progress bars with animated transitions
- Testimonials section
- Floating cards and glassmorphism effects

### 🔐 Authentication
- User registration with Egyptian phone validation (`^01[0125][0-9]{8}$`)
- Email & password login
- Password strength validation
- Profile management (avatar, bio, phone)
- Session management

### 📊 Campaign Management
- Create, edit, delete campaigns
- Multiple campaign statuses (Draft, Active, Completed, Expired)
- Cover image + image gallery
- Automatic progress calculation
- Countdown timer
- Featured campaigns
- Category browsing

### 💰 Donation System
- Process donations with validation
- Automatic campaign amount updates
- Anonymous donations
- Recent donors display
- Top donors leaderboard

### 🔍 Search & Discovery
- Full-text search by title, description, location, creator
- Filter by category and status
- Sort by newest, oldest, most funded, ending soon
- Related campaigns
- Bookmark/favorite campaigns

### 👤 User Dashboard
- Campaign statistics
- Total raised / donated
- Donation history (received and made)
- Campaign management
- Profile editing

### 📱 Additional Features
- Social sharing (Facebook, Twitter, WhatsApp)
- Campaign comments
- Category-based browsing
- Mobile-optimized navigation
- Loading animations

### 🛡 Security
- CSRF Protection
- Login-required decorators
- Owner-only edit/delete permissions
- Server-side validation
- Password hashing
- Secure image upload

## 🏗 Project Structure

```
crowdfunding/
│
├── accounts/           # User authentication & profiles
│   ├── admin.py        # Django Admin config
│   ├── forms.py        # Registration, login, profile forms
│   ├── models.py       # Custom User model
│   ├── urls.py         # Auth URLs
│   └── views.py        # Auth views
│
├── projects/           # Campaign management
│   ├── admin.py        # Campaign admin config
│   ├── forms.py        # Campaign, search forms
│   ├── models.py       # Campaign, Category, Comment models
│   ├── urls.py         # Campaign URLs
│   └── views.py        # Campaign views
│
├── donations/          # Donation system
│   ├── admin.py        # Donation admin config
│   ├── forms.py        # Donation form
│   ├── models.py       # Donation model
│   ├── urls.py         # Donation URLs
│   └── views.py        # Donation views
│
├── core/               # Homepage & shared
│   ├── admin.py        # Site stats admin
│   ├── context_processors.py  # Global context
│   ├── models.py       # SiteStat model
│   ├── urls.py         # Core URLs
│   └── views.py        # Homepage view
│
├── templates/          # All templates
│   ├── base.html       # Base template
│   ├── includes/       # Navbar, footer, campaign cards
│   ├── accounts/       # Login, register, dashboard, profile
│   ├── projects/       # Campaign list, detail, form, category
│   └── core/           # Homepage
│
├── static/             # Static assets
│   ├── css/style.css   # Custom styles
│   └── js/main.js      # JavaScript
│
├── media/              # User uploaded files
│   ├── avatars/        # User avatars
│   └── campaigns/      # Campaign images
│
├── crowdfunding/       # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── requirements.txt
```

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- pip

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd crowdfunding

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Seed the database with sample data
python manage.py seed_data

# Start development server
python manage.py runserver

# Visit http://127.0.0.1:8000/
```

### Environment Variables

Create a `.env` file in the project root:

```env
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
```

## 🧪 Admin Panel

Access the admin panel at `/admin/` with your superuser credentials.

### Admin Features
- User management with search & filter
- Campaign CRUD with inline images and comments
- Category management
- Donation tracking with date hierarchy
- Comment moderation
- Bookmark monitoring

## 📸 Screenshots

| Home Page | Campaign List | Campaign Detail |
|-----------|---------------|-----------------|
| *Hero section with stats and featured campaigns* | *Searchable campaign grid with filters* | *Full campaign info with donation form* |

| Dashboard | Profile | Login/Register |
|-----------|---------|----------------|
| *User stats and campaign management* | *Edit personal information* | *Authentication forms* |

## 🛠 Technologies Used

- **Django 5** - Python web framework
- **Bootstrap 5.3** - Frontend framework
- **SQLite** - Development database (PostgreSQL ready)
- **Pillow** - Image processing
- **Crispy Forms** - Form rendering (Bootstrap 5)
- **Font Awesome / Bootstrap Icons** - Iconography
- **Google Fonts (Inter)** - Typography

## 🔧 Production Deployment

### PostgreSQL Setup

```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'crowdfunding',
        'USER': 'postgres',
        'PASSWORD': 'your-password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Static & Media Files

```bash
python manage.py collectstatic
```

Configure your web server (Nginx/Apache) to serve static and media files from `STATIC_ROOT` and `MEDIA_ROOT`.

## 📝 License

This project is open source and available under the MIT License.
