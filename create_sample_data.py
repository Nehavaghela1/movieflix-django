"""
Sample data creation script for Movie Database (Many-to-Many)
Run this script to populate the database with sample movies and genres
to demonstrate Many-to-Many relationships.
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'movie_project.settings')
django.setup()

from movies.models import Genre, Movie

def create_sample_data():
    """Create sample genres and movies with Many-to-Many relationships."""
    
    print("Creating sample data for Movie Database...")
    
    # Create Genres
    genres_data = [
        {
            'name': 'Action',
            'description': 'High-energy films with intense sequences, fights, and adventure.'
        },
        {
            'name': 'Comedy',
            'description': 'Light-hearted films designed to entertain and amuse audiences.'
        },
        {
            'name': 'Drama',
            'description': 'Serious films that focus on character development and emotional themes.'
        },
        {
            'name': 'Sci-Fi',
            'description': 'Science fiction films exploring futuristic concepts and technology.'
        },
        {
            'name': 'Horror',
            'description': 'Films intended to frighten, unsettle, and create suspense.'
        },
        {
            'name': 'Romance',
            'description': 'Films focused on love stories and romantic relationships.'
        },
        {
            'name': 'Thriller',
            'description': 'Suspenseful films that keep audiences on the edge of their seats.'
        }
    ]
    
    genres = {}
    for genre_data in genres_data:
        genre, created = Genre.objects.get_or_create(
            name=genre_data['name'],
            defaults={'description': genre_data['description']}
        )
        genres[genre.name] = genre
        if created:
            print(f"✓ Created genre: {genre.name}")
        else:
            print(f"→ Genre already exists: {genre.name}")
    
    # Create Movies with Many-to-Many relationships
    movies_data = [
        {
            'title': 'The Dark Knight',
            'description': 'Batman faces the Joker in this gripping superhero film.',
            'director': 'Christopher Nolan',
            'release_year': 2008,
            'genres': ['Action', 'Drama', 'Thriller']
        },
        {
            'title': 'Guardians of the Galaxy',
            'description': 'A group of intergalactic criminals must pull together to stop a fanatical warrior.',
            'director': 'James Gunn',
            'release_year': 2014,
            'genres': ['Action', 'Comedy', 'Sci-Fi']
        },
        {
            'title': 'The Shining',
            'description': 'A family heads to an isolated hotel where a sinister presence influences the father.',
            'director': 'Stanley Kubrick',
            'release_year': 1980,
            'genres': ['Horror', 'Thriller', 'Drama']
        },
        {
            'title': 'Blade Runner 2049',
            'description': 'A young blade runner discovers a secret that could plunge society into chaos.',
            'director': 'Denis Villeneuve',
            'release_year': 2017,
            'genres': ['Sci-Fi', 'Drama', 'Thriller']
        },
        {
            'title': 'The Grand Budapest Hotel',
            'description': 'The adventures of a legendary concierge and his protégé at a famous hotel.',
            'director': 'Wes Anderson',
            'release_year': 2014,
            'genres': ['Comedy', 'Drama']
        },
        {
            'title': 'Mad Max: Fury Road',
            'description': 'In a post-apocalyptic wasteland, Max teams up with Furiosa to escape a tyrant.',
            'director': 'George Miller',
            'release_year': 2015,
            'genres': ['Action', 'Thriller', 'Sci-Fi']
        },
        {
            'title': 'La La Land',
            'description': 'A jazz musician and an aspiring actress fall in love in Los Angeles.',
            'director': 'Damien Chazelle',
            'release_year': 2016,
            'genres': ['Romance', 'Drama', 'Comedy']
        },
        {
            'title': 'John Wick',
            'description': 'An ex-hitman comes out of retirement to track down the gangsters who killed his dog.',
            'director': 'Chad Stahelski',
            'release_year': 2014,
            'genres': ['Action', 'Thriller']
        },
        {
            'title': 'Get Out',
            'description': 'A young African-American visits his white girlfriend\'s parents for the weekend.',
            'director': 'Jordan Peele',
            'release_year': 2017,
            'genres': ['Horror', 'Thriller', 'Drama']
        },
        {
            'title': 'Spider-Man: Into the Spider-Verse',
            'description': 'Miles Morales becomes Spider-Man and meets other Spider-People from different dimensions.',
            'director': 'Bob Persichetti',
            'release_year': 2018,
            'genres': ['Action', 'Comedy', 'Sci-Fi']
        }
    ]
    
    for movie_data in movies_data:
        # Extract genres from movie data
        movie_genres = movie_data.pop('genres')
        
        # Create or get the movie
        movie, created = Movie.objects.get_or_create(
            title=movie_data['title'],
            defaults=movie_data
        )
        
        if created:
            print(f"✓ Created movie: {movie.title}")
            
            # Add Many-to-Many relationships
            for genre_name in movie_genres:
                if genre_name in genres:
                    movie.genres.add(genres[genre_name])
                    print(f"  → Added genre: {genre_name}")
        else:
            print(f"→ Movie already exists: {movie.title}")
    
    # Print statistics
    print("\n" + "="*50)
    print("SAMPLE DATA CREATION COMPLETE!")
    print("="*50)
    print(f"Total Genres: {Genre.objects.count()}")
    print(f"Total Movies: {Movie.objects.count()}")
    
    print("\nGenre Statistics:")
    for genre in Genre.objects.all():
        movie_count = genre.movies.count()
        print(f"  {genre.name}: {movie_count} movies")
    
    print("\nMany-to-Many Relationships Created:")
    for movie in Movie.objects.prefetch_related('genres'):
        genre_names = [g.name for g in movie.genres.all()]
        print(f"  {movie.title} → {', '.join(genre_names)}")
    
    print(f"\n🎬 Visit http://127.0.0.1:8006/ to see the Many-to-Many relationships in action!")
    print(f"🔧 Admin: http://127.0.0.1:8006/admin/ (admin/admin123)")

if __name__ == '__main__':
    create_sample_data()