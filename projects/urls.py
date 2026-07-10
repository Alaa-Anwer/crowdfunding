from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('', views.CampaignListView.as_view(), name='campaign_list'),
    path('create/', views.CampaignCreateView.as_view(), name='campaign_create'),
    path('<slug:slug>/', views.CampaignDetailView.as_view(), name='campaign_detail'),
    path('<slug:slug>/edit/', views.CampaignUpdateView.as_view(), name='campaign_update'),
    path('<slug:slug>/delete/', views.CampaignDeleteView.as_view(), name='campaign_delete'),
    path('<slug:slug>/comment/', views.AddCommentView.as_view(), name='add_comment'),
    path('<slug:slug>/bookmark/', views.ToggleBookmarkView.as_view(), name='toggle_bookmark'),
    path('category/<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
]
