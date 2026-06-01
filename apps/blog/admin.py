from django.contrib import admin
from .models import Article, articleGroup, Advertising

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'main_image', 'text', 'key_words', 'register_date',
        'publish_date', 'update_date', 'is_active', 'is_active')
    list_editable = ['is_active', ]
    list_filter = ['is_active',]
    search_fields = [ 'title', ]

@admin.register(articleGroup)
class articleGroupAdmin(admin.ModelAdmin):
    list_display = ('group_title', )

# ------------------------------------------------------------------------------------------

@admin.register(Advertising)
class AdvertisingAdmin(admin.ModelAdmin):
    list_display = ('title', 'main_image', 'link', 'start_date', 'end_date', 'is_active')
    list_editable = ['is_active', ]
    list_filter = ['is_active',]
    search_fields = [ 'title', ]
