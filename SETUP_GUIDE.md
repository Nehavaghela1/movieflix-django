# Setup Guide for MovieFlix

## Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git (for cloning the repository)

## Installation Steps

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR-USERNAME/movieflix-django.git
cd movieflix-django
```

### 2. Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Configuration
```bash
# Copy the example environment file
copy .env.example .env  # Windows
# OR
cp .env.example .env    # macOS/Linux

# Edit .env file and add your SECRET_KEY
# Generate a new secret key with:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Database Setup
```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
# Follow the prompts to create admin account
```

### 7. Load Sample Data (Optional)
```bash
python create_sample_data.py
```

### 8. Run Development Server
```bash
python manage.py runserver 8006
```

### 9. Access the Application
- **Main Site**: http://127.0.0.1:8006/
- **Admin Panel**: http://127.0.0.1:8006/admin/

## Deactivating Virtual Environment
```bash
deactivate
```

## Troubleshooting

### Issue: Module not found
**Solution**: Make sure virtual environment is activated and dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Database errors
**Solution**: Delete db.sqlite3 and run migrations again
```bash
del db.sqlite3  # Windows
rm db.sqlite3   # macOS/Linux
python manage.py migrate
```

### Issue: Static files not loading
**Solution**: Collect static files
```bash
python manage.py collectstatic
```

## Project Structure
```
movieflix-django/
├── movie_project/          # Project settings
├── movies/                 # Main app
├── templates/              # HTML templates
├── manage.py              # Django management script
├── create_sample_data.py  # Sample data generator
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # Project documentation
```

## Contributing
Feel free to submit issues and pull requests!

## License
This project is open source and available under the MIT License.
