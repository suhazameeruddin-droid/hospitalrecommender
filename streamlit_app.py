import streamlit as st
import json
import math
import os
from typing import List

# Page configuration
st.set_page_config(
    page_title="Hospital Recommendation System - India",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Helpers to safely parse numeric inputs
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
@st.cache_data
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

@st.cache_data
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

# Main Streamlit App
def main():
    # Header
    st.title("🏥 Hospital Recommendation System - India")
    st.markdown("Find the best hospital in India based on your symptoms, location, and preferences")
    
    # Sidebar for filters
    with st.sidebar:
        st.header("⚙️ Filters")
        max_distance = st.slider("Max Distance (miles)", 1, 100, 50)
        min_rating = st.selectbox("Minimum Rating", [0.0, 3.0, 4.0, 4.5], format_func=lambda x: "Any Rating" if x == 0 else f"{x}+ Stars")
        emergency_only = st.checkbox("Emergency Services Only")
        
        # Get insurance options from hospitals
        hospitals = load_hospitals()
        insurance_options = set()
        for hospital in hospitals:
            if 'insurance_accepted' in hospital:
                insurance_options.update(hospital['insurance_accepted'])
        insurance_options = sorted(list(insurance_options))
        
        if insurance_options:
            insurance = st.selectbox("Insurance Provider", ["Any Insurance"] + insurance_options)
            insurance = None if insurance == "Any Insurance" else insurance
        else:
            insurance = None
        
        st.markdown("---")
        st.markdown("### 📊 Statistics")
        indian_hospitals = [h for h in hospitals if h.get('country') == 'India']
        cities = set()
        specialties = set()
        for hospital in indian_hospitals:
            if 'city' in hospital:
                cities.add(hospital['city'])
            if 'specialties' in hospital:
                specialties.update(hospital['specialties'])
        
        st.metric("Total Hospitals", len(indian_hospitals))
        st.metric("Cities Covered", len(cities))
        st.metric("Specialties", len(specialties))
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🔍 Search for Hospitals")
        
        # Symptoms input
        symptoms = st.text_area(
            "Describe Your Symptoms",
            placeholder="e.g., chest pain, fever, headache, difficulty breathing...",
            height=100
        )
        
        # Quick symptom buttons
        st.markdown("**Quick Select:**")
        quick_cols = st.columns(4)
        quick_symptoms = [
            ("chest pain", "💓"),
            ("fever", "🌡️"),
            ("headache", "🤕"),
            ("difficulty breathing", "🫁"),
            ("stomach pain", "🫀"),
            ("broken bone", "🦴"),
            ("pregnancy", "👶"),
            ("children", "👧")
        ]
        for idx, (symptom, emoji) in enumerate(quick_symptoms):
            with quick_cols[idx % 4]:
                if st.button(f"{emoji} {symptom.title()}", key=f"quick_{symptom}"):
                    symptoms = symptom
                    st.rerun()
    
    with col2:
        st.header("📍 Location")
        
        # Location input method
        location_method = st.radio(
            "Location Input Method",
            ["City Name", "Coordinates", "Use Demo Location"],
            index=0
        )
        
        user_lat = None
        user_lon = None
        city_name = None
        
        if location_method == "City Name":
            cities_list = get_cities_list()
            if cities_list:
                city_name = st.selectbox("Select City", [""] + cities_list)
            else:
                city_name = st.text_input("Enter City Name", placeholder="e.g., Mumbai, Delhi, Bangalore")
        elif location_method == "Coordinates":
            coord_col1, coord_col2 = st.columns(2)
            with coord_col1:
                user_lat = st.number_input("Latitude", value=19.0760, format="%.4f")
            with coord_col2:
                user_lon = st.number_input("Longitude", value=72.8777, format="%.4f")
        else:  # Demo location
            user_lat = 19.0760  # Mumbai
            user_lon = 72.8777
            st.info("📍 Using demo location: Mumbai, India")
    
    # Process location
    if city_name and city_name.strip():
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
    
    # Search button
    search_clicked = st.button("🔍 Find Hospitals", type="primary", use_container_width=True)
    
    # Perform search
    if search_clicked or (symptoms and user_lat is not None and user_lon is not None):
        if not symptoms:
            st.error("⚠️ Please enter your symptoms")
        elif user_lat is None or user_lon is None:
            st.error("⚠️ Please provide a valid location")
        else:
            with st.spinner("🔍 Finding hospitals..."):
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
                
                # Display results
                st.markdown("---")
                st.header("🏥 Search Results")
                
                # Specialty info
                if is_emergency:
                    st.error(f"🚨 **EMERGENCY** - Recommended Specialty: **{specialty}** - Seek immediate care!")
                else:
                    st.info(f"💊 Recommended Specialty: **{specialty}**")
                
                st.metric("Hospitals Found", len(recommendations))
                
                if not recommendations:
                    st.warning("No hospitals found. Try adjusting your filters or expanding your search radius.")
                    st.info("💡 **Tip:** Try searching for major Indian cities like Mumbai, Delhi, Bangalore, Chennai, Hyderabad, Kolkata, etc.")
                else:
                    # Display top 20 results
                    for idx, hospital in enumerate(recommendations[:20], 1):
                        with st.container():
                            # Hospital card
                            col1, col2, col3 = st.columns([3, 1, 1])
                            
                            with col1:
                                st.markdown(f"### {idx}. {hospital['name']}")
                                if hospital.get('emergency_services'):
                                    st.markdown("🚨 **24/7 Emergency Services**")
                                st.markdown(f"📍 {hospital['address']}")
                                if hospital.get('city'):
                                    st.markdown(f"🌍 {hospital['city']}")
                                st.markdown(f"📞 {hospital['phone']}")
                                if hospital.get('description'):
                                    st.markdown(f"*{hospital['description']}*")
                            
                            with col2:
                                # Rating
                                rating_stars = "⭐" * int(hospital['rating']) + ("½" if hospital['rating'] % 1 >= 0.5 else "")
                                st.metric("Rating", f"{hospital['rating']}/5.0")
                                st.markdown(f"{rating_stars}")
                                
                                # Distance
                                st.metric("Distance", f"{hospital['distance']} miles")
                            
                            with col3:
                                st.markdown(f"⏱️ Wait: {hospital.get('wait_time_minutes', 'N/A')} min")
                                st.markdown(f"🎯 Score: {hospital['relevance_score']:.2f}")
                            
                            # Specialties
                            specialty_tags = ", ".join([
                                f"**{spec}**" if spec == hospital['matched_specialty'] else spec
                                for spec in hospital.get('specialties', [])[:5]
                            ])
                            st.markdown(f"**Specialties:** {specialty_tags}")
                            
                            # Insurance
                            if hospital.get('insurance_accepted'):
                                insurance_list = ", ".join(hospital['insurance_accepted'][:5])
                                st.markdown(f"🛡️ **Insurance:** {insurance_list}")
                            
                            # Action buttons
                            action_col1, action_col2 = st.columns(2)
                            with action_col1:
                                st.markdown(f"[📞 Call: {hospital['phone']}](tel:{hospital['phone']})")
                            with action_col2:
                                maps_url = f"https://www.google.com/maps/search/?api=1&query={hospital['latitude']},{hospital['longitude']}"
                                st.markdown(f"[🗺️ Get Directions]({maps_url})")
                            
                            st.markdown("---")
    
    # Footer
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown("""
    This hospital recommendation system helps you find the best hospitals in India based on:
    - **Symptoms**: AI-powered symptom analysis matches you to the right medical specialty
    - **Location**: Find hospitals near you using city names or coordinates
    - **Preferences**: Filter by rating, distance, emergency services, and insurance
    - **Smart Ranking**: Hospitals are ranked by relevance score considering specialty match, rating, and distance
    """)
    st.markdown("**Made for India 🇮🇳** - Helping people find the right hospital, faster.")

if __name__ == '__main__':
    main()

