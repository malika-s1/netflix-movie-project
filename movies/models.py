from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

class Movie(models.Model):
    MOVIE_TYPE_CHOICES = [
        ('movie', 'Фильм'),
        ('series', 'Сериал'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Название')
    slug = models.SlugField(unique=True)
    description = models.TextField(verbose_name='Описание')
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)
    poster_url = models.URLField(max_length=500, blank=True, null=True, verbose_name='URL постера')
    trailer_url = models.URLField(blank=True, verbose_name='Трейлер')
    year = models.IntegerField(verbose_name='Год выпуска')
    duration = models.IntegerField(verbose_name='Длительность (мин)')
    country = models.CharField(max_length=100, verbose_name='Страна')
    director = models.CharField(max_length=200, verbose_name='Режиссер')
    rating = models.FloatField(default=0, verbose_name='Рейтинг')
    views_count = models.IntegerField(default=0, verbose_name='Просмотры')
    created_at = models.DateTimeField(auto_now_add=True)
    movie_type = models.CharField(max_length=10, choices=MOVIE_TYPE_CHOICES, default='movie')
    
    categories = models.ManyToManyField(Category, related_name='movies')
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']

class Episode(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='episodes')
    title = models.CharField(max_length=200, verbose_name='Название серии')
    season = models.IntegerField(default=1, verbose_name='Сезон')
    episode_number = models.IntegerField(verbose_name='Номер серии')
    video_file = models.FileField(upload_to='videos/', verbose_name='Видеофайл')
    duration = models.IntegerField(verbose_name='Длительность (мин)')
    
    class Meta:
        ordering = ['season', 'episode_number']
        unique_together = ['movie', 'season', 'episode_number']
    
    def __str__(self):
        return f'{self.movie.title} - С{self.season}E{self.episode_number}'

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    text = models.TextField(verbose_name='Текст отзыва')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'movie']
    
    def __str__(self):
        return f'{self.user.username} - {self.movie.title}'

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', default='avatars/default.png', blank=True)
    
    def __str__(self):
        return self.user.username

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='favorited_by')
    added_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'movie']
    
    def __str__(self):
        return f'{self.user.username} - {self.movie.title}'

class WatchHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='watch_history')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='watched_by')
    episode = models.ForeignKey(Episode, on_delete=models.SET_NULL, null=True, blank=True)
    watched_at = models.DateTimeField(auto_now_add=True)
    progress = models.IntegerField(default=0)
    
    def __str__(self):
        return f'{self.user.username} watched {self.movie.title}'
