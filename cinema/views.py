from django.shortcuts import render, redirect
from django.http import HttpResponse

MOVIES_DATA = {
    'action': [
        {
            'id': 1,
            'title': 'Миссия невыполнима',
            'description': 'Агент Итан Хант и его команда берутся за самую опасную миссию.',
            'year': 2023,
            'rating': 8.1,
            'genre': 'Боевик',
            'image': 'movie1.jpg'
        },
        {
            'id': 2,
            'title': 'Джон Уик 4',
            'description': 'Джон Уик обнаруживает путь к победу над Правлением Кланов.',
            'year': 2023,
            'rating': 7.7,
            'genre': 'Боевик',
            'image': 'movie2.jpg'
        }
    ],
    'comedy': [
        {
            'id': 3,
            'title': 'Самый жаркий день',
            'description': 'Комедийная история о неудачливом музыканте.',
            'year': 2022,
            'rating': 6.9,
            'genre': 'Комедия',
            'image': 'movie3.jpg'
        }
    ],
    'drama': [
        {
            'id': 4,
            'title': 'Оппенгеймер',
            'description': 'История создания атомной бомбы Робертом Оппенгеймером.',
            'year': 2023,
            'rating': 8.6,
            'genre': 'Драма',
            'image': 'movie4.jpg'
        }
    ],
    'fantasy': [
        {
            'id': 5,
            'title': 'Дюна: Часть вторая',
            'description': 'Продолжение эпического путешествия Пола Атрейдеса.',
            'year': 2024,
            'rating': 8.8,
            'genre': 'Фантастика',
            'image': 'movie5.jpg'
        }
    ]
}

GENRES = [
    ('action', 'Боевик'),
    ('comedy', 'Комедия'),
    ('drama', 'Драма'),
    ('fantasy', 'Фантастика'),
]

LANGUAGES = [
    ('ru', 'Русский'),
    ('en', 'English'),
]

THEMES = [
    ('light', 'Светлая'),
    ('dark', 'Темная'),
]

def get_user_settings(request):
    return {
        'theme': request.COOKIES.get('theme', 'light'),
        'language': request.COOKIES.get('language', 'ru'),
        'favorite_genre': request.COOKIES.get('favorite_genre', 'action'),
        'last_visited': request.COOKIES.get('last_visited', 'home'),
    }

def index(request):
    user_settings = get_user_settings(request)
    
    if request.method == 'POST':
        theme = request.POST.get('theme')
        language = request.POST.get('language')
        favorite_genre = request.POST.get('favorite_genre')
        
        response = redirect('index')
        
        if theme:
            response.set_cookie('theme', theme, max_age=30*24*60*60)
        if language:
            response.set_cookie('language', language, max_age=30*24*60*60)
        if favorite_genre:
            response.set_cookie('favorite_genre', favorite_genre, max_age=30*24*60*60)
        
        response.set_cookie('last_visited', 'home', max_age=30*24*60*60)
        return response
    
    recommended_movies = MOVIES_DATA.get(user_settings['favorite_genre'], [])
    
    context = {
        'user_settings': user_settings,
        'genres': GENRES,
        'languages': LANGUAGES,
        'themes': THEMES,
        'recommended_movies': recommended_movies[:3],
    }
    
    response = render(request, 'cinema/index.html', context)
    response.set_cookie('last_visited', 'home', max_age=30*24*60*60)
    return response

def movies_by_genre(request, genre):
    user_settings = get_user_settings(request)
    movies = MOVIES_DATA.get(genre, [])
    
    context = {
        'user_settings': user_settings,
        'movies': movies,
        'current_genre': genre,
        'genres': GENRES,
    }
    
    response = render(request, 'cinema/movies.html', context)
    response.set_cookie('last_visited', f'movies_{genre}', max_age=30*24*60*60)
    return response

def movie_detail(request, movie_id):
    user_settings = get_user_settings(request)
    
    movie = None
    for genre_movies in MOVIES_DATA.values():
        for m in genre_movies:
            if m['id'] == movie_id:
                movie = m
                break
        if movie:
            break
    
    if not movie:
        return HttpResponse("Фильм не найден", status=404)
    
    context = {
        'user_settings': user_settings,
        'movie': movie,
    }
    
    response = render(request, 'cinema/movie_detail.html', context)
    response.set_cookie('last_visited', f'movie_{movie_id}', max_age=30*24*60*60)
    return response