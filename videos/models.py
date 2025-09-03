from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Video(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Dono do Vídeo")
    title = models.CharField(max_length=200, verbose_name="Título")
    description = models.TextField(blank=True, null=True, verbose_name="Descrição")
    video_file = models.FileField(upload_to='videos/', verbose_name="Arquivo do Vídeo")
    is_premium = models.BooleanField(default=True, verbose_name="É Conteúdo Premium?")
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name="Data de Upload")

    def __str__(self):
        return self.title

class Assinatura(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Usuário")
    data_inicio = models.DateTimeField(verbose_name="Início da Assinatura")
    data_fim = models.DateTimeField(verbose_name="Fim da Assinatura")
    ativa = models.BooleanField(default=True, verbose_name="Assinatura Ativa?")

    def is_valida(self):
        return self.ativa and self.data_fim > timezone.now()
    
    # Isso aqui faz o painel de admin mostrar se a assinatura tá válida ou não
    is_valida.boolean = True
    is_valida.short_description = 'Está Válida?'

    def __str__(self):
        return f"Assinatura de {self.user.username}"