# Hospital Recommendation System - India 🇮🇳

An intelligent web application that helps users find suitable hospitals in India based on symptoms, location, and preferences using AI-powered matching and real-time filtering.

## Features

### 🏥 Medical Intelligence
- **Symptom Analysis**: Natural language processing for symptom understanding
- **Disease-Specialty Mapping**: Automatically matches 50+ symptoms to medical departments
- **Emergency Detection**: Identifies critical conditions for immediate care

### 📍 Location Services
- **City Name Search**: Simply type an Indian city name (e.g., "Mumbai", "Delhi", "Bangalore")
- **Auto Location Detection**: Browser-based geolocation
- **Distance Calculation**: Real-time proximity measurements
- **Radius Filtering**: Customizable search areas (1-100 miles)

### ⭐ Smart Filtering
- **Rating System**: 1-5 star ratings with filtering options
- **Emergency Filter**: 24/7 emergency services toggle
- **Insurance Matching**: Indian insurance providers (Apollo Munich, Max Bupa, Star Health, etc.)
- **Wait Time Display**: Estimated treatment waiting periods

### 🎯 User Experience
- **Quick Search**: One-click buttons for common symptoms
- **City Autocomplete**: Smart suggestions as you type city names
- **Visual Hospital Cards**: Comprehensive facility information
- **Direct Contact**: Click-to-call functionality
- **Interactive Maps**: Links to Google Maps for directions

## Dataset

- **266 Hospitals** across **37 major Indian cities**
- Coverage: Mumbai, Delhi, Bangalore, Chennai, Hyderabad, Kolkata, Pune, and 30+ more cities
- All hospitals include specialties, ratings, emergency services, and insurance information

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Steps

1. **Clone or download this repository:**
   ```bash
   git clone <repository-url>
   cd hospital-recommender
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the application:**
   Open your web browser and go to: `http://localhost:5000`

## Usage

1. **Enter Symptoms**: Type your symptoms (e.g., "difficulty breathing", "fever", "chest pain")
2. **Select City**: Enter an Indian city name (e.g., "Mumbai", "Delhi", "Bangalore")
3. **Apply Filters** (optional): Set distance, rating, emergency services, insurance
4. **Find Hospitals**: Click "Find Hospitals" to get recommendations

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions to:
- Railway (Recommended - Easy & Free)
- Render (Free tier available)
- PythonAnywhere (Free tier)
- Heroku (Paid)
- Local network

**Quick Deploy to Railway:**
1. Push code to GitHub
2. Sign up at [railway.app](https://railway.app)
3. Click "New Project" → "Deploy from GitHub"
4. Done! Your app is live.

## Project Structure

```
hospital-recommender/
├── app.py                 # Flask backend application
├── hospitals.json         # Hospital database (266 Indian hospitals)
├── requirements.txt       # Python dependencies
├── Procfile              # For Heroku/Railway deployment
├── runtime.txt           # Python version
├── DEPLOYMENT.md         # Deployment guide
├── README.md             # This file
├── templates/
│   └── index.html        # Main HTML template
└── static/
    ├── css/
    │   └── style.css     # Stylesheet
    └── js/
        └── main.js       # Frontend JavaScript
```

## How It Works

### Recommendation Algorithm

The system uses a smart scoring algorithm:
1. **Specialty Match** (40%): Matches symptoms to hospital specialties
2. **Rating Score** (30%): Hospital star rating
3. **Distance Score** (30%): Proximity to user location
4. **Emergency Boost** (1.5x): Priority for critical conditions

### Symptom-Specialty Mapping

- Chest pain → Cardiology/Emergency
- Breathing problems → Pulmonology
- Headache → Neurology
- Fever → General Medicine
- Stomach pain → Gastroenterology
- And 45+ more mappings...

## Customization

### Adding More Hospitals

Run the generator script:
```bash
python generate_indian_hospitals.py
```

Or manually edit `hospitals.json` following the existing format.

## API Endpoints

- `GET /` - Main application
- `POST /api/recommend` - Get hospital recommendations
- `GET /api/cities` - Get list of available cities
- `GET /api/specialties` - Get list of medical specialties
- `GET /api/stats` - Get statistics about hospitals

## Technologies

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, JavaScript
- **Distance Calculation**: Haversine formula
- **Data Storage**: JSON file

## License

This project is open source and available for educational and commercial use.

## Support

For deployment help, see [DEPLOYMENT.md](DEPLOYMENT.md).

---

**Made for India 🇮🇳** - Helping people find the right hospital, faster.
