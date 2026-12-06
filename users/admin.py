from django.contrib import admin

# Register your models here.
from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'phone', 'address')
    search_fields = ('username', 'email', 'phone')
    list_filter = ('username',)
    ordering = ('id',)
