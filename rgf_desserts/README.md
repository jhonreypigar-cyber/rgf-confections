# RGF Confection's — Django Website
## Full Setup Guide

---

## 📁 Project Structure

```
rgf_desserts/
├── manage.py
├── requirements.txt
├── .env.example          ← Copy this to .env
├── .gitignore
├── rgf_desserts/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── website/
    ├── migrations/
    ├── templates/website/
    │   ├── base.html
    │   ├── index.html        ← Homepage
    │   ├── packages.html     ← Full package details
    │   ├── gallery.html
    │   ├── reviews.html
    │   ├── contact.html      ← Inquiry form
    │   ├── about.html
    │   ├── owner.html
    │   ├── owner_login.html  ← Hidden login
    │   ├── dashboard.html    ← Owner only
    │   ├── manage_inquiries.html
    │   └── manage_gallery.html
    ├── static/
    │   ├── css/main.css
    │   ├── js/main.js
    │   └── images/           ← Your original images
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    └── admin.py
```

---

## 🚀 Quick Setup (Step by Step)

### Step 1 — Install Python
Download Python 3.12 from: https://www.python.org
> ✔ During install: CHECK "Add Python to PATH"

### Step 2 — Open Terminal / Command Prompt
Navigate to the `rgf_desserts` folder:
```bash
cd path/to/rgf_desserts
```

### Step 3 — Create Virtual Environment
```bash
python -m venv .venv
```

Activate it:
- **Windows:** `.\.venv\Scripts\Activate`
- **Mac/Linux:** `source .venv/bin/activate`

### Step 4 — Install Requirements
```bash
pip install -r requirements.txt
```

### Step 5 — Set Up Environment File
```bash
copy .env.example .env
```
Then open `.env` and change the SECRET_KEY to something long and random.

### Step 6 — Run Migrations (Create Database)
```bash
python manage.py migrate
```

### Step 7 — Create Owner (Admin) Account
```bash
python manage.py createsuperuser
```
Enter your username, email, and a strong password.

### Step 8 — Run the Website
```bash
python manage.py runserver
```

Open in browser: **http://127.0.0.1:8000**

---

## 🔐 Accessing the Owner Dashboard

The Login link is hidden in the footer (small text "Owner Login").

- URL: http://127.0.0.1:8000/owner/login/
- Use the superuser account you created in Step 7
- Dashboard: http://127.0.0.1:8000/owner/dashboard/

From the dashboard you can:
- View and manage all client inquiries
- Upload and manage gallery photos
- Access the full Django admin panel

---

## 📋 Pages Overview

| Page | URL | Access |
|------|-----|--------|
| Homepage | / | Public |
| Packages | /packages/ | Public |
| Gallery | /gallery/ | Public |
| Reviews | /reviews/ | Public |
| Contact/Inquiry | /contact/ | Public |
| About Us | /about/ | Public |
| Owner Profile | /owner-profile/ | Public |
| Owner Login | /owner/login/ | Owner |
| Dashboard | /owner/dashboard/ | Owner only |
| Manage Inquiries | /owner/inquiries/ | Owner only |
| Manage Gallery | /owner/gallery/ | Owner only |
| Admin Panel | /admin/ | Owner only |

---

## 🖼️ Adding Gallery Images

**Method 1 — Through Dashboard (Recommended)**
1. Login at /owner/login/
2. Go to Dashboard → Manage Gallery
3. Upload images, mark as "Featured" to show on homepage

**Method 2 — Through Admin Panel**
Go to /admin/ → Gallery Images → Add

---

## 📬 Viewing Client Inquiries

1. Login to dashboard
2. Click "Manage Inquiries"
3. New inquiries are marked with a red "New" badge
4. Opening the page marks all as read

---

## 🌐 Deployment (Free Options)

### Railway (Recommended for beginners)
1. Create account at https://railway.app
2. Connect your GitHub repo
3. Add environment variables (SECRET_KEY, DEBUG=False)
4. Deploy!

### PythonAnywhere
1. Create account at https://www.pythonanywhere.com
2. Upload your project files
3. Set up a web app with Django
4. Good for beginners

### Before Deploying — Set in .env:
```
DEBUG=False
SECRET_KEY=your-very-long-random-key
```

---

## 🔒 Security Features Included

- ✔ CSRF protection on all forms
- ✔ Django authentication for owner pages
- ✔ @login_required decorator on all dashboard views
- ✔ Staff-only access check (non-staff users redirected even if logged in)
- ✔ Owner login link hidden from main navigation (only in footer)
- ✔ Secret key stored in .env file (not in code)
- ✔ .gitignore prevents .env from being committed

---

## 📱 Responsive Design

The website is fully responsive:
- Desktop: Full layout with sidebar, grids
- Tablet: Adjusted grids and layouts
- Mobile: Hamburger menu, single column layout

---

## ❓ Common Issues

**"No module named django"**
→ Make sure your virtual environment is activated

**Images not showing**
→ Run `python manage.py collectstatic`

**Login not working**
→ Make sure you created a superuser with `createsuperuser`
→ The user must be is_staff=True (superusers are automatically staff)

**Port already in use**
→ Use: `python manage.py runserver 8080`
