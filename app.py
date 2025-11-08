from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import json
import math
import os
from typing import List

app = Flask(__name__)
CORS(app)

# Helpers to safely parse numeric inputs coming from UI
def _coerce_float(value, default):
    try:
        if value is None or (isinstance(value, str) and value.strip() == ''):
            return float(default)
        return float(value)
    except (TypeError, ValueError):
        return float(default)


# Indian cities to coordinates mapping (for city search)
CITY_COORDINATES = {
    # Major Indian cities
    "mumbai": (19.0760, 72.8777),
    "delhi": (28.6139, 77.2090),
    "bangalore": (12.9716, 77.5946),
    "hyderabad": (17.3850, 78.4867),
    "chennai": (13.0827, 80.2707),
    "kolkata": (22.5726, 88.3639),
    "pune": (18.5204, 73.8567),
    "ahmedabad": (23.0225, 72.5714),
    "jaipur": (26.9124, 75.7873),
    "surat": (21.1702, 72.8311),
    "lucknow": (26.8467, 80.9462),
    "kanpur": (26.4499, 80.3319),
    "nagpur": (21.1458, 79.0882),
    "indore": (22.7196, 75.8577),
    "thane": (19.2183, 72.9781),
    "bhopal": (23.2599, 77.4126),
    "visakhapatnam": (17.6868, 83.2185),
    "patna": (25.5941, 85.1376),
    "vadodara": (22.3072, 73.1812),
    "ghaziabad": (28.6692, 77.4538),
    "ludhiana": (30.9010, 75.8573),
    "agra": (27.1767, 78.0081),
    "nashik": (19.9975, 73.7898),
    "faridabad": (28.4089, 77.3178),
    "meerut": (28.9845, 77.7064),
    "rajkot": (22.3039, 70.8022),
    "varanasi": (25.3176, 82.9739),
    "srinagar": (34.0837, 74.7973),
    "amritsar": (31.6340, 74.8723),
    "chandigarh": (30.7333, 76.7794),
    "coimbatore": (11.0168, 76.9558),
    "vijayawada": (16.5062, 80.6480),
    "jodhpur": (26.2389, 73.0243),
    "madurai": (9.9252, 78.1198),
    "raipur": (21.2514, 81.6296),
    "kochi": (9.9312, 76.2673),
    "guwahati": (26.1445, 91.7362),
}

def _candidate_hospital_paths() -> List[str]:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    cwd = os.getcwd()
    return [
        os.path.join(base_dir, 'hospitals.json'),
        os.path.join(cwd, 'hospitals.json'),
        os.path.join(base_dir, 'data', 'hospitals.json'),
    ]

# Load hospital data
def load_hospitals():
    """Load hospitals from JSON, trying several common locations."""
    last_err = None
    for path in _candidate_hospital_paths():
        try:
            if os.path.exists(path):
                with open(path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data if isinstance(data, list) else []
        except Exception as err:
            last_err = err
            continue
    # If we reach here, file was not read successfully
    return []

def get_city_coordinates(city_name):
    """Get coordinates from city name"""
    city_lower = city_name.lower().strip()
    # Try exact match
    if city_lower in CITY_COORDINATES:
        return CITY_COORDINATES[city_lower]
    
    # Try partial match
    for city, coords in CITY_COORDINATES.items():
        if city in city_lower or city_lower in city:
            return coords
    
    return None

def get_cities_list():
    """Get list of all cities from hospital data"""
    hospitals = load_hospitals()
    cities = set()
    for hospital in hospitals:
        if 'city' in hospital:
            cities.add(hospital['city'])
    return sorted(list(cities))

# Symptom to specialty mapping
SYMPTOM_SPECIALTY_MAP = {
    # Emergency/Critical
    "chest pain": "Emergency Medicine",
    "heart attack": "Cardiology",
    "stroke": "Neurology",
    "difficulty breathing": "Pulmonology",
    "severe bleeding": "Emergency Medicine",
    "unconscious": "Emergency Medicine",
    
    # Common conditions
    "fever": "General Medicine",
    "headache": "Neurology",
    "stomach pain": "Gastroenterology",
    "nausea": "Gastroenterology",
    "vomiting": "Gastroenterology",
    "diarrhea": "Gastroenterology",
    "cough": "Pulmonology",
    "sore throat": "ENT",
    "ear pain": "ENT",
    "eye problems": "Ophthalmology",
    "skin rash": "Dermatology",
    "back pain": "Orthopedics",
    "joint pain": "Orthopedics",
    "urinary problems": "Urology",
    "pregnancy": "Obstetrics & Gynecology",
    "menstrual problems": "Obstetrics & Gynecology",
    "anxiety": "Psychiatry",
    "depression": "Psychiatry",
    "diabetes": "Endocrinology",
    "high blood pressure": "Cardiology",
    "kidney problems": "Nephrology",
    "cancer": "Oncology",
    "children": "Pediatrics",
    "broken bone": "Orthopedics",
    "sports injury": "Orthopedics"
}

def calculate_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two coordinates using Haversine formula"""
    R = 3959  # Earth radius in miles
    
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    
    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(dlon / 2) ** 2)
    c = 2 * math.asin(math.sqrt(a))
    
    return R * c

def get_specialty_from_symptoms(symptoms_text):
    """Map symptoms to medical specialty"""
    symptoms_lower = symptoms_text.lower()
    
    # Check for emergency keywords first
    emergency_keywords = ["chest pain", "heart attack", "stroke", "unconscious", "severe bleeding"]
    if any(keyword in symptoms_lower for keyword in emergency_keywords):
        return "Emergency Medicine", True
    
    # Check symptom mapping
    for symptom, specialty in SYMPTOM_SPECIALTY_MAP.items():
        if symptom in symptoms_lower:
            return specialty, False
    
    return "General Medicine", False

def recommend_hospitals(symptoms, user_lat, user_lon, max_distance=50, min_rating=0, 
                        emergency_only=False, insurance=None):
    """Main recommendation algorithm - Only returns Indian hospitals"""
    hospitals = load_hospitals()
    if not hospitals:
        return []
    
    specialty, is_emergency = get_specialty_from_symptoms(symptoms)
    
    # Filter hospitals (only Indian hospitals)
    filtered = []
    for hospital in hospitals:
        # Ensure only Indian hospitals are included
        if hospital.get('country', '') != 'India':
            continue
        # Distance filter - calculate distance in miles
        try:
            distance = calculate_distance(user_lat, user_lon, 
                                         hospital['latitude'], hospital['longitude'])
        except (KeyError, TypeError):
            continue
            
        if distance > max_distance:
            continue
        
        # Rating filter
        if hospital['rating'] < min_rating:
            continue
        
        # Emergency filter
        if emergency_only and not hospital.get('emergency_services', False):
            continue
        
        # Insurance filter
        if insurance and insurance not in hospital.get('insurance_accepted', []):
            continue
        
        # Calculate relevance score
        specialty_match = 1.0 if specialty in hospital.get('specialties', []) else 0.5
        rating_score = hospital['rating'] / 5.0
        distance_score = 1.0 / (1.0 + distance / 10.0)  # Normalized distance score
        
        # Priority boost for emergency
        emergency_boost = 1.5 if (is_emergency and hospital.get('emergency_services', False)) else 1.0
        
        score = (specialty_match * 0.4 + rating_score * 0.3 + distance_score * 0.3) * emergency_boost
        
        filtered.append({
            **hospital,
            'distance': round(distance, 2),
            'relevance_score': score,
            'matched_specialty': specialty
        })
    
    # Sort by relevance score (descending)
    filtered.sort(key=lambda x: x['relevance_score'], reverse=True)
    
    return filtered

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/recommend', methods=['POST'])
def api_recommend():
    data = request.json
    
    symptoms = data.get('symptoms', '')
    max_distance = _coerce_float(data.get('max_distance', 50), 50)
    min_rating = _coerce_float(data.get('min_rating', 0), 0)
    emergency_only = data.get('emergency_only', False)
    insurance = data.get('insurance', None)
    # Normalize insurance filter coming from UI defaults
    if isinstance(insurance, str) and insurance.strip().lower() in {"any", "any insurance", "all", "none"}:
        insurance = None
    
    # Handle location input - can be city name or coordinates
    city_name = data.get('city', '').strip()
    user_lat = data.get('latitude', None)
    user_lon = data.get('longitude', None)
    
    # If city name provided, try to get coordinates
    if city_name:
        coords = get_city_coordinates(city_name)
        if coords:
            user_lat, user_lon = coords
        else:
            # Search in hospital data for matching city
            hospitals = load_hospitals()
            for hospital in hospitals:
                if 'city' in hospital and city_name.lower() in hospital['city'].lower():
                    user_lat = hospital['latitude']
                    user_lon = hospital['longitude']
                    break
    
    # Validate coordinates
    if user_lat is None or user_lon is None:
        return jsonify({
            'error': 'Location not found. Please enter a valid city name or coordinates.',
            'recommendations': [],
            'total_found': 0
        }), 400
    
    user_lat = float(user_lat)
    user_lon = float(user_lon)
    
    # Try with provided filters first
    recommendations = recommend_hospitals(
        symptoms, user_lat, user_lon, max_distance, 
        min_rating, emergency_only, insurance
    )
    
    # Tiered fallback: widen radius and relax filters progressively
    if not recommendations:
        fallback_radii = [max(300.0, max_distance), 1000.0, 10000.0]
        for radius in fallback_radii:
            recommendations = recommend_hospitals(
                symptoms, user_lat, user_lon, radius,
                0.0, False, None
            )
            if recommendations:
                break
    
    specialty, is_emergency = get_specialty_from_symptoms(symptoms)
    
    return jsonify({
        'recommendations': recommendations[:20],  # Top 20 results
        'specialty': specialty,
        'is_emergency': is_emergency,
        'total_found': len(recommendations),
        'location_used': {'latitude': user_lat, 'longitude': user_lon}
    })

@app.route('/api/specialties', methods=['GET'])
def api_specialties():
    specialties = list(set(SYMPTOM_SPECIALTY_MAP.values()))
    return jsonify({'specialties': sorted(specialties)})

@app.route('/api/cities', methods=['GET'])
def api_cities():
    """Get list of available cities"""
    cities = get_cities_list()
    return jsonify({'cities': cities})

@app.route('/api/stats', methods=['GET'])
def api_stats():
    """Get statistics about Indian hospitals"""
    hospitals = load_hospitals()
    # Filter only Indian hospitals
    indian_hospitals = [h for h in hospitals if h.get('country') == 'India']
    cities = set()
    specialties = set()
    for hospital in indian_hospitals:
        if 'city' in hospital:
            cities.add(hospital['city'])
        if 'specialties' in hospital:
            specialties.update(hospital['specialties'])
    
    return jsonify({
        'total_hospitals': len(indian_hospitals),
        'total_cities': len(cities),
        'total_specialties': len(specialties),
        'country': 'India'
    })

@app.route('/api/debug-data', methods=['GET'])
def api_debug_data():
    """Report where the backend is looking for hospitals.json and existence."""
    candidates = _candidate_hospital_paths()
    exists = [os.path.exists(p) for p in candidates]
    return jsonify({
        'candidates': candidates,
        'exists': exists
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
