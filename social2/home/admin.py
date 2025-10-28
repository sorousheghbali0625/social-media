from django.contrib import admin
from django.contrib.auth.models import User
from .models import Post


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'created')
    search_fields = ('title','user')
    ordering = ('-created',)
    list_filter = ('user',)
    prepopulated_fields = {'slug': ('title',)}
    raw_id_fields = ('user',)
admin.site.register(Post)

class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created')
    search_fields = ('user', 'post')
    ordering = ('-created',)
