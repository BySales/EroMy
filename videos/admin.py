from django.contrib import admin
from .models import Video, Assinatura

class AssinaturaAdmin(admin.ModelAdmin):
    list_display = ('user', 'data_inicio', 'data_fim', 'ativa', 'is_valida')
    search_fields = ('user__username',)

class VideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'is_premium', 'uploaded_at')
    list_filter = ('is_premium', 'user')
    search_fields = ('title', 'user__username')

admin.site.register(Video, VideoAdmin)
admin.site.register(Assinatura, AssinaturaAdmin)