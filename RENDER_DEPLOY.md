# Deploying to Render - Streamlit App

## Render Deployment Settings

### Basic Settings
- **Name**: `hospital-recommender`
- **Language**: `Python 3`
- **Branch**: `main` (or your branch name)
- **Region**: Choose closest to you (Oregon US West is fine)
- **Root Directory**: Leave blank (unless app is in subdirectory)
- **Instance Type**: `Free` (for hobby projects)

### Build Command
```
pip install -r requirements.txt
```

### Start Command (IMPORTANT!)
```
streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

### Environment Variables
No environment variables needed for basic deployment.

## Important Notes

1. **Render requires Streamlit command** - Unlike Flask, Streamlit needs the full `streamlit run` command
2. **PORT variable** - Render automatically sets `$PORT`, so use `--server.port=$PORT`
3. **Address binding** - Use `--server.address=0.0.0.0` to allow external connections
4. **Free tier** - Apps sleep after 15 minutes of inactivity (cold start ~30 seconds)

## After Deployment

1. Render will build your app (takes 2-3 minutes)
2. Your app will be available at: `hospital-recommender.onrender.com`
3. First load after sleep takes ~30 seconds (cold start)

## Troubleshooting

### If you get "ModuleNotFoundError: streamlit"
- Check that `requirements.txt` contains `streamlit>=1.28.0`
- Verify build completed successfully

### If you get "FileNotFoundError: hospitals.json"
- Make sure `hospitals.json` is in your repository root
- Check that it's committed to GitHub

### If app shows white screen
- Check Render logs for errors
- Verify the Start Command is correct (must use `streamlit run`)
- Make sure `app.py` is a valid Streamlit app

## Alternative: Use Streamlit Cloud (Easier for Streamlit Apps)

If you want an easier deployment specifically for Streamlit:
1. Go to https://share.streamlit.io/
2. Connect your GitHub repository
3. Set main file to `app.py`
4. Deploy (takes 1-2 minutes)
5. No Start Command needed - Streamlit Cloud handles it automatically

