from django.contrib import admin
from django.utils.html import format_html
from .models import *

class GameScreenshotInline(admin.TabularInline):
    model = GameScreenshot
    extra = 3

class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1

class ArticleInline(admin.TabularInline):
    model = Article
    extra = 1

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['title', 'developer', 'rating', 'price', 'is_featured', 'is_new']
    list_filter = ['categories', 'platforms', 'is_featured', 'is_new', 'is_free']
    search_fields = ['title', 'developer']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [GameScreenshotInline, ReviewInline, ArticleInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'description', 'short_description')
        }),
        ('Медиа', {
            'fields': ('poster', 'background_image')
        }),
        ('Характеристики', {
            'fields': ('release_date', 'developer', 'publisher', 'age_rating', 'rating', 'total_reviews')
        }),
        ('Категории и платформы', {
            'fields': ('categories', 'platforms')
        }),
        ('Системные требования', {
            'fields': ('min_os', 'min_processor', 'min_ram', 'min_graphics', 'min_disk',
                      'rec_os', 'rec_processor', 'rec_ram', 'rec_graphics', 'rec_disk')
        }),
        ('Цена', {
            'fields': ('price', 'old_price', 'discount', 'is_free')
        }),
        ('Дополнительно', {
            'fields': ('is_featured', 'is_new')
        }),
    )

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Platform)
class PlatformAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'game', 'views', 'is_published', 'created_at']
    list_filter = ['is_published', 'game']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['author_name', 'game', 'rating', 'hours_played', 'created_at']
    list_filter = ['rating', 'game']