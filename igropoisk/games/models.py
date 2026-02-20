from django.db import models
from django.urls import reverse

class Category(models.Model):
    """Категории игр (RPG, Экшен и т.д.)"""
    name = models.CharField('Название', max_length=100)
    slug = models.SlugField('URL', max_length=100, unique=True)
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
    
    def __str__(self):
        return self.name

class Platform(models.Model):
    """Платформы (PC, PS5, Xbox и т.д.)"""
    name = models.CharField('Название', max_length=50)
    icon = models.CharField('Иконка', max_length=20, help_text='Например: fa-windows')
    
    class Meta:
        verbose_name = 'Платформа'
        verbose_name_plural = 'Платформы'
    
    def __str__(self):
        return self.name

class Game(models.Model):
    """Модель игры"""
    title = models.CharField('Название', max_length=200)
    slug = models.SlugField('URL', max_length=200, unique=True)
    description = models.TextField('Описание')
    short_description = models.CharField('Краткое описание', max_length=300)
    
    # Медиа
    poster = models.ImageField('Постер', upload_to='games/posters/')
    background_image = models.ImageField('Фоновое изображение', upload_to='games/backgrounds/')
    
    # Характеристики
    release_date = models.DateField('Дата выхода')
    developer = models.CharField('Разработчик', max_length=200)
    publisher = models.CharField('Издатель', max_length=200)
    age_rating = models.CharField('Возрастной рейтинг', max_length=10, default='18+')
    rating = models.FloatField('Рейтинг', default=0.0)
    total_reviews = models.IntegerField('Всего отзывов', default=0)
    
    # Связи
    categories = models.ManyToManyField(Category, verbose_name='Жанры')
    platforms = models.ManyToManyField(Platform, verbose_name='Платформы')
    
    # Системные требования
    min_os = models.CharField('ОС (мин)', max_length=100)
    min_processor = models.CharField('Процессор (мин)', max_length=200)
    min_ram = models.CharField('ОЗУ (мин)', max_length=50)
    min_graphics = models.CharField('Видеокарта (мин)', max_length=200)
    min_disk = models.CharField('Место на диске (мин)', max_length=50)
    
    rec_os = models.CharField('ОС (рек)', max_length=100)
    rec_processor = models.CharField('Процессор (рек)', max_length=200)
    rec_ram = models.CharField('ОЗУ (рек)', max_length=50)
    rec_graphics = models.CharField('Видеокарта (рек)', max_length=200)
    rec_disk = models.CharField('Место на диске (рек)', max_length=50)
    
    # Цена
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2, default=0)
    old_price = models.DecimalField('Старая цена', max_digits=10, decimal_places=2, blank=True, null=True)
    discount = models.IntegerField('Скидка %', default=0)
    
    # Дополнительно
    is_featured = models.BooleanField('Рекомендуемая', default=False)
    is_new = models.BooleanField('Новинка', default=False)
    is_free = models.BooleanField('Бесплатная', default=False)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)
    
    class Meta:
        verbose_name = 'Игра'
        verbose_name_plural = 'Игры'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('game_detail', kwargs={'slug': self.slug})
    
    def get_discount_percent(self):
        if self.old_price:
            return int((1 - self.price / self.old_price) * 100)
        return 0

class GameScreenshot(models.Model):
    """Скриншоты игры"""
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='screenshots')
    image = models.ImageField('Скриншот', upload_to='games/screenshots/')
    title = models.CharField('Название', max_length=200, blank=True)
    
    class Meta:
        verbose_name = 'Скриншот'
        verbose_name_plural = 'Скриншоты'

class Review(models.Model):
    """Отзывы об игре"""
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='reviews')
    author_name = models.CharField('Имя автора', max_length=100)
    author_avatar = models.ImageField('Аватар', upload_to='avatars/', blank=True)
    rating = models.IntegerField('Оценка', choices=[(i, i) for i in range(1, 6)])
    text = models.TextField('Текст отзыва')
    hours_played = models.IntegerField('Часов в игре', default=0)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']

class Article(models.Model):
    """Статьи об играх"""
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='articles')
    title = models.CharField('Заголовок', max_length=200)
    slug = models.SlugField('URL', max_length=200, unique=True)
    content = models.TextField('Содержание')
    excerpt = models.CharField('Краткое содержание', max_length=300)
    image = models.ImageField('Изображение', upload_to='articles/')
    views = models.IntegerField('Просмотры', default=0)
    is_published = models.BooleanField('Опубликовано', default=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('article_detail', kwargs={'slug': self.slug})