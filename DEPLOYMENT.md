# Deployment Guide - Hospital Recommendation System

This guide provides step-by-step instructions for deploying the Hospital Recommendation System to various platforms.

## Prerequisites

- Python 3.7+ installed locally
- Git installed
- A GitHub account (for most platforms)

---

## Option 1: Railway (Recommended - Easy & Free)

**Railway** offers a generous free tier and is very easy to use.

### Steps:

1. **Create Railway Account**
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub

2. **Deploy**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Connect your GitHub account
   - Select your repository
   - Railway will auto-detect Flask and deploy

3. **Add Environment Variables** (if needed)
   - In Railway dashboard, go to Variables tab
   - Add `PORT=5000` (usually auto-set)

4. **Your app will be live!**
   - Railway provides a URL like `your-app.railway.app`

---

## Option 2: Render (Free Tier Available)

**Render** offers free tier with some limitations.

### Steps:

1. **Create Render Account**
   - Go to [render.com](https://render.com)
   - Sign up with GitHub

2. **Create New Web Service**
   - Click "New" → "Web Service"
   - Connect your GitHub repository
   - Select your repository

3. **Configure Settings**
   - **Name**: `hospital-recommender`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
   - **Plan**: Free

4. **Deploy**
   - Click "Create Web Service"
   - Render will build and deploy automatically

5. **Your app will be live!**
   - URL format: `hospital-recommender.onrender.com`

**Note**: Free tier apps sleep after 15 minutes of inactivity (cold start).

---

## Option 3: PythonAnywhere (Free Tier Available)

**PythonAnywhere** is great for Python web apps.

### Steps:

1. **Sign Up**
   - Go to [pythonanywhere.com](https://www.pythonanywhere.com)
   - Create a free "Beginner" account

2. **Upload Files**
   - Go to Files tab
   - Upload all files from `hospital-recommender/` folder

3. **Create Web App**
   - Go to Web tab
   - Click "Add a new web app"
   - Select Flask
   - Choose Python version (3.10 recommended)
   - Enter path: `/home/yourusername/mysite/app.py`

4. **Configure WSGI**
   - Edit the WSGI file
   - Make sure it points to your `app.py`

5. **Reload Web App**
   - Click the green "Reload" button

6. **Your app will be live!**
   - URL format: `yourusername.pythonanywhere.com`

---

## Option 4: Heroku (Paid - Reliable)

**Heroku** is a popular platform (paid plans available).

### Steps:

1. **Install Heroku CLI**
   - Download from [heroku.com](https://devcenter.heroku.com/articles/heroku-cli)

2. **Login**
   ```bash
   heroku login
   ```

3. **Create Heroku App**
   ```bash
   cd hospital-recommender
   heroku create hospital-recommender-india
   ```

4. **Deploy**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

5. **Open App**
   ```bash
   heroku open
   ```

---

## Option 5: Local Deployment (For Testing)

For local access on your network:

1. **Run the app**
   ```bash
   cd hospital-recommender
   python app.py
   ```

2. **Access locally**
   - Open browser: `http://localhost:5000`

3. **For network access**
   - Find your IP: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)
   - Access from other devices: `http://YOUR_IP:5000`
   - Make sure firewall allows port 5000

---

## Option 6: GitHub Pages + Backend API (Advanced)

This requires separating frontend and backend.

1. **Deploy backend** to Railway/Render
2. **Update frontend** to point to backend URL
3. **Deploy frontend** to GitHub Pages or Netlify

---

## Important Files for Deployment

All these files are already created:
- ✅ `requirements.txt` - Python dependencies
- ✅ `Procfile` - Process file for platforms like Heroku/Railway
- ✅ `runtime.txt` - Python version (for Heroku)
- ✅ `.gitignore` - Git ignore file

---

## Quick Deployment Checklist

- [ ] All files committed to Git
- [ ] `requirements.txt` is up to date
- [ ] `hospitals.json` is included
- [ ] `Procfile` exists (for Heroku/Railway)
- [ ] Port configuration is set (uses `PORT` env variable)
- [ ] Debug mode is OFF (set to `False` in production)

---

## Post-Deployment

1. **Test the deployed app**
   - Visit the provided URL
   - Test symptom search
   - Test city search
   - Verify hospitals are loading

2. **Monitor**
   - Check logs in platform dashboard
   - Monitor for errors

3. **Update**
   - Make changes locally
   - Push to Git
   - Platform will auto-deploy (if connected)

---

## Troubleshooting

### App won't start
- Check logs in platform dashboard
- Verify `requirements.txt` has all dependencies
- Ensure `app.py` has correct port configuration

### Hospitals not loading
- Verify `hospitals.json` is uploaded
- Check file paths are correct
- Verify JSON is valid

### CORS errors
- Already configured with `flask-cors`
- Should work out of the box

---

## Recommended: Railway

**Why Railway?**
- ✅ Very easy setup
- ✅ Free tier available
- ✅ Auto-deploys from GitHub
- ✅ Good performance
- ✅ No credit card required for free tier

**Quick Start:**
1. Push code to GitHub
2. Sign up at railway.app
3. Click "New Project" → "Deploy from GitHub"
4. Done! Your app is live.

---

## Need Help?

Check the platform-specific documentation:
- [Railway Docs](https://docs.railway.app)
- [Render Docs](https://render.com/docs)
- [PythonAnywhere Docs](https://help.pythonanywhere.com)
- [Heroku Docs](https://devcenter.heroku.com)

