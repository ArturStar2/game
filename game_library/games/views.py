# games/views.py

from django.shortcuts import render
from .models import Game
from django.db.models import Q

def game_list(request):
    """Jтображения списка всех игр и простого поиска."""
    games = Game.objects.all().order_by('title')
    query = request.GET.get('q')

    if query:
        games = games.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(developer__icontains=query)
        )

    context = {
        'games': games,
        'query': query,
    }
    return render(request, 'game_list.html', context)

def advanced_search(request):
    """Cтраницы расширенного поиска."""
    games = Game.objects.all().order_by('title')
    all_genres = Game.GENRE_CHOICES
    all_platforms = Game.PLATFORM_CHOICES

    title_query = request.GET.get('title')
    developer_query = request.GET.get('developer')
    genre_query = request.GET.get('genre')
    platform_query = request.GET.get('platform')
    release_year_query = request.GET.get('release_year')

    if title_query:
        games = games.filter(title__icontains=title_query)
    if developer_query:
        games = games.filter(developer__icontains=developer_query)
    if genre_query:
        games = games.filter(genre=genre_query)
    if platform_query:
        games = games.filter(platform=platform_query)
    if release_year_query:
        try:
            games = games.filter(release_date__year=int(release_year_query))
        except ValueError:
            pass

    context = {
        'games': games,
        'all_genres': all_genres,
        'all_platforms': all_platforms,
        'form_data': {
            'title': title_query,
            'developer': developer_query,
            'genre': genre_query,
            'platform': platform_query,
            'release_year': release_year_query,
        }
    }
    return render(request, 'advanced_search.html', context)