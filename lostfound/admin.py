from django.contrib import admin
from .models import LostItem, FoundItem

@admin.register(LostItem)
class LostItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'reward', 'created_at', 'user')

@admin.register(FoundItem)
class FoundItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'name_of_finder', 'phone_number', 'email', 'created_at')
