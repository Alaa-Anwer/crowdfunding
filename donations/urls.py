from django.urls import path
from . import views

app_name = 'donations'

urlpatterns = [
    path('<slug:slug>/donate/', views.MakeDonationView.as_view(), name='make_donation'),
]
