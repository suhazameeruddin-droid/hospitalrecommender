"""
Script to generate comprehensive global hospital dataset
"""
import json
import random

# Major cities with coordinates (latitude, longitude)
CITIES = {
    "San Francisco, USA": (37.7749, -122.4194),
    "New York, USA": (40.7128, -74.0060),
    "Los Angeles, USA": (34.0522, -118.2437),
    "Chicago, USA": (41.8781, -87.6298),
    "Houston, USA": (29.7604, -95.3698),
    "Miami, USA": (25.7617, -80.1918),
    "Boston, USA": (42.3601, -71.0589),
    "Seattle, USA": (47.6062, -122.3321),
    "London, UK": (51.5074, -0.1278),
    "Manchester, UK": (53.4808, -2.2426),
    "Birmingham, UK": (52.4862, -1.8904),
    "Edinburgh, UK": (55.9533, -3.1883),
    "Toronto, Canada": (43.6532, -79.3832),
    "Vancouver, Canada": (49.2827, -123.1207),
    "Montreal, Canada": (45.5017, -73.5673),
    "Sydney, Australia": (-33.8688, 151.2093),
    "Melbourne, Australia": (-37.8136, 144.9631),
    "Brisbane, Australia": (-27.4698, 153.0251),
    "Mumbai, India": (19.0760, 72.8777),
    "Delhi, India": (28.6139, 77.2090),
    "Bangalore, India": (12.9716, 77.5946),
    "Chennai, India": (13.0827, 80.2707),
    "Tokyo, Japan": (35.6762, 139.6503),
    "Osaka, Japan": (34.6937, 135.5023),
    "Singapore": (1.3521, 103.8198),
    "Dubai, UAE": (25.2048, 55.2708),
    "Paris, France": (48.8566, 2.3522),
    "Berlin, Germany": (52.5200, 13.4050),
    "Amsterdam, Netherlands": (52.3676, 4.9041),
    "Madrid, Spain": (40.4168, -3.7038),
    "Rome, Italy": (41.9028, 12.4964),
    "Stockholm, Sweden": (59.3293, 18.0686),
    "Copenhagen, Denmark": (55.6761, 12.5683),
    "Zurich, Switzerland": (47.3769, 8.5417),
    "Vienna, Austria": (48.2082, 16.3738),
    "Barcelona, Spain": (41.3851, 2.1734),
    "Prague, Czech Republic": (50.0755, 14.4378),
    "Athens, Greece": (37.9838, 23.7275),
    "Lisbon, Portugal": (38.7223, -9.1393),
    "Dublin, Ireland": (53.3498, -6.2603),
    "Brussels, Belgium": (50.8503, 4.3517),
    "Warsaw, Poland": (52.2297, 21.0122),
    "Budapest, Hungary": (47.4979, 19.0402),
    "Bucharest, Romania": (44.4268, 26.1025),
    "Sofia, Bulgaria": (42.6977, 23.3219),
    "Istanbul, Turkey": (41.0082, 28.9784),
    "Cairo, Egypt": (30.0444, 31.2357),
    "Johannesburg, South Africa": (-26.2041, 28.0473),
    "Cape Town, South Africa": (-33.9249, 18.4241),
    "Nairobi, Kenya": (-1.2921, 36.8219),
    "Lagos, Nigeria": (6.5244, 3.3792),
    "São Paulo, Brazil": (-23.5505, -46.6333),
    "Rio de Janeiro, Brazil": (-22.9068, -43.1729),
    "Buenos Aires, Argentina": (-34.6118, -58.3960),
    "Mexico City, Mexico": (19.4326, -99.1332),
    "Bogotá, Colombia": (4.7110, -74.0721),
    "Lima, Peru": (-12.0464, -77.0428),
    "Santiago, Chile": (-33.4489, -70.6693),
    "Caracas, Venezuela": (10.4806, -66.9036),
    "Lima, Peru": (-12.0464, -77.0428),
    "Bangkok, Thailand": (13.7563, 100.5018),
    "Kuala Lumpur, Malaysia": (3.1390, 101.6869),
    "Jakarta, Indonesia": (-6.2088, 106.8456),
    "Manila, Philippines": (14.5995, 120.9842),
    "Seoul, South Korea": (37.5665, 126.9780),
    "Beijing, China": (39.9042, 116.4074),
    "Shanghai, China": (31.2304, 121.4737),
    "Hong Kong": (22.3193, 114.1694),
    "Taipei, Taiwan": (25.0330, 121.5654),
    "Auckland, New Zealand": (-36.8485, 174.7633),
    "Wellington, New Zealand": (-41.2865, 174.7762),
}

# Hospital name prefixes and suffixes for variety
NAME_PREFIXES = [
    "City", "Central", "Memorial", "General", "Community", "Regional", "University",
    "Metropolitan", "Saint", "Mercy", "Hope", "Grace", "Victory", "Sunrise", "Park",
    "Valley", "Hill", "Riverside", "Summit", "Pine", "Oak", "Cedar", "Elm",
    "Royal", "Grand", "Premier", "Elite", "Pacific", "Atlantic", "National"
]

NAME_SUFFIXES = [
    "Hospital", "Medical Center", "Healthcare", "Health Center", "Medical Complex",
    "Hospital & Clinic", "Medical Institute", "Healthcare Center", "Health System"
]

# Medical specialties
ALL_SPECIALTIES = [
    "General Medicine", "Emergency Medicine", "Cardiology", "Neurology", "Orthopedics",
    "Pediatrics", "Obstetrics & Gynecology", "Pulmonology", "Gastroenterology",
    "Dermatology", "Ophthalmology", "ENT", "Psychiatry", "Oncology", "Urology",
    "Nephrology", "Endocrinology", "Rheumatology", "Hematology", "Immunology",
    "Anesthesiology", "Radiology", "Pathology", "Surgery", "Trauma"
]

# Insurance providers by region
INSURANCE_US = ["Blue Cross", "Aetna", "Cigna", "United Healthcare", "Medicare", "Medicaid", "Kaiser Permanente"]
INSURANCE_UK = ["NHS", "BUPA", "AXA PPP", "Vitality", "Aviva"]
INSURANCE_CANADA = ["OHIP", "MSP", "AHCIP", "Blue Cross Canada", "Sun Life"]
INSURANCE_AUSTRALIA = ["Medicare Australia", "Bupa", "Medibank", "HCF", "NIB"]
INSURANCE_INDIA = ["Apollo", "Max Bupa", "Star Health", "ICICI Lombard", "HDFC Ergo"]
INSURANCE_OTHER = ["International Insurance", "Travel Insurance", "Private Insurance"]

def get_insurance_for_city(city):
    """Get appropriate insurance providers based on city location"""
    if ", USA" in city:
        return random.sample(INSURANCE_US, random.randint(2, 5))
    elif ", UK" in city:
        return random.sample(INSURANCE_UK, random.randint(2, 4))
    elif ", Canada" in city:
        return random.sample(INSURANCE_CANADA, random.randint(2, 4))
    elif ", Australia" in city:
        return random.sample(INSURANCE_AUSTRALIA, random.randint(2, 4))
    elif ", India" in city:
        return random.sample(INSURANCE_INDIA, random.randint(2, 4))
    else:
        return random.sample(INSURANCE_OTHER + INSURANCE_US[:2], random.randint(2, 4))

def generate_hospital_name(city_name):
    """Generate a realistic hospital name"""
    prefix = random.choice(NAME_PREFIXES)
    suffix = random.choice(NAME_SUFFIXES)
    
    # Sometimes use city name
    if random.random() < 0.3:
        city_short = city_name.split(",")[0]
        return f"{city_short} {prefix} {suffix}"
    else:
        return f"{prefix} {suffix}"

def generate_address(city_name, lat, lon):
    """Generate a realistic address"""
    street_numbers = [str(random.randint(100, 9999))]
    street_names = [
        "Main Street", "Oak Avenue", "Park Boulevard", "First Street", "Second Avenue",
        "Highway", "River Road", "Mountain Drive", "Valley Lane", "Cedar Street",
        "Elm Street", "Maple Avenue", "Pine Road", "Sunset Boulevard", "Spring Street"
    ]
    
    street = f"{random.choice(street_numbers)} {random.choice(street_names)}"
    return f"{street}, {city_name}"

def generate_phone(city_name):
    """Generate phone number with area code"""
    # Simple format: varies by country
    if ", USA" in city_name or ", Canada" in city_name:
        return f"({random.randint(200, 999)}) {random.randint(100, 999)}-{random.randint(1000, 9999)}"
    elif ", UK" in city_name:
        return f"+44 {random.randint(20, 29)} {random.randint(1000, 9999)} {random.randint(1000, 9999)}"
    elif ", Australia" in city_name:
        return f"+61 {random.randint(2, 9)} {random.randint(1000, 9999)} {random.randint(1000, 9999)}"
    elif ", India" in city_name:
        return f"+91 {random.randint(11, 99)} {random.randint(1000, 9999)} {random.randint(1000, 9999)}"
    else:
        return f"+{random.randint(1, 99)} {random.randint(10, 99)} {random.randint(100, 999)} {random.randint(1000, 9999)}"

def generate_hospitals():
    """Generate comprehensive hospital dataset"""
    hospitals = []
    hospital_id = 1
    
    for city_name, (lat, lon) in CITIES.items():
        # Generate 3-6 hospitals per city
        num_hospitals = random.randint(3, 6)
        
        for _ in range(num_hospitals):
            # Add some random offset to coordinates (within city bounds)
            offset_lat = random.uniform(-0.05, 0.05)
            offset_lon = random.uniform(-0.05, 0.05)
            
            hospital = {
                "id": hospital_id,
                "name": generate_hospital_name(city_name),
                "address": generate_address(city_name, lat + offset_lat, lon + offset_lon),
                "phone": generate_phone(city_name),
                "latitude": round(lat + offset_lat, 6),
                "longitude": round(lon + offset_lon, 6),
                "city": city_name,
                "country": city_name.split(",")[-1].strip(),
                "rating": round(random.uniform(3.5, 5.0), 1),
                "specialties": random.sample(ALL_SPECIALTIES, random.randint(3, 8)),
                "emergency_services": random.random() < 0.8,  # 80% have emergency
                "insurance_accepted": get_insurance_for_city(city_name),
                "wait_time_minutes": random.randint(10, 60),
                "description": f"Modern healthcare facility providing comprehensive medical services in {city_name}"
            }
            
            hospitals.append(hospital)
            hospital_id += 1
    
    return hospitals

if __name__ == "__main__":
    hospitals = generate_hospitals()
    
    print(f"Generated {len(hospitals)} hospitals from {len(CITIES)} cities worldwide")
    
    with open('hospitals.json', 'w', encoding='utf-8') as f:
        json.dump(hospitals, f, indent=2, ensure_ascii=False)
    
    print("Dataset saved to hospitals.json")
    
    # Print statistics
    countries = {}
    for h in hospitals:
        country = h['country']
        countries[country] = countries.get(country, 0) + 1
    
    print(f"\nHospitals by country:")
    for country, count in sorted(countries.items(), key=lambda x: x[1], reverse=True):
        print(f"  {country}: {count}")

