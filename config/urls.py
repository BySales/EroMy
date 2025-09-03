# config/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from videos.views import registrar
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='/videos/', permanent=True)),
    path('admin/', admin.site.urls),
    
    # Rotas do nosso app de videos
    path('videos/', include('videos.urls')),
    
    # Rotas de contas
    path('contas/registrar/', registrar, name='registrar'),
    path('contas/', include('django.contrib.auth.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)