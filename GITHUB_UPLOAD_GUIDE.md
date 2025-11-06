# 🚀 Complete GitHub Upload Guide for MovieFlix Project

## ⚠️ IMPORTANT: Security Checklist Before Upload

### 🔒 Things to NEVER Upload to GitHub:
- ❌ Secret keys (Django SECRET_KEY)
- ❌ Database files (db.sqlite3)
- ❌ Environment variables (.env files)
- ❌ Virtual environment folders (venv/)
- ❌ __pycache__ folders
- ❌ Personal credentials
- ❌ API keys or passwords

---

## 📝 Step-by-Step Upload Process

### **STEP 1: Prepare Your Local Project**

#### 1.1 Open PowerShell and Navigate to Project
```powershell
cd "c:\django internal\6. Movie Database (Many-to-Many)"
```

#### 1.2 Create Virtual Environment
```powershell
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# You should see (venv) at the start of your prompt
```

#### 1.3 Install Dependencies in Virtual Environment
```powershell
# Install required packages
pip install django python-decouple

# Create requirements.txt
pip freeze > requirements.txt
```

#### 1.4 Create .env File for Local Development
```powershell
# Copy the example file
copy .env.example .env

# Generate a new SECRET_KEY
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated key and edit `.env` file:
```env
SECRET_KEY=paste-your-generated-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

#### 1.5 Test Everything Works
```powershell
# Run migrations
python manage.py migrate

# Run server
python manage.py runserver 8006
```

Open http://127.0.0.1:8006/ to verify it works.

---

### **STEP 2: Verify Security Files**

#### 2.1 Check .gitignore Exists
```powershell
# List files to verify .gitignore exists
dir -Force
```

You should see:
- `.gitignore` ✅
- `.env.example` ✅
- `.env` (this should NOT be uploaded)
- `requirements.txt` ✅

#### 2.2 Verify .gitignore Content
```powershell
# View .gitignore
type .gitignore
```

Make sure it includes:
```
db.sqlite3
.env
venv/
__pycache__/
```

#### 2.3 Delete Sensitive Data (if any)
```powershell
# Remove database (it will be recreated by others)
del db.sqlite3

# Remove cache folders
Get-ChildItem -Include __pycache__ -Recurse -Force | Remove-Item -Force -Recurse
```

---

### **STEP 3: Initialize Git Repository**

#### 3.1 Check Git Installation
```powershell
# Verify git is installed
git --version
```

If not installed, download from: https://git-scm.com/download/win

#### 3.2 Configure Git (First Time Only)
```powershell
# Set your name
git config --global user.name "Your Name"

# Set your email
git config --global user.email "your.email@example.com"
```

#### 3.3 Initialize Git in Project
```powershell
# Initialize git repository
git init

# Check status
git status
```

You should see files listed but NOT:
- ❌ db.sqlite3
- ❌ .env
- ❌ venv/
- ❌ __pycache__/

#### 3.4 Add Files to Git
```powershell
# Add all files (respecting .gitignore)
git add .

# Check what will be committed
git status
```

#### 3.5 Make First Commit
```powershell
git commit -m "Initial commit: MovieFlix - Django Many-to-Many Movie Database"
```

---

### **STEP 4: Create GitHub Repository**

#### 4.1 Go to GitHub
1. Open browser: https://github.com/new
2. Login to your GitHub account

#### 4.2 Fill Repository Details
```
Repository name: movieflix-django
Description: Netflix-inspired movie database built with Django demonstrating Many-to-Many relationships
```

#### 4.3 Repository Settings
- ✅ **Public** (so others can see it)
- ❌ **Do NOT** check "Initialize this repository with a README"
- ❌ **Do NOT** add .gitignore (you already have it)
- ❌ **Do NOT** choose a license yet

#### 4.4 Click "Create Repository"

---

### **STEP 5: Push Code to GitHub**

#### 5.1 Copy Commands from GitHub
GitHub will show you commands. Use these:

```powershell
# Add GitHub as remote origin (replace YOUR-USERNAME)
git remote add origin https://github.com/YOUR-USERNAME/movieflix-django.git

# Verify remote was added
git remote -v
```

#### 5.2 Rename Branch to Main (if needed)
```powershell
# Check current branch
git branch

# Rename to main if it's 'master'
git branch -M main
```

#### 5.3 Push to GitHub
```powershell
# Push code to GitHub
git push -u origin main
```

You may be prompted to login to GitHub. Enter your credentials.

#### 5.4 Verify Upload
1. Go to: https://github.com/YOUR-USERNAME/movieflix-django
2. You should see all your files!

---

### **STEP 6: Configure GitHub Repository**

#### 6.1 Add Topics (Tags)
1. Click the ⚙️ gear icon next to "About"
2. Add topics:
   - `django`
   - `python`
   - `many-to-many`
   - `netflix-clone`
   - `movie-database`
   - `django-orm`
   - `web-development`
3. Click "Save changes"

#### 6.2 Add Description
In the same "About" section:
```
Netflix-inspired movie database demonstrating Django Many-to-Many relationships with beautiful dark UI
```

#### 6.3 Update Website (Optional)
If you deploy it later, add the URL here.

---

### **STEP 7: Add License (Optional)**

#### 7.1 Create License File
1. In GitHub repository, click "Add file" → "Create new file"
2. Type filename: `LICENSE`
3. Click "Choose a license template"
4. Select: **MIT License**
5. Click "Review and submit"
6. Click "Commit new file"

#### 7.2 Pull Changes Locally
```powershell
git pull origin main
```

---

### **STEP 8: Add Screenshots (Optional but Recommended)**

#### 8.1 Take Screenshots
1. Run your server: `python manage.py runserver 8006`
2. Take screenshots of:
   - Homepage
   - Movie list
   - Genre detail page
   - Admin panel

#### 8.2 Create Screenshots Folder
```powershell
# Create folder
mkdir screenshots

# Add screenshots there (drag and drop)
```

#### 8.3 Update README with Screenshots
Add to README.md:
```markdown
## 📸 Screenshots

### Homepage
![Homepage](screenshots/homepage.png)

### Movie List
![Movie List](screenshots/movie-list.png)

### Admin Panel
![Admin](screenshots/admin.png)
```

#### 8.4 Commit and Push Screenshots
```powershell
git add screenshots/
git add README.md
git commit -m "Add screenshots to README"
git push origin main
```

---

### **STEP 9: Verify Everything is Secure**

#### 9.1 Check GitHub Repository
Go to your repository and verify:
- ✅ No `db.sqlite3` file visible
- ✅ No `.env` file visible
- ✅ No `venv/` folder visible
- ✅ `.env.example` is visible ✓
- ✅ `.gitignore` is visible ✓
- ✅ `requirements.txt` is visible ✓

#### 9.2 Test Cloning (as a new user would)
```powershell
# Open new PowerShell window
cd C:\temp

# Clone your repository
git clone https://github.com/YOUR-USERNAME/movieflix-django.git
cd movieflix-django

# Follow SETUP_GUIDE.md to verify it works
```

---

### **STEP 10: Future Updates**

#### 10.1 Making Changes
```powershell
# After making changes to code
git add .
git commit -m "Describe your changes here"
git push origin main
```

#### 10.2 Common Git Commands
```powershell
# Check status
git status

# View commit history
git log --oneline

# Pull latest changes
git pull origin main

# Create a new branch
git checkout -b feature-name

# Switch back to main
git checkout main
```

---

## ✅ Final Checklist Before Publishing

- [ ] Virtual environment created (`venv/`)
- [ ] `.gitignore` file includes sensitive files
- [ ] `.env.example` created (without real secrets)
- [ ] `.env` file created locally (NOT uploaded)
- [ ] `requirements.txt` generated
- [ ] Database deleted before upload
- [ ] README.md updated with proper instructions
- [ ] SETUP_GUIDE.md created
- [ ] Git initialized and committed
- [ ] GitHub repository created
- [ ] Code pushed to GitHub
- [ ] Repository is Public
- [ ] Topics/tags added
- [ ] Description added
- [ ] No sensitive data in repository
- [ ] LICENSE file added
- [ ] Screenshots added (optional)

---

## 🎯 Quick Reference Commands

### Local Development
```powershell
# Activate venv
venv\Scripts\activate

# Install packages
pip install -r requirements.txt

# Run server
python manage.py runserver 8006

# Deactivate venv
deactivate
```

### Git Operations
```powershell
# Status
git status

# Add all changes
git add .

# Commit
git commit -m "Your message"

# Push
git push origin main

# Pull
git pull origin main
```

---

## 🆘 Troubleshooting

### Problem: "git: command not found"
**Solution**: Install Git from https://git-scm.com/download/win

### Problem: Files showing that should be ignored
**Solution**: 
```powershell
# Remove from git cache
git rm --cached db.sqlite3
git rm --cached .env
git commit -m "Remove sensitive files"
git push origin main
```

### Problem: Uploaded SECRET_KEY by accident
**Solution**:
1. Generate new SECRET_KEY immediately
2. Update .env file
3. Remove old key from git history (complex - ask for help)
4. Consider repository as compromised

### Problem: Can't push to GitHub
**Solution**:
```powershell
# Check remote
git remote -v

# Re-add remote
git remote set-url origin https://github.com/YOUR-USERNAME/movieflix-django.git
```

---

## 🎉 Congratulations!

Your project is now on GitHub and ready to share with the world!

**Repository URL**: `https://github.com/YOUR-USERNAME/movieflix-django`

Share this link in your:
- LinkedIn post
- Resume
- Portfolio website
- Job applications

---

## 📱 Next Steps

1. **Deploy to Production** (Heroku, PythonAnywhere, Railway)
2. **Add CI/CD** (GitHub Actions)
3. **Add Tests** (Django TestCase)
4. **Add More Features** (Search, Ratings, User Reviews)
5. **Star the Repository** ⭐ (for visibility)

---

**Author**: [Your Name]  
**Date**: November 6, 2025  
**Project**: MovieFlix Django M2M Database
