from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q, Avg, Count
from .models import Movie, Category, Episode, Review, Favorite, WatchHistory, UserProfile
from .forms import RegistrationForm, ReviewForm, ProfileForm

def home(request):
    # Новые фильмы
    new_movies = Movie.objects.filter(movie_type='movie').order_by('-created_at')[:10]
    
    # Новые сериалы
    new_series = Movie.objects.filter(movie_type='series').order_by('-created_at')[:10]
    
    # Популярные фильмы (по просмотрам)
    popular_movies = Movie.objects.order_by('-views_count')[:10]
    
    # Высокорейтинговые
    top_rated = Movie.objects.annotate(
        avg_rating=Avg('reviews__rating')
    ).filter(avg_rating__gte=8).order_by('-avg_rating')[:10]
    
    context = {
        'new_movies': new_movies,
        'new_series': new_series,
        'popular_movies': popular_movies,
        'top_rated': top_rated,
    }
    return render(request, 'movies/home.html', context)

def movie_list(request):
    movies = Movie.objects.filter(movie_type='movie').order_by('-created_at')
    return render(request, 'movies/movie_list.html', {'movies': movies})

def series_list(request):
    series = Movie.objects.filter(movie_type='series').order_by('-created_at')
    return render(request, 'movies/series_list.html', {'series': series})

def movie_detail(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    movie.views_count += 1
    movie.save()
    
    # Проверяем, есть ли этот фильм в избранном у пользователя
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, movie=movie).exists()
    
    # Получаем отзывы
    reviews = movie.reviews.all().order_by('-created_at')
    
    # Получаем серии (если это сериал)
    episodes = movie.episodes.all() if movie.movie_type == 'series' else None
    
    # Форма для отзыва
    form = ReviewForm()
    
    context = {
        'movie': movie,
        'reviews': reviews,
        'form': form,
        'is_favorite': is_favorite,
        'episodes': episodes,
    }
    return render(request, 'movies/movie_detail.html', context)

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    movies = category.movies.all()
    return render(request, 'movies/category_detail.html', {
        'category': category,
        'movies': movies
    })

def search(request):
    query = request.GET.get('q', '')
    if query:
        movies = Movie.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(director__icontains=query)
        )
    else:
        movies = Movie.objects.none()
    
    return render(request, 'movies/search.html', {
        'movies': movies,
        'query': query
    })

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('home')
    else:
        form = RegistrationForm()
    
    return render(request, 'movies/register.html', {'form': form})

@login_required
def profile(request):
    user_profile = request.user.profile
    favorites = Favorite.objects.filter(user=request.user).select_related('movie')
    watch_history = WatchHistory.objects.filter(user=request.user).select_related('movie')[:10]
    
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=user_profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль обновлен!')
            return redirect('profile')
    else:
        form = ProfileForm(instance=user_profile)
    
    return render(request, 'movies/profile.html', {
        'form': form,
        'favorites': favorites,
        'watch_history': watch_history
    })

@login_required
def toggle_favorite(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    favorite, created = Favorite.objects.get_or_create(user=request.user, movie=movie)
    
    if not created:
        favorite.delete()
        messages.success(request, 'Фильм удален из избранного')
    else:
        messages.success(request, 'Фильм добавлен в избранное')
    
    return redirect('movies:detail', slug=movie.slug)

@login_required
def add_review(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.movie = movie
            review.save()
            
            # Обновляем рейтинг фильма
            avg_rating = movie.reviews.aggregate(Avg('rating'))['rating__avg']
            movie.rating = avg_rating or 0
            movie.save()
            
            messages.success(request, 'Отзыв добавлен!')
    
    return redirect('movies:detail', slug=slug)

@login_required
def watch_movie(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    
    # Добавляем в историю просмотров
    WatchHistory.objects.create(
        user=request.user,
        movie=movie
    )
    
    context = {
        'movie': movie,
    }
    
    if movie.movie_type == 'series':
        context['episodes'] = movie.episodes.all().order_by('season', 'episode_number')
    
    return render(request, 'movies/watch.html', context)
