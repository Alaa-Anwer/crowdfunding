from django.contrib import admin
from .models import Category, Campaign, CampaignImage, Comment, Bookmark


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'slug', 'campaigns_count')
    search_fields = ('name',)


class CampaignImageInline(admin.TabularInline):
    model = CampaignImage
    extra = 1


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ('user', 'text', 'created_at')


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'owner', 'target_amount', 'current_amount', 'status', 'featured', 'created_at')
    list_filter = ('status', 'featured', 'category', 'created_at')
    search_fields = ('title', 'short_description', 'owner__email', 'owner__first_name')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [CampaignImageInline, CommentInline]
    actions = ['make_active', 'make_featured', 'make_draft']

    def make_active(self, request, queryset):
        queryset.update(status='active')
    make_active.short_description = 'Mark campaigns as Active'

    def make_featured(self, request, queryset):
        queryset.update(featured=True)
    make_featured.short_description = 'Mark campaigns as Featured'

    def make_draft(self, request, queryset):
        queryset.update(status='draft')
    make_draft.short_description = 'Mark campaigns as Draft'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'campaign', 'created_at', 'truncated_text')
    list_filter = ('created_at',)
    search_fields = ('text', 'user__email', 'campaign__title')

    def truncated_text(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text
    truncated_text.short_description = 'Comment'


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ('user', 'campaign', 'created_at')
    list_filter = ('created_at',)
