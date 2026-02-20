from django.shortcuts import render, get_object_or_404
from .models import Game, Article, Category, Platform
from django.core.paginator import Paginator

def index(request):
    """Главная страница"""
    featured_games = Game.objects.filter(is_featured=True)[:4]
    new_games = Game.objects.filter(is_new=True)[:4]
    recent_articles = Article.objects.filter(is_published=True)[:3]
    
    # Статистика
    total_games = Game.objects.count()
    total_articles = Article.objects.count()
    
    context = {
        'featured_games': featured_games,
        'new_games': new_games,
        'recent_articles': recent_articles,
        'total_games': total_games,
        'total_articles': total_articles,
    }
    return render(request, 'games/index.html', context)

def game_menu(request):
    """Страница со всеми играми"""
    games = Game.objects.all()
    categories = Category.objects.all()
    platforms = Platform.objects.all()
    
    # Фильтрация
    category_slug = request.GET.get('category')
    platform_name = request.GET.get('platform')
    sort = request.GET.get('sort', 'popular')
    
    if category_slug and category_slug != 'all':
        games = games.filter(categories__slug=category_slug)
    
    if platform_name and platform_name != 'all':
        games = games.filter(platforms__name__iexact=platform_name)
    
    # Сортировка
    if sort == 'newest':
        games = games.order_by('-release_date')
    elif sort == 'price-low':
        games = games.order_by('price')
    elif sort == 'price-high':
        games = games.order_by('-price')
    elif sort == 'rating':
        games = games.order_by('-rating')
    else:  # popular
        games = games.order_by('-rating', '-total_reviews')
    
    # Пагинация
    paginator = Paginator(games, 12)  # 12 игр на страницу
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    # Рекомендуемые игры для слайдера
    featured_slides = Game.objects.filter(is_featured=True)[:5]
    
    context = {
        'games': page_obj,
        'categories': categories,
        'platforms': platforms,
        'featured_slides': featured_slides,
    }
    return render(request, 'games/game_menu.html', context)
    """Страница со всеми играми"""
    games = Game.objects.all()
    categories = Category.objects.all()
    platforms = Platform.objects.all()
    
    # Фильтрация
    category_slug = request.GET.get('category')
    platform_slug = request.GET.get('platform')
    sort = request.GET.get('sort', 'popular')
    
    if category_slug:
        games = games.filter(categories__slug=category_slug)
    
    if platform_slug:
        games = games.filter(platforms__slug=platform_slug)
    
    # Сортировка
    if sort == 'newest':
        games = games.order_by('-release_date')
    elif sort == 'price-low':
        games = games.order_by('price')
    elif sort == 'price-high':
        games = games.order_by('-price')
    elif sort == 'rating':
        games = games.order_by('-rating')
    else:  # popular
        games = games.order_by('-rating')
    
    # Рекомендуемые игры для слайдера
    featured_slides = Game.objects.filter(is_featured=True)[:5]
    
    context = {
        'games': games,
        'categories': categories,
        'platforms': platforms,
        'featured_slides': featured_slides,
    }
    return render(request, 'games/game_menu.html', context)

def game_detail(request, slug):
    """Страница конкретной игры"""
    game = get_object_or_404(Game, slug=slug)
    related_games = Game.objects.filter(categories__in=game.categories.all()).exclude(id=game.id).distinct()[:4]
    
    context = {
        'game': game,
        'related_games': related_games,
    }
    return render(request, 'games/game_detail.html', context)

def article_detail(request, slug):
    """Страница статьи"""
    article = get_object_or_404(Article, slug=slug, is_published=True)
    article.views += 1
    article.save()
    
    related_articles = Article.objects.filter(game=article.game, is_published=True).exclude(id=article.id)[:3]
    
    context = {
        'article': article,
        'related_articles': related_articles,
    }
    return render(request, 'games/article_detail.html', context)