# MovieFlix - Netflix-Style Movie Database 🎬

A Django project demonstrating **Many-to-Many (M2M) relationships** between movies and genres with a sleek Netflix-inspired dark theme, showcasing Django's powerful relationship management capabilities.

![Django](https://img.shields.io/badge/Django-4.2.7-green.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## � Table of Contents
- [Features](#-features)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Technologies](#-technologies)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Features

- ✅ **Many-to-Many Relationships**: Demonstrates Django's M2M field between Movies and Genres
- ✅ **Netflix-Inspired UI**: Dark theme with smooth animations and hover effects
- ✅ **Optimized Queries**: Uses `prefetch_related()` to prevent N+1 query problems
- ✅ **Admin Interface**: Custom admin with filter_horizontal for easy M2M management
- ✅ **Sample Data**: Pre-built script to populate database with 20+ movies
- ✅ **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- ✅ **Genre Statistics**: Shows movie counts per genre
- ✅ **Search & Filter**: Browse movies by genres

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git

### Step-by-Step Setup

1. **Clone the repository**
```bash
git clone https://github.com/YOUR-USERNAME/movieflix-django.git
cd movieflix-django
```

2. **Create virtual environment**
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Environment Configuration**
```bash
# Copy example environment file
copy .env.example .env  # Windows
# cp .env.example .env  # macOS/Linux

# Generate a new SECRET_KEY
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# Copy the output and paste it in .env file
```

5. **Setup database**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Create admin user**
```bash
python manage.py createsuperuser
# Follow prompts to create your admin account
```

7. **Load sample data (Optional)**
```bash
python create_sample_data.py
```

8. **Run development server**
```bash
python manage.py runserver 8006
```

9. **Access the application**
- **Website**: http://127.0.0.1:8006/
- **Admin Panel**: http://127.0.0.1:8006/admin/

## 💡 Usage

### Adding Movies and Genres

1. Access the admin panel at http://127.0.0.1:8006/admin/
2. Login with your superuser credentials
3. Add genres in the "Genres" section
4. Add movies and assign multiple genres using the filter_horizontal widget
5. View the movies on the main website

### Viewing Relationships

- **Homepage**: Browse all movies with their genres
- **Genre Detail**: Click on a genre to see all movies in that genre
- **Movie List**: See complete movie catalog with pagination

## 🎨 Netflix-Inspired Design Features

### Color Scheme
- **Primary Red**: #E50914 (Netflix signature red)
- **Dark Background**: #141414 (Netflix black)
- **Card Backgrounds**: #221f1f (Dark gray)
- **Accent Gray**: #333333
- **Text Gray**: #757575

### Visual Elements
- **Bebas Neue font** for the MovieFlix logo
- **Inter font** for clean, modern typography
- **Hover animations** with scale and glow effects
- **Custom scrollbar** matching Netflix theme
- **Gradient overlays** for hero sections
- **Card shadows** with red accent lighting

## 🎬 Many-to-Many Implementation

### Models (movies/models.py)
```python
class Genre(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
class Movie(models.Model):
    title = models.CharField(max_length=200)
    genres = models.ManyToManyField(
        Genre, 
        related_name='movies',  # Enables reverse lookup
        blank=True
    )
```

### Admin Interface (movies/admin.py)
```python
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    filter_horizontal = ('genres',)  # Easy M2M selection
    list_display = ('title', 'director', 'get_genres_display')
```

### Template Usage
```html
<!-- Forward relationship: movie → genres -->
{% for genre in movie.genres.all %}
    <span class="badge">{{ genre.name }}</span>
{% endfor %}

<!-- Reverse relationship: genre → movies -->
{% for movie in genre.movies.all %}
    <h5>{{ movie.title }}</h5>
{% endfor %}
```

### Optimized Queries (movies/views.py)
```python
# Prevent N+1 queries with prefetch_related
movies = Movie.objects.prefetch_related('genres')

# Reverse M2M lookup
movies_in_genre = genre.movies.all()
```

## 📊 Database Relationships

### Many-to-Many Table Structure
Django automatically creates a junction table:
```sql
movies_movie_genres:
- id (Primary Key)
- movie_id (Foreign Key → movies_movie.id)
- genre_id (Foreign Key → movies_genre.id)
```

### Example Data Relationships
```
Movie: "The Dark Knight"
└── Genres: Action, Crime, Drama

Genre: "Action"  
├── Movies: The Dark Knight
├── Movies: Iron Man
└── Movies: Mission Impossible

Genre: "Drama"
├── Movies: The Dark Knight
├── Movies: The Godfather
└── Movies: Forrest Gump
```

## 🎯 Learning Objectives

### 1. ManyToManyField Usage
- **Field definition**: `genres = models.ManyToManyField(Genre)`
- **Related name**: `related_name='movies'` for reverse lookup
- **Blank relationships**: `blank=True` allows movies without genres

### 2. Admin Customization
- **filter_horizontal**: Intuitive multi-select widget
- **Custom displays**: Show related object counts
- **Bulk operations**: Manage relationships efficiently

### 3. Query Optimization
- **prefetch_related()**: Reduce database queries
- **Forward queries**: `movie.genres.all()`
- **Reverse queries**: `genre.movies.all()`

### 4. Template Techniques
- **Relationship loops**: `{% for genre in movie.genres.all %}`
- **Empty handling**: `{% empty %}` for no relationships
- **Related data**: Access related objects in templates

## 🔍 Testing the Relationships

### 1. Add Genres (Admin)
1. Go to **Admin** → **Genres** → **Add Genre**
2. Create genres: "Action", "Comedy", "Drama", "Sci-Fi", "Horror"

### 2. Add Movies (Admin)
1. Go to **Admin** → **Movies** → **Add Movie**
2. Use **filter_horizontal** to select multiple genres
3. Example movies:
   - "The Dark Knight" → Action, Crime, Drama
   - "Guardians of the Galaxy" → Action, Comedy, Sci-Fi
   - "The Shining" → Horror, Drama

### 3. View Relationships (Website)
1. **Home page**: See movies with their genres
2. **Movie list**: All movies with genre badges
3. **Genre detail**: All movies in a specific genre

## 🎨 UI Features

### Bootstrap Integration
- **Responsive design** for all screen sizes
- **Genre badges** showing movie-genre relationships
- **Cards layout** for movie display
- **Navigation** between related content

### Interactive Elements
- **Genre filtering** by clicking genre badges
- **Statistics cards** showing relationship counts
- **Breadcrumb navigation** for genre browsing
- **Admin links** for easy content management

## 📈 Key Benefits Demonstrated

### 1. Data Integrity
- **No duplicate data**: Genres stored once, referenced multiple times
- **Relationship consistency**: Automatic referential integrity
- **Efficient storage**: Junction table handles relationships

### 2. Query Flexibility
- **Bidirectional access**: Access movies from genres and vice versa
- **Filtering capabilities**: Find movies by genre, genres by movie count
- **Aggregation support**: Count relationships, find popular genres

### 3. Admin Usability
- **Visual relationship management**: filter_horizontal widget
- **Bulk operations**: Select multiple genres easily
- **Relationship insights**: See counts and related objects

### 4. Scalability
- **Performance optimization**: prefetch_related() prevents N+1 queries
- **Maintainable code**: Clear separation of concerns
- **Extensible design**: Easy to add more relationships

## 🔧 Technical Details

### Dependencies
- **Django 4.2.7**: Latest LTS version
- **Python 3.8+**: Modern Python support
- **Bootstrap 5.1.3**: Responsive UI framework
- **SQLite**: Default database (production-ready alternatives available)

### Performance Considerations
- **prefetch_related()**: Optimizes M2M queries
- **Pagination**: Handles large datasets efficiently
- **Database indexing**: Automatic on foreign keys
- **Query optimization**: Minimal database hits

## 🎯 Next Steps

### Potential Enhancements
1. **Search functionality**: Find movies by genre or title
2. **User ratings**: Add user-movie relationships
3. **Movie details**: Extended information pages
4. **API endpoints**: REST API for mobile apps
5. **Advanced filtering**: Multiple genre combinations

### Production Considerations
1. **PostgreSQL**: Better M2M performance for large datasets
2. **Caching**: Redis for frequently accessed relationships
3. **Search engine**: Elasticsearch for complex queries
4. **CDN**: Static file optimization
5. **Monitoring**: Database query performance tracking

## 📚 Learning Resources

### Django Documentation
- [ManyToManyField Reference](https://docs.djangoproject.com/en/4.2/ref/models/fields/#manytomanyfield)
- [Model Relationships](https://docs.djangoproject.com/en/4.2/topics/db/models/#relationships)
- [Admin Customization](https://docs.djangoproject.com/en/4.2/ref/contrib/admin/)

### Best Practices
- **Use related_name**: Enables clear reverse lookups
- **Optimize queries**: Always use prefetch_related() for M2M
- **Admin widgets**: filter_horizontal for better UX
- **Template efficiency**: Minimize database calls in templates

---

## 🎉 Success!

You now have a fully functional Django application demonstrating Many-to-Many relationships! 

**Key Achievements:**
✅ **ManyToManyField** implementation with Genre ↔ Movie relationships  
✅ **filter_horizontal** admin widget for intuitive relationship management  
✅ **Forward and reverse** M2M queries in views and templates  
✅ **Optimized database queries** using prefetch_related()  
✅ **Bootstrap UI** showcasing relationship data beautifully  
✅ **Comprehensive templates** demonstrating `{% for genre in movie.genres.all %}`  

**Live Demo**: Visit http://127.0.0.1:8006/ to see Many-to-Many relationships in action!