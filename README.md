# 🏠 BT Real Estate (BTRE)

BT Real Estate is a Django-based real estate listing platform that allows users to view available property listings, contact realtors, and manage their listings through an admin interface.

---

## 📁 Project Structure

```
btre_project/
├── accounts/               # User authentication logic
├── btre/                  # Core project settings and URLs
├── contacts/              # Handles user inquiries (Contact model)
├── listings/              # Property listings (Listing model)
├── realtors/              # Realtor profiles (Realtor model)
├── pages/                 # Static pages (home, about)
├── media/                 # Uploaded media files (images)
├── static/                # Static files (CSS, JS, images)
├── templates/             # HTML templates
│   └── base.html          # Base layout
├── manage.py              # Django management script
├── db.sqlite3             # SQLite DB (or change to PostgreSQL/MySQL)
└── requirements.txt       # Python dependencies
```

---

## 🚀 Features

- Full CRUD for property listings via Django admin
- Image uploads for property photos and realtor profiles
- User inquiry form with CSRF protection
- Realtor management via admin panel
- Filtered listings on the homepage
- Pagination and human-readable prices
- Fully responsive frontend using Bootstrap
- Custom admin branding
- **Database seeding with sample data**

---

## ⚙️ Setup Instructions

Follow these steps to set up the project locally.

### 1. 📦 Clone the repository

```bash
git clone https://github.com/JOHNKARANJA0/btre_project.git
cd btre_project
```

### 2. 🐍 Create and activate a virtual environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**To verify your virtual environment is active:**
- Your terminal prompt should show `(venv)` at the beginning
- Run `which python` (macOS/Linux) or `where python` (Windows) to confirm you're using the virtual environment's Python

### 3. 📚 Install dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is missing, create it with these dependencies:
```bash
pip install django pillow
pip freeze > requirements.txt
```

### 4. 🛠️ Make and apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. 👨‍💼 Create a superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to set username, email, and password.

**Verify your `settings.py` contains:**
```python
import os

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
```

**Verify your main `urls.py` contains:**
```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # your other URL patterns here
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### 6. 🌱 Database seeding

**Run the seed command to populate your database:**
```bash
python manage.py seed_data
```

This will create:
- 5 sample realtors
- 15 sample property listings
- 5 sample contact inquiries

### 7. ▶️ Run the development server

```bash
python manage.py runserver
```

**Access your application:**
- **Main site:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **Admin panel:** [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)

---

## 🔧 Development Workflow

### Daily Development Setup
1. **Activate virtual environment:**
   ```bash
   # macOS/Linux
   source venv/bin/activate
   
   # Windows
   venv\Scripts\activate
   ```

2. **Start development server:**
   ```bash
   python manage.py runserver
   ```

### Making Changes
1. **After modifying models:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```


2. **Reset database with fresh seed data:**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py seed_data
   ```

---



## 🚨 Troubleshooting

### Virtual Environment Issues
- **Virtual environment not activating:** Make sure you're in the project directory and using the correct activation command for your OS
- **Commands not found:** Ensure your virtual environment is activated (you should see `(venv)` in your terminal prompt)

### Database Issues
- **Migration errors:** Try `python manage.py migrate --run-syncdb`
- **Database locked:** Make sure no other Django processes are running

### Import Errors in Seed Command
- Verify your app names match the import paths in `seed_data.py`
- Ensure all apps are listed in `INSTALLED_APPS` in `settings.py`

---

## 🎯 Next Steps

1. **Customize the frontend** - Modify templates and static files
2. **Add more features** - Implement user authentication, favorites, etc.
3. **Deploy to production** - Set up on platforms like Heroku, DigitalOcean, or AWS
4. **Add testing** - Write unit and integration tests
5. **Optimize performance** - Add caching, optimize database queries

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

---

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Ensure your virtual environment is activated
3. Verify all dependencies are installed
4. Check that your Django version is compatible

For additional help, please open an issue in the repository.