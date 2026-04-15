from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'age', 'gender', 'location', 'is_dummy')
    list_filter = ('gender', 'is_dummy')
    search_fields = ('name', 'user__username')
