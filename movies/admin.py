from django.contrib import admin
from .models import Genre, Movie


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    """
    Admin interface for Genre model.
    """
    list_display = ('name', 'movie_count', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    
    # Custom ordering
    ordering = ['name']
    
    # How many genres to show per page
    list_per_page = 25
    
    def movie_count(self, obj):
        """
        Display the number of movies in this genre.
        """
        return obj.movies.count()
    
    movie_count.short_description = 'Movies Count'


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    """
    Admin interface for Movie model with filter_horizontal for genres.
    """
    list_display = ('title', 'director', 'release_year', 'genres_display', 'created_at')
    list_filter = ('release_year', 'genres', 'created_at')
    search_fields = ('title', 'director', 'description')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'created_at'
    
    # Use filter_horizontal for Many-to-Many field (genres)
    filter_horizontal = ('genres',)
    
    # Alternative: use filter_vertical
    # filter_vertical = ('genres',)
    
    # Custom ordering - newest first
    ordering = ['-created_at']
    
    # How many movies to show per page
    list_per_page = 20
    
    # Fields to display in the form
    fields = (
        'title',
        'description', 
        'release_year',
        'director',
        'genres',
        ('created_at', 'updated_at'),
    )
    
    def genres_display(self, obj):
        """
        Display genres as a comma-separated string in the admin list.
        """
        return obj.get_genres_display() or "No genres"
    
    genres_display.short_description = 'Genres'
    
    # Add custom actions
    actions = ['mark_as_classic']
    
    def mark_as_classic(self, request, queryset):
        """
        Custom admin action example.
        """
        classic_genre, created = Genre.objects.get_or_create(name='Classic')
        for movie in queryset:
            movie.genres.add(classic_genre)
        
        self.message_user(
            request,
            f'Added "Classic" genre to {queryset.count()} movie(s).'
        )
    
    mark_as_classic.short_description = "Mark selected movies as Classic"
