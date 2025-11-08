"""
Script to generate comprehensive Indian hospitals dataset
"""
import json
import random

# Major Indian cities with coordinates (latitude, longitude)
INDIAN_CITIES = {
    "Mumbai, Maharashtra": (19.0760, 72.8777),
    "Delhi, Delhi": (28.6139, 77.2090),
    "Bangalore, Karnataka": (12.9716, 77.5946),
    "Hyderabad, Telangana": (17.3850, 78.4867),
    "Chennai, Tamil Nadu": (13.0827, 80.2707),
    "Kolkata, West Bengal": (22.5726, 88.3639),
    "Pune, Maharashtra": (18.5204, 73.8567),
    "Ahmedabad, Gujarat": (23.0225, 72.5714),
    "Jaipur, Rajasthan": (26.9124, 75.7873),
    "Surat, Gujarat": (21.1702, 72.8311),
    "Lucknow, Uttar Pradesh": (26.8467, 80.9462),
    "Kanpur, Uttar Pradesh": (26.4499, 80.3319),
    "Nagpur, Maharashtra": (21.1458, 79.0882),
    "Indore, Madhya Pradesh": (22.7196, 75.8577),
    "Thane, Maharashtra": (19.2183, 72.9781),
    "Bhopal, Madhya Pradesh": (23.2599, 77.4126),
    "Visakhapatnam, Andhra Pradesh": (17.6868, 83.2185),
    "Patna, Bihar": (25.5941, 85.1376),
    "Vadodara, Gujarat": (22.3072, 73.1812),
    "Ghaziabad, Uttar Pradesh": (28.6692, 77.4538),
    "Ludhiana, Punjab": (30.9010, 75.8573),
    "Agra, Uttar Pradesh": (27.1767, 78.0081),
    "Nashik, Maharashtra": (19.9975, 73.7898),
    "Faridabad, Haryana": (28.4089, 77.3178),
    "Meerut, Uttar Pradesh": (28.9845, 77.7064),
    "Rajkot, Gujarat": (22.3039, 70.8022),
    "Varanasi, Uttar Pradesh": (25.3176, 82.9739),
    "Srinagar, Jammu and Kashmir": (34.0837, 74.7973),
    "Amritsar, Punjab": (31.6340, 74.8723),
    "Chandigarh, Chandigarh": (30.7333, 76.7794),
    "Coimbatore, Tamil Nadu": (11.0168, 76.9558),
    "Vijayawada, Andhra Pradesh": (16.5062, 80.6480),
    "Jodhpur, Rajasthan": (26.2389, 73.0243),
    "Madurai, Tamil Nadu": (9.9252, 78.1198),
    "Raipur, Chhattisgarh": (21.2514, 81.6296),
    "Kochi, Kerala": (9.9312, 76.2673),
    "Guwahati, Assam": (26.1445, 91.7362),
}

# Hospital name prefixes and suffixes for Indian hospitals
NAME_PREFIXES = [
    "Apollo", "Fortis", "Max", "Narayana", "Manipal", "Wockhardt", "Yashoda",
    "AIIMS", "Sankara", "SIMS", "Sri Ramachandra", "Ganga", "Gleneagles",
    "Columbia Asia", "Cloudnine", "Rainbow", "Baby Memorial", "Amrita",
    "Krishna", "Shri", "Sri", "City", "Central", "Memorial", "General",
    "Community", "Regional", "Metropolitan", "Premier", "Elite", "KIMS",
    "Care", "L V Prasad", "Indira Gandhi", "Tata Memorial", "JIPMER"
]

NAME_SUFFIXES = [
    "Hospital", "Medical Center", "Healthcare", "Health Center", "Medical Complex",
    "Hospital & Clinic", "Medical Institute", "Healthcare Center", "Multi Specialty Hospital",
    "Super Specialty Hospital", "Nursing Home", "Eye Institute", "Heart Institute"
]

# Medical specialties
ALL_SPECIALTIES = [
    "General Medicine", "Emergency Medicine", "Cardiology", "Neurology", "Orthopedics",
    "Pediatrics", "Obstetrics & Gynecology", "Pulmonology", "Gastroenterology",
    "Dermatology", "Ophthalmology", "ENT", "Psychiatry", "Oncology", "Urology",
    "Nephrology", "Endocrinology", "Rheumatology", "Hematology", "Immunology",
    "Anesthesiology", "Radiology", "Pathology", "Surgery", "Trauma", "Ayurveda",
    "Homeopathy", "Unani"
]

# Indian insurance providers
INDIAN_INSURANCE = [
    "Apollo Munich", "Max Bupa", "Star Health", "ICICI Lombard", "HDFC Ergo",
    "Bajaj Allianz", "Reliance General", "Future Generali", "Oriental Insurance",
    "New India Assurance", "National Insurance", "United India Insurance",
    "Bharti AXA", "Tata AIG", "SBI General", "Universal Sompo", "IFFCO Tokio",
    "Religare Health", "Cigna TTK", "Care Health"
]

def generate_hospital_name():
    """Generate a realistic Indian hospital name"""
    if random.random() < 0.4:  # 40% chance of using a known brand
        return random.choice([
            f"{random.choice(['Apollo', 'Fortis', 'Max', 'Narayana', 'Manipal', 'Wockhardt'])} {random.choice(['Hospital', 'Medical Center', 'Healthcare'])}",
            f"{random.choice(['AIIMS', 'SIMS', 'KIMS'])} {random.choice(['Hospital', 'Medical Center'])}",
        ])
    else:
        prefix = random.choice(NAME_PREFIXES)
        suffix = random.choice(NAME_SUFFIXES)
        if prefix == suffix:
            return f"{prefix} {random.choice(['Hospital', 'Medical Center'])}"
        return f"{prefix} {suffix}"

def generate_address(city_name, lat, lon):
    """Generate a realistic Indian address"""
    street_numbers = [str(random.randint(1, 999))]
    street_names = [
        "MG Road", "Brigade Road", "Park Street", "Nehru Road", "Gandhi Road",
        "Rajpath", "Ring Road", "Outer Ring Road", "Inner Ring Road", "Main Road",
        "Station Road", "College Road", "Hospital Road", "Medical College Road",
        "Near Bus Stand", "Airport Road", "Highway Road", "Civil Lines"
    ]
    
    areas = [
        "Andheri", "Bandra", "Powai", "Malad", "Goregaon", "Vile Parle",
        "Connaught Place", "Karol Bagh", "Rohini", "Dwarka", "Vasant Kunj",
        "Indiranagar", "Koramangala", "Whitefield", "Electronic City",
        "Secunderabad", "Hitech City", "Gachibowli", "Banjara Hills",
        "Adyar", "T Nagar", "Anna Nagar", "Velachery", "Tambaram"
    ]
    
    if random.random() < 0.6:
        street = f"{random.choice(street_numbers)}, {random.choice(street_names)}"
    else:
        area = random.choice(areas)
        street = f"{random.choice(street_numbers)}, {random.choice(street_names)}, {area}"
    
    return f"{street}, {city_name}"

def generate_phone():
    """Generate Indian phone number"""
    # Indian format: +91 XX XXXX XXXX
    area_code = random.choice([
        "11", "22", "33", "44", "80", "124", "40", "79", "141", "161"
    ])
    return f"+91 {area_code} {random.randint(1000, 9999)} {random.randint(1000, 9999)}"

def generate_hospitals():
    """Generate comprehensive Indian hospitals dataset"""
    hospitals = []
    hospital_id = 1
    
    for city_name, (lat, lon) in INDIAN_CITIES.items():
        # Generate 5-10 hospitals per city (more for major cities)
        if city_name in ["Mumbai, Maharashtra", "Delhi, Delhi", "Bangalore, Karnataka", 
                         "Hyderabad, Telangana", "Chennai, Tamil Nadu", "Kolkata, West Bengal"]:
            num_hospitals = random.randint(8, 12)
        else:
            num_hospitals = random.randint(5, 8)
        
        for _ in range(num_hospitals):
            # Add some random offset to coordinates (within city bounds)
            offset_lat = random.uniform(-0.08, 0.08)
            offset_lon = random.uniform(-0.08, 0.08)
            
            hospital = {
                "id": hospital_id,
                "name": generate_hospital_name(),
                "address": generate_address(city_name, lat + offset_lat, lon + offset_lon),
                "phone": generate_phone(),
                "latitude": round(lat + offset_lat, 6),
                "longitude": round(lon + offset_lon, 6),
                "city": city_name,
                "country": "India",
                "rating": round(random.uniform(3.5, 5.0), 1),
                "specialties": random.sample(ALL_SPECIALTIES, random.randint(4, 10)),
                "emergency_services": random.random() < 0.85,  # 85% have emergency
                "insurance_accepted": random.sample(INDIAN_INSURANCE, random.randint(3, 6)),
                "wait_time_minutes": random.randint(15, 60),
                "description": f"Leading healthcare facility providing comprehensive medical services in {city_name.split(',')[0]}"
            }
            
            hospitals.append(hospital)
            hospital_id += 1
    
    return hospitals

if __name__ == "__main__":
    hospitals = generate_hospitals()
    
    print(f"Generated {len(hospitals)} hospitals from {len(INDIAN_CITIES)} Indian cities")
    
    with open('hospitals.json', 'w', encoding='utf-8') as f:
        json.dump(hospitals, f, indent=2, ensure_ascii=False)
    
    print("Indian hospitals dataset saved to hospitals.json")
    
    # Print statistics
    cities = {}
    for h in hospitals:
        city = h['city']
        cities[city] = cities.get(city, 0) + 1
    
    print(f"\nHospitals by city:")
    for city, count in sorted(cities.items(), key=lambda x: x[1], reverse=True):
        print(f"  {city}: {count}")

