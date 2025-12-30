from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from movies.models import Category, Movie, Episode
import random
from datetime import datetime

class Command(BaseCommand):
    help = 'Заполняет базу данных тестовыми фильмами и сериалами'
    
    def handle(self, *args, **kwargs):
        # Очистка старых данных
        Movie.objects.all().delete()
        Category.objects.all().delete()
        
        # Создание категорий
        categories_data = [
            {'name': 'Боевик', 'slug': 'action'},
            {'name': 'Комедия', 'slug': 'comedy'},
            {'name': 'Драма', 'slug': 'drama'},
            {'name': 'Фантастика', 'slug': 'sci-fi'},
            {'name': 'Ужасы', 'slug': 'horror'},
            {'name': 'Триллер', 'slug': 'thriller'},
            {'name': 'Мультфильм', 'slug': 'animation'},
            {'name': 'Документальный', 'slug': 'documentary'},
            {'name': 'Приключения', 'slug': 'adventure'},
            {'name': 'Романтика', 'slug': 'romance'},
        ]
        
        categories = []
        for cat_data in categories_data:
            cat = Category.objects.create(**cat_data)
            categories.append(cat)
        
        # Тестовые фильмы
        movies_data = [
            {
                'title': 'Интерстеллар',
                'slug': 'interstellar',
                'description': 'Когда засуха приводит человечество к продовольственному кризису, коллектив исследователей и учёных отправляется сквозь червоточину в космическое путешествие, чтобы найти планету с подходящими для человечества условиями.',
                'year': 2014,
                'duration': 169,
                'country': 'США, Великобритания',
                'director': 'Кристофер Нолан',
                'rating': 8.6,
                'views_count': 1500000,
                'movie_type': 'movie',
                'trailer_url': 'https://www.youtube.com/watch?v=zSWdZVtXT7E',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BZjdkOTU3MDktN2IxOS00OGEyLWFmMjktY2FiMmZkNWIyODZiXkEyXkFqcGdeQXVyMTMxODk2OTU@._V1_FMjpg_UX1000_.jpg',
            },
            {
                'title': 'Начало',
                'slug': 'inception',
                'description': 'Кобб  талантливый вор, лучший из лучших в опасном искусстве извлечения: он крадет ценные секреты из глубин подсознания во время сна, когда человеческий разум наиболее уязвим.',
                'year': 2010,
                'duration': 148,
                'country': 'США, Великобритания',
                'director': 'Кристофер Нолан',
                'rating': 8.8,
                'views_count': 2000000,
                'movie_type': 'movie',
                'trailer_url': 'https://www.youtube.com/watch?v=YoHD9XEInc0',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BMjAxMzY3NjcxNF5BMl5BanBnXkFtZTcwNTI5OTM0Mw@@._V1_FMjpg_UX1000_.jpg',
            },
            {
                'title': 'Побег из Шоушенка',
                'slug': 'shawshank-redemption',
                'description': 'Бухгалтер Энди Дюфрейн обвинён в убийстве собственной жены и её любовника. Оказавшись в тюрьме под названием Шоушенк, он сталкивается с жестокостью и беззаконием, царящими по обе стороны решётки.',
                'year': 1994,
                'duration': 142,
                'country': 'США',
                'director': 'Фрэнк Дарабонт',
                'rating': 9.3,
                'views_count': 3000000,
                'movie_type': 'movie',
                'trailer_url': 'https://www.youtube.com/watch?v=6hB3S9bIaco',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BNDE3ODcxYzMtY2YzZC00NmNlLWJiNDMtZDViZWM2MzIxZDYwXkEyXkFqcGdeQXVyNjAwNDUxODI@._V1_FMjpg_UX1000_.jpg',
            },
            {
                'title': 'Криминальное чтиво',
                'slug': 'pulp-fiction',
                'description': 'Двое бандитов Винсент Вега и Джулс Винфилд ведут философские беседы в перерывах между разборками и решением проблем с должниками криминального босса Марселласа Уоллеса.',
                'year': 1994,
                'duration': 154,
                'country': 'США',
                'director': 'Квентин Тарантино',
                'rating': 8.9,
                'views_count': 1800000,
                'movie_type': 'movie',
                'trailer_url': 'https://www.youtube.com/watch?v=s7EdQ4FqbhY',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BNGNhMDIzZTUtNTBlZi00MTRlLWFjM2ItYzViMjE3YzI5MjljXkEyXkFqcGdeQXVyNzkwMjQ5NzM@._V1_FMjpg_UX1000_.jpg',
            },
            {
                'title': 'Форрест Гамп',
                'slug': 'forrest-gump',
                'description': 'От лица главного героя Форреста Гампа, слабоумного безобидного человека с благородным и открытым сердцем, рассказывается история его необыкновенной жизни.',
                'year': 1994,
                'duration': 142,
                'country': 'США',
                'director': 'Роберт Земекис',
                'rating': 8.8,
                'views_count': 2200000,
                'movie_type': 'movie',
                'trailer_url': 'https://www.youtube.com/watch?v=bLvqoHBptjg',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BNWIwODRlZTUtY2U3ZS00Yzg1LWJhNzYtMmZiYmEyNmU1NjMzXkEyXkFqcGdeQXVyMTQxNzMzNDI@._V1_FMjpg_UX1000_.jpg',
            },
            # Сериалы
            {
                'title': 'Игра престолов',
                'slug': 'game-of-thrones',
                'description': 'К концу лета могущественные семьи Вестероса вступают в смертельную битву за Железный трон. Тем временем древнее зло пробуждается на Севере.',
                'year': 2011,
                'duration': 57,
                'country': 'США, Великобритания',
                'director': 'Дэвид Бениофф, Д. Б. Уайсс',
                'rating': 9.3,
                'views_count': 3500000,
                'movie_type': 'series',
                'trailer_url': 'https://www.youtube.com/watch?v=KPLWWIOCOOQ',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BYTRiNDQwYzAtMzVlZS00NTI5LWJjYjUtMzkwNTUzMWMxZTllXkEyXkFqcGdeQXVyNDIzMzcwNjc@._V1_FMjpg_UX1000_.jpg',
            },
            {
                'title': 'Во все тяжкие',
                'slug': 'breaking-bad',
                'description': 'Когда учителю химии Уолтеру Уайту ставят смертельный диагноз, он решает заняться производством метамфетамина, чтобы обеспечить будущее своей семьи.',
                'year': 2008,
                'duration': 49,
                'country': 'США',
                'director': 'Винс Гиллиган',
                'rating': 9.5,
                'views_count': 2800000,
                'movie_type': 'series',
                'trailer_url': 'https://www.youtube.com/watch?v=HhesaQXLuRY',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BYmQ4YWMxYjUtNjZmYi00MDQ1LWFjMjMtNjA5ZDdiYjdiODU5XkEyXkFqcGdeQXVyMTMzNDExODE5._V1_FMjpg_UX1000_.jpg',
            },
            {
                'title': 'Очень странные дела',
                'slug': 'stranger-things',
                'description': 'В 1980-х годах в провинциальном городке пропадает мальчик. Его мать, полиция и друзья стараются найти его, сталкиваясь с таинственными событиями.',
                'year': 2016,
                'duration': 51,
                'country': 'США',
                'director': 'Братья Даффер',
                'rating': 8.7,
                'views_count': 1900000,
                'movie_type': 'series',
                'trailer_url': 'https://www.youtube.com/watch?v=b9EkMc79ZSU',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BMDZkYmVhNjMtNWU4MC00MDQxLWE3MjYtZGMzZWI1ZjhlOWJmXkEyXkFqcGdeQXVyMTkxNjUyNQ@@._V1_FMjpg_UX1000_.jpg',
            },
            {
                'title': 'Черное зеркало',
                'slug': 'black-mirror',
                'description': 'Антология, исследующая темную сторону технологий и их влияние на общество. Каждая серия  отдельная история с разными персонажами.',
                'year': 2011,
                'duration': 60,
                'country': 'Великобритания, США',
                'director': 'Чарли Брукер',
                'rating': 8.8,
                'views_count': 1600000,
                'movie_type': 'series',
                'trailer_url': 'https://www.youtube.com/watch?v=jDiYGjp5iFg',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BYTM3YWVhMDMtNjczMy00NGEyLWJhZDctYjNhMTRkNDE0ZTI1XkEyXkFqcGdeQXVyMTkxNjUyNQ@@._V1_FMjpg_UX1000_.jpg',
            },
            {
                'title': 'Друзья',
                'slug': 'friends',
                'description': 'Жизнь, любовь и приключения шестерых друзей, живущих в Манхэттене. Комедия о взрослении, отношениях и поиске себя в большом городе.',
                'year': 1994,
                'duration': 22,
                'country': 'США',
                'director': 'Марта Кауфман, Дэвид Крейн',
                'rating': 8.9,
                'views_count': 2500000,
                'movie_type': 'series',
                'trailer_url': 'https://www.youtube.com/watch?v=hDNNmeeJs1Q',
                'poster_url': 'https://m.media-amazon.com/images/M/MV5BNDVkYjU0MzctMWRmZi00NTkxLTgwZWEtOWVhYjZlYjllYmU4XkEyXkFqcGdeQXVyNTA4NzY1MzY@._V1_FMjpg_UX1000_.jpg',
            },
        ]
        
        self.stdout.write('Создание фильмов и сериалов...')
        
        for movie_data in movies_data:
            # Удаляем poster_url из данных для Movie
            poster_url = movie_data.pop('poster_url', '')
            
            # Создаем фильм
            movie = Movie.objects.create(**movie_data)
            
            # Добавляем случайные категории
            movie_categories = random.sample(categories, random.randint(2, 4))
            movie.categories.set(movie_categories)
            
            self.stdout.write(f'Создан: {movie.title}')
            
            # Для сериалов создаем эпизоды
            if movie.movie_type == 'series':
                for season in range(1, random.randint(3, 6)):
                    for episode in range(1, random.randint(6, 12)):
                        Episode.objects.create(
                            movie=movie,
                            title=f'Эпизод {episode}',
                            season=season,
                            episode_number=episode,
                            video_file=f'/videos/{movie.slug}_s{season}e{episode}.mp4',
                            duration=random.randint(40, 60)
                        )
        
        self.stdout.write(self.style.SUCCESS('Успешно создано 10 фильмов/сериалов с категориями!'))
        
        # Создаем тестового пользователя
        if not User.objects.filter(username='testuser').exists():
            user = User.objects.create_user(
                username='testuser',
                email='test@example.com',
                password='testpassword123'
            )
            self.stdout.write(self.style.SUCCESS('Создан тестовый пользователь: testuser / testpassword123'))
