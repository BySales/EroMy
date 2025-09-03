# videos/urls.py

from django.urls import path
from . import views

app_name = 'videos'

urlpatterns = [
    path('', views.lista_videos, name='lista_videos'),
    path('<int:video_id>/', views.ver_video, name='ver_video'),
]