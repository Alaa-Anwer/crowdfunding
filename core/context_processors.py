from projects.models import Category


def site_context(request):
    categories = Category.objects.all()
    return {
        'site_categories': categories,
    }
