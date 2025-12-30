from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

class Movie(models.Model):
    MOVIE_TYPE_CHOICES = [
        ('movie', 'Фильм'),
        ('series', 'Сериал'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    poster_url = models.URLField(max_length=500, blank=True, null=True, verbose_name='URL постера')
    trailer_url = models.URLField(blank=True)
    year = models.IntegerField()
    duration = models.IntegerField()
    country = models.CharField(max_length=100)
    director = models.CharField(max_length=200)
    rating = models.FloatField(default=0)
    views_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    movie_type = models.CharField(max_length=10, choices=MOVIE_TYPE_CHOICES, default='movie')
    
    categories = models.ManyToManyField(Category, related_name='movies')
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']

class Episode(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='episodes')
    title = models.CharField(max_length=200)
    season = models.IntegerField(default=1)
    episode_number = models.IntegerField()
    video_url = models.URLField(blank=True, null=True, verbose_name='URL видео')
    duration = models.IntegerField()
    
    class Meta:
        ordering = ['season', 'episode_number']
    
    def __str__(self):
        return f'{self.movie.title} - С{self.season}E{self.episode_number}'

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'movie']
    
    def __str__(self):
        return f'{self.user.username} - {self.movie.title}'

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar_url = models.URLField(max_length=500, blank=True, null=True, verbose_name='URL аватара')  # ИМЕННО avatar_url!
    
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
