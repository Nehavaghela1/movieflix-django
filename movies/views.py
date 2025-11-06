from django.shortcuts import render
from django.views.generic import ListView
from django.db.models import Count
from .models import Movie, Genre


class MovieListView(ListView):
    """
    ListView to display all movies with their genres.
    """
    model = Movie
    template_name = 'movies/movie_list.html'
    context_object_name = 'movies'
    paginate_by = 10  # Show 10 movies per page
    
    def get_queryset(self):
        """
        Optimize query to include genres with prefetch_related.
        """
        return Movie.objects.prefetch_related('genres').order_by('title')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_movies'] = Movie.objects.count()
        context['total_genres'] = Genre.objects.count()
        
        # Get genre statistics
        context['genre_stats'] = Genre.objects.annotate(
            movie_count=Count('movies')
        ).order_by('-movie_count')[:5]  # Top 5 genres by movie count
        
        return context


def home_view(request):
    """
    Home page view showing recent movies and statistics.
    """
    recent_movies = Movie.objects.prefetch_related('genres').order_by('-created_at')[:6]
    total_movies = Movie.objects.count()
    total_genres = Genre.objects.count()
    
    # Get popular genres (top 3 by movie count)
    popular_genres = Genre.objects.annotate(
        movie_count=Count('movies')
    ).order_by('-movie_count')[:3]
    
    # Get movies without genres
    movies_without_genres = Movie.objects.filter(genres__isnull=True).count()
    
    context = {
        'recent_movies': recent_movies,
        'total_movies': total_movies,
        'total_genres': total_genres,
        'popular_genres': popular_genres,
        'movies_without_genres': movies_without_genres,
    }
    return render(request, 'movies/home.html', context)


def genre_detail_view(request, genre_id):
    """
    View to show all movies in a specific genre.
    Demonstrates reverse Many-to-Many relationship lookup.
    """
    from django.shortcuts import get_object_or_404
    
    genre = get_object_or_404(Genre, id=genre_id)
    
    # Get all movies in this genre using reverse M2M relationship
    movies = genre.movies.prefetch_related('genres').order_by('-created_at')
    
    # Get statistics for this genre
    earliest_movie = movies.filter(release_year__isnull=False).order_by('release_year').first()
    latest_movie = movies.filter(release_year__isnull=False).order_by('-release_year').first()
    
    # Get other genres for navigation (exclude current genre)
    other_genres = Genre.objects.annotate(
        movie_count=Count('movies')
    ).exclude(id=genre.id).order_by('-movie_count')[:8]
    
    context = {
        'genre': genre,
        'movies': movies,
        'movie_count': movies.count(),
        'earliest_movie': earliest_movie,
        'latest_movie': latest_movie,
        'other_genres': other_genres,
    }
    return render(request, 'movies/genre_detail.html', context)
