from django.db import models
from django.urls import reverse


class Genre(models.Model):
    """
    Model to represent movie genres (e.g., Comedy, Sci-Fi, Drama).
    """
    name = models.CharField(
        max_length=100, 
        unique=True,
        help_text="Genre name (e.g., Comedy, Sci-Fi, Drama)"
    )
    description = models.TextField(
        blank=True,
        help_text="Optional description of the genre"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = "Genre"
        verbose_name_plural = "Genres"
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('movies:movie_list')


class Movie(models.Model):
    """
    Model to represent movies with Many-to-Many relationship to genres.
    """
    title = models.CharField(
        max_length=200,
        help_text="Movie title"
    )
    description = models.TextField(
        blank=True,
        help_text="Movie description or plot summary"
    )
    release_year = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Year the movie was released"
    )
    director = models.CharField(
        max_length=100,
        blank=True,
        help_text="Movie director"
    )
    # Many-to-Many relationship with Genre
    genres = models.ManyToManyField(
        Genre,
        blank=True,
        related_name='movies',
        help_text="Select one or more genres for this movie"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['title']
        verbose_name = "Movie"
        verbose_name_plural = "Movies"
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('movies:movie_list')
    
    def get_genres_display(self):
        """
        Return a string of all genres separated by commas.
        """
        return ", ".join([genre.name for genre in self.genres.all()])
    
    def get_year_display(self):
        """
        Return formatted year or 'Unknown' if not set.
        """
        return str(self.release_year) if self.release_year else "Unknown"
