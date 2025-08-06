from django.urls import path
from . import views

urlpatterns = [
    path('', views.fetch_user_by_id, name='fetch_user'),
]
