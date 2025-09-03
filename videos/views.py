# videos/views.py

from django.shortcuts import render, get_object_or_404, redirect
from .models import Video, Assinatura
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from django.contrib.auth import login

@login_required
def lista_videos(request):
    videos = Video.objects.filter(is_premium=True)
    return render(request, 'videos/lista_videos.html', {'videos': videos})

@login_required
def ver_video(request, video_id):
    video = get_object_or_404(Video, pk=video_id)

    if request.user.is_superuser:
        return render(request, 'videos/ver_video.html', {'video': video})
    try:
        assinatura = request.user.assinatura
        if assinatura.is_valida():
            return render(request, 'videos/ver_video.html', {'video': video})
        else:
            return redirect('videos:lista_videos')
    except Assinatura.DoesNotExist:
        return redirect('videos:lista_videos')

def registrar(request):
    if request.user.is_authenticated:
        return redirect('videos:lista_videos')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('videos:lista_videos')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/registrar.html', {'form': form})