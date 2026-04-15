from django.contrib import admin
from .models import Message

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'match', 'content', 'is_read', 'created_at')
    list_filter = ('is_read',)
