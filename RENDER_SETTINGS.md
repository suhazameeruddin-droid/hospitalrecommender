# Render Deployment Settings - Flask App

## ✅ Complete Render Form Settings

### Basic Settings
- **Name**: `hospital-recommender`
- **Language**: `Python 3`
- **Branch**: `main` (or your branch name)
- **Region**: `Oregon (US West)` (or closest to you)
- **Root Directory**: (Leave **EMPTY** - blank)
- **Instance Type**: `Free`

### Build Command
```
pip install -r requirements.txt
```

### Start Command (IMPORTANT!)
```
gunicorn app:app
```

**Explanation:**
- `gunicorn` - Production WSGI server for Flask
- `app:app` - First `app` is the filename (app.py), second `app` is the Flask instance variable

### Environment Variables
**None needed** for basic deployment. Leave empty.

---

## 📋 Complete Checklist

Copy and paste these exact values into Render:

1. ✅ **Name**: `hospital-recommender`
2. ✅ **Language**: `Python 3`
3. ✅ **Branch**: `main`
4. ✅ **Region**: `Oregon (US West)`
5. ✅ **Root Directory**: (leave blank/empty)
6. ✅ **Build Command**: `pip install -r requirements.txt`
7. ✅ **Start Command**: `gunicorn app:app`
8. ✅ **Instance Type**: `Free`
9. ✅ **Environment Variables**: (none)

---

## 🔍 Why This Works

- **gunicorn** is included in `requirements.txt`
- **app:app** points to your Flask app in `app.py`
- **PORT** is automatically set by Render (gunicorn uses it by default)
- **Flask app** is configured to use `0.0.0.0` host in production

---

## 🚀 After Deployment

1. Render will build your app (2-3 minutes)
2. Your app will be available at: `hospital-recommender.onrender.com`
3. First load after sleep takes ~30 seconds (free tier cold start)

---

## ⚠️ Troubleshooting

### Error: "ModuleNotFoundError: No module named 'gunicorn'"
- ✅ Fixed: Added `gunicorn==21.2.0` to `requirements.txt`

### Error: "No such file or directory: app.py"
- Check that `app.py` is in your repository root
- Check that Root Directory is **empty** (not set)

### Error: "Failed to bind to address"
- Gunicorn automatically uses Render's PORT variable
- Make sure Start Command is exactly: `gunicorn app:app`

### Error: "FileNotFoundError: hospitals.json"
- Make sure `hospitals.json` is in your repository
- Check that it's committed to GitHub

---

## ✅ Files Ready

Make sure these files are in your GitHub repository:
- ✅ `app.py` (Flask app)
- ✅ `requirements.txt` (with Flask, flask-cors, and gunicorn)
- ✅ `hospitals.json` (hospital database)
- ✅ `templates/index.html` (HTML template)
- ✅ `static/css/style.css` (CSS)
- ✅ `static/js/main.js` (JavaScript)

---

## 🎯 Quick Copy-Paste for Render

**Build Command:**
```
pip install -r requirements.txt
```

**Start Command:**
```
gunicorn app:app
```

That's it! Click "Deploy web service" after filling these in.

