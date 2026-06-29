import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "root"),
        database=os.getenv("DB_NAME", "TravelBot"),
        connect_timeout=5
    )

def setup_all_india_database():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("CREATE DATABASE IF NOT EXISTS TravelBot")
    cursor.execute("USE TravelBot")
    
    # Fix for Foreign Key constraint errors
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
    cursor.execute("DROP TABLE IF EXISTS hotels;")
    cursor.execute("DROP TABLE IF EXISTS Places;")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
    
    cursor.execute("""
        CREATE TABLE Places (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            category VARCHAR(100),
            region VARCHAR(100),
            description TEXT,
            activities TEXT,
            booking_link VARCHAR(255),
            best_time_to_visit VARCHAR(255),
            age_restriction VARCHAR(50),
            nearest_airport VARCHAR(255)
        )
    """)
    
    places_data = [
        ('Manali', 'Adventure', 'Himachal Pradesh', 'Snowy mountain town', 'Paragliding, Rafting, Trekking', 'https://himachaltourism.gov.in', 'Mar-Jun', 'None', 'Bhuntar'),
        ('Rishikesh', 'Adventure', 'Uttarakhand', 'White-water rafting capital', 'Rafting, Bungee', 'https://uttarakhandtourism.gov.in', 'Sep-Jun', '12+', 'Dehradun'),
        ('Leh', 'Adventure', 'Ladakh', 'High-altitude desert', 'Trekking, Monasteries', 'https://www.lahdclehpermit.in', 'Jun-Sep', 'None', 'Leh'),
        ('Andaman Islands', 'Adventure', 'Andaman', 'Crystal-clear waters', 'Scuba, Snorkeling', 'https://www.andamantourism.gov.in', 'Oct-May', 'None', 'Port Blair'),
        ('Jim Corbett', 'Adventure', 'Uttarakhand', 'Oldest national park', 'Jeep Safari', 'https://corbettgov.org', 'Nov-Jun', 'None', 'Pantnagar'),
        ('Ranthambore', 'Adventure', 'Rajasthan', 'Bengal tiger habitat', 'Wildlife photography, Safari', 'https://fmdss.forest.rajasthan.gov.in', 'Oct-Apr', 'None', 'Jaipur'),
        ('Gulmarg', 'Adventure', 'J&K', 'Premier ski destination', 'Skiing, Gondola', 'https://jammukashmircablecar.com', 'Dec-Mar', 'None', 'Srinagar'),
        ('Bir Billing', 'Adventure', 'Himachal', 'Paragliding capital', 'Paragliding', 'https://himachaltourism.gov.in', 'Mar-Jun', '18+', 'Kangra'),
        ('Spiti Valley', 'Adventure', 'Himachal', 'Rugged mountain valley', 'Biking, Camping', 'https://hpkullu.nic.in', 'May-Oct', 'None', 'Kullu'),
        ('Kaziranga', 'Adventure', 'Assam', 'One-horned rhino home', 'Safari', 'https://kaziranga.assam.gov.in', 'Nov-Apr', 'None', 'Jorhat'),
        ('Auli', 'Adventure', 'Uttarakhand', 'Ski resort', 'Skiing', 'https://gmvnonline.com', 'Dec-Mar', 'None', 'Dehradun'),
        ('Bandhavgarh', 'Adventure', 'MP', 'Tiger density hub', 'Jungle Safari', 'https://forest.mponline.gov.in', 'Oct-Jun', 'None', 'Jabalpur'),
        ('Dandeli', 'Adventure', 'Karnataka', 'Jungle retreat', 'Rafting, Kayaking', 'https://karnatakatourism.org', 'Oct-Mar', 'None', 'Hubli'),
        ('Tawang', 'Adventure', 'Arunachal', 'High-altitude trek', 'Monastery tour', 'https://arunachaltourism.com', 'Mar-Oct', 'None', 'Tezpur'),
        ('Zanskar', 'Adventure', 'Ladakh', 'Extreme terrain', 'Chadar Trek', 'https://www.lahdclehpermit.in', 'Jan-Feb', '18+', 'Leh'),
        ('Cherrapunji', 'Adventure', 'Meghalaya', 'Wettest place', 'Caving, Trekking', 'https://megtourism.gov.in', 'Oct-May', 'None', 'Shillong'),
        ('Gir', 'Adventure', 'Gujarat', 'Asiatic lion habitat', 'Safari', 'https://girlion.gujarat.gov.in', 'Nov-Mar', 'None', 'Rajkot'),
        ('Kolad', 'Adventure', 'Maharashtra', 'Rafting spot', 'Water sports', 'https://www.maharashtratourism.gov.in', 'Jun-Mar', '14+', 'Mumbai'),
        ('Periyar', 'Adventure', 'Kerala', 'Wildlife sanctuary', 'Bamboo Rafting', 'https://ecotourism.forest.kerala.gov.in', 'Oct-Feb', 'None', 'Madurai'),
        ('Roopkund', 'Adventure', 'Uttarakhand', 'Skeleton lake', 'High-altitude trek', 'https://uttarakhandtourism.gov.in', 'May-Oct', '18+', 'Dehradun'),
        ('Taj Mahal', 'Heritage', 'UP', 'Symbol of love', 'Sightseeing', 'https://asi.payumoney.com', 'Oct-Mar', 'None', 'Agra'),
        ('Varanasi', 'Heritage', 'UP', 'Oldest living city', 'Ganga Aarti', 'https://up-tourism.com', 'Oct-Mar', 'None', 'Varanasi'),
        ('Golden Temple', 'Heritage', 'Punjab', 'Holy shrine', 'Prayer, Service', 'https://sgpc.net', 'Oct-Mar', 'None', 'Amritsar'),
        ('Jaipur', 'Heritage', 'Rajasthan', 'Pink City', 'Forts, Palaces', 'https://tourism.rajasthan.gov.in', 'Oct-Mar', 'None', 'Jaipur'),
        ('Hampi', 'Heritage', 'Karnataka', 'Ruins site', 'Temple history', 'https://karnatakatourism.org', 'Oct-Mar', 'None', 'Jindal'),
        ('Khajuraho', 'Heritage', 'MP', 'Temple carvings', 'Architecture', 'https://mptourism.com', 'Oct-Mar', 'None', 'Khajuraho'),
        ('Bodh Gaya', 'Heritage', 'Bihar', 'Buddhist site', 'Meditation', 'https://tourism.bihar.gov.in', 'Oct-Mar', 'None', 'Gaya'),
        ('Ajanta Ellora', 'Heritage', 'Maharashtra', 'Rock-cut caves', 'Archaeology', 'https://asi.payumoney.com', 'Jun-Mar', 'None', 'Aurangabad'),
        ('Madurai', 'Heritage', 'TN', 'Temple city', 'Temple visit', 'https://tntourism.tn.gov.in', 'Oct-Mar', 'None', 'Madurai'),
        ('Mysore', 'Heritage', 'Karnataka', 'Royal history', 'Palace tour', 'https://mysorepalace.karnataka.gov.in', 'Oct-Mar', 'None', 'Mysore'),
        ('Konark', 'Heritage', 'Odisha', 'Sun temple', 'Sightseeing', 'https://odishatourism.gov.in', 'Oct-Mar', 'None', 'Bhubaneswar'),
        ('Sanchi', 'Heritage', 'MP', 'Buddhist stupa', 'History tour', 'https://mptourism.com', 'Oct-Mar', 'None', 'Bhopal'),
        ('Fatehpur Sikri', 'Heritage', 'UP', 'Mughal city', 'Architecture', 'https://asi.payumoney.com', 'Oct-Mar', 'None', 'Agra'),
        ('Mahabalipuram', 'Heritage', 'TN', 'Shore temples', 'Beach, History', 'https://tntourism.tn.gov.in', 'Oct-Mar', 'None', 'Chennai'),
        ('Jodhpur', 'Heritage', 'Rajasthan', 'Blue city', 'Fort, Bazaars', 'https://tourism.rajasthan.gov.in', 'Oct-Mar', 'None', 'Jodhpur'),
        ('Somnath', 'Heritage', 'Gujarat', 'Ancient temple', 'Pilgrimage', 'https://somanath.org', 'Oct-Mar', 'None', 'Diu'),
        ('Gwalior', 'Heritage', 'MP', 'Hill fort', 'Sightseeing', 'https://mptourism.com', 'Oct-Mar', 'None', 'Gwalior'),
        ('Victoria Mem', 'Heritage', 'WB', 'Colonial monument', 'History', 'https://victoriamemorial-cal.org', 'Oct-Mar', 'None', 'Kolkata'),
        ('Tirupati', 'Heritage', 'Andhra', 'Holy temple', 'Pilgrimage', 'https://ttdevasthanams.ap.gov.in', 'All-year', 'None', 'Tirupati'),
        ('Kedarnath', 'Heritage', 'Uttarakhand', 'Sacred shrine', 'Trekking', 'https://heliyatra.irctc.co.in', 'May-Oct', 'None', 'Dehradun'),
        ('Munnar', 'Hill', 'Kerala', 'Tea gardens', 'Hiking, Tea', 'https://keralatourism.org', 'Sep-May', 'None', 'Cochin'),
        ('Darjeeling', 'Hill', 'WB', 'Tea capital', 'Toy train, Views', 'https://darjeeling.gov.in', 'Mar-Jun', 'None', 'Bagdogra'),
        ('Ooty', 'Hill', 'TN', 'Queen of hills', 'Boating, Gardens', 'https://tntourism.tn.gov.in', 'Oct-Mar', 'None', 'Coimbatore'),
        ('Shimla', 'Hill', 'HP', 'Colonial charm', 'Shopping, Views', 'https://himachaltourism.gov.in', 'Mar-Jun', 'None', 'Chandigarh'),
        ('Nainital', 'Hill', 'Uttarakhand', 'Lake city', 'Boating', 'https://uttarakhandtourism.gov.in', 'Mar-Jun', 'None', 'Pantnagar'),
        ('Kodaikanal', 'Hill', 'TN', 'Mist mountains', 'Lake walks', 'https://tntourism.tn.gov.in', 'Apr-Jun', 'None', 'Madurai'),
        ('Coorg', 'Hill', 'Karnataka', 'Coffee estates', 'Trek, Plantation', 'https://karnatakatourism.org', 'Oct-Mar', 'None', 'Kannur'),
        ('Wayanad', 'Hill', 'Kerala', 'Spice plantations', 'Nature trails', 'https://keralatourism.org', 'Oct-May', 'None', 'Calicut'),
        ('Srinagar', 'Hill', 'J&K', 'Dal Lake', 'Shikara rides', 'https://jktourism.jk.gov.in', 'Apr-Oct', 'None', 'Srinagar'),
        ('Mahabaleshwar', 'Hill', 'Maharashtra', 'Strawberry farms', 'Viewpoints', 'https://maharashtratourism.gov.in', 'Oct-Jun', 'None', 'Pune'),
        ('Chikmagalur', 'Hill', 'Karnataka', 'Coffee birthplace', 'Estate walks', 'https://chikkamagaluru.nic.in', 'Sep-Mar', 'None', 'Mangalore'),
        ('Gangtok', 'Hill', 'Sikkim', 'Himalayan city', 'Sightseeing', 'https://sikkimtourism.gov.in', 'Mar-Jun', 'None', 'Bagdogra'),
        ('Mount Abu', 'Hill', 'Rajasthan', 'Desert hill station', 'Dilwara temple', 'https://tourism.rajasthan.gov.in', 'Oct-Mar', 'None', 'Udaipur'),
        ('Dalhousie', 'Hill', 'HP', 'Pine forests', 'Nature walks', 'https://hpchamba.nic.in', 'Mar-Jun', 'None', 'Pathankot'),
        ('Pahalgam', 'Hill', 'J&K', 'Valley views', 'Photography', 'https://jktourism.jk.gov.in', 'Apr-Oct', 'None', 'Srinagar'),
        ('Lansdowne', 'Hill', 'Uttarakhand', 'Quiet cantonment', 'Relaxation', 'https://uttarakhandtourism.gov.in', 'Mar-Jun', 'None', 'Dehradun'),
        ('Ziro', 'Hill', 'Arunachal', 'Tribal culture', 'Music festival', 'https://arunachaltourism.com', 'Mar-Oct', 'None', 'Lilabari'),
        ('Coonoor', 'Hill', 'TN', 'Tea gardens', 'Toy train', 'https://nilgiris.nic.in', 'Oct-Mar', 'None', 'Coimbatore'),
        ('Khajjiar', 'Hill', 'HP', 'Mini Switzerland', 'Picnics', 'https://himachaltourism.gov.in', 'Mar-Oct', 'None', 'Kangra'),
        ('Goa', 'Beach', 'Goa', 'Party hub', 'Water sports', 'https://goa-tourism.com', 'Nov-Feb', 'None', 'Dabolim'),
        ('Alleppey', 'Beach', 'Kerala', 'Backwaters', 'Houseboat stay', 'https://alappuzha.nic.in', 'Oct-Feb', 'None', 'Cochin'),
        ('Gokarna', 'Beach', 'Karnataka', 'Pristine shores', 'Beach hopping', 'https://karnatakatourism.org', 'Oct-Mar', 'None', 'Hubli'),
        ('Varkala', 'Beach', 'Kerala', 'Cliff beach', 'Sunbathing', 'https://keralatourism.org', 'Oct-Mar', 'None', 'Trivandrum'),
        ('Pondicherry', 'Beach', 'TN', 'French town', 'Cafe hopping', 'https://tourism.py.gov.in', 'Oct-Mar', 'None', 'Pondicherry'),
        ('Havelock', 'Beach', 'Andaman', 'Clear waters', 'Scuba diving', 'https://andamantourism.gov.in', 'Oct-May', 'None', 'Port Blair'),
        ('Puri', 'Beach', 'Odisha', 'Temple beach', 'Pilgrimage', 'https://odishatourism.gov.in', 'Oct-Mar', 'None', 'Bhubaneswar'),
        ('Tarkarli', 'Beach', 'Maharashtra', 'Sea forts', 'Scuba', 'https://maharashtratourism.gov.in', 'Oct-Mar', 'None', 'Dabolim'),
        ('Lakshadweep', 'Beach', 'Islands', 'Coral atolls', 'Snorkeling', 'https://lakshadweeptourism.com', 'Oct-May', 'None', 'Agatti'),
        ('Kovalam', 'Beach', 'Kerala', 'Crescent beach', 'Surfing', 'https://keralatourism.org', 'Sep-Mar', 'None', 'Trivandrum'),
        ('Kashid', 'Beach', 'Maharashtra', 'White sand', 'Relaxing', 'https://maharashtratourism.gov.in', 'Oct-Mar', 'None', 'Mumbai'),
        ('Diu', 'Beach', 'Daman & Diu', 'Portuguese island', 'Sightseeing', 'https://diutourism.in', 'Oct-Mar', 'None', 'Diu'),
        ('Malvan', 'Beach', 'Maharashtra', 'Coastal food', 'Marine life', 'https://maharashtratourism.gov.in', 'Oct-Mar', 'None', 'Dabolim'),
        ('Marari', 'Beach', 'Kerala', 'Quiet village', 'Relaxation', 'https://keralatourism.org', 'Oct-Mar', 'None', 'Cochin'),
        ('Neil Island', 'Beach', 'Andaman', 'Coral reefs', 'Cycling', 'https://andamantourism.gov.in', 'Oct-May', 'None', 'Port Blair'),
        ('Karwar', 'Beach', 'Karnataka', 'Poetic landscape', 'Nature', 'https://karnatakatourism.org', 'Oct-Mar', 'None', 'Goa'),
        ('Ganpatipule', 'Beach', 'Maharashtra', 'Sacred beach', 'Temple visit', 'https://maharashtratourism.gov.in', 'Oct-Mar', 'None', 'Ratnagiri'),
        ('Kanyakumari', 'Beach', 'TN', 'Southern tip', 'Sunrise views', 'https://tntourism.tn.gov.in', 'Oct-Mar', 'None', 'Trivandrum'),
        ('Udupi', 'Beach', 'Karnataka', 'Malpe beach', 'Cuisine', 'https://karnatakatourism.org', 'Oct-Mar', 'None', 'Mangalore'),
        ('Muzhappilangad', 'Beach', 'Kerala', 'Drive-in beach', 'Driving', 'https://keralatourism.org', 'Oct-Mar', 'None', 'Kannur'),
        ('Rann of Kutch', 'Offbeat', 'Gujarat', 'Salt desert', 'Desert festival', 'https://gujarattourism.com', 'Nov-Feb', 'None', 'Bhuj'),
        ('Jaisalmer', 'Offbeat', 'Rajasthan', 'Sand dunes', 'Desert safari', 'https://tourism.rajasthan.gov.in', 'Oct-Mar', 'None', 'Jaisalmer'),
        ('Majuli', 'Offbeat', 'Assam', 'River island', 'Culture', 'https://majuli.assam.gov.in', 'Oct-Mar', 'None', 'Jorhat'),
        ('Dholavira', 'Offbeat', 'Gujarat', 'Harappan site', 'Archaeology', 'https://gujarattourism.com', 'Oct-Mar', 'None', 'Bhuj'),
        ('Hogenakkal', 'Offbeat', 'TN', 'Waterfall', 'Boating', 'https://tntourism.tn.gov.in', 'Oct-Mar', 'None', 'Bangalore'),
        ('Loktak', 'Offbeat', 'Manipur', 'Floating park', 'Nature', 'https://manipurtourism.gov.in', 'Oct-Mar', 'None', 'Imphal'),
        ('Bhimbetka', 'Offbeat', 'MP', 'Cave paintings', 'History', 'https://mptourism.com', 'Oct-Mar', 'None', 'Bhopal'),
        ('Valley Flowers', 'Offbeat', 'Uttarakhand', 'Floral valley', 'Trekking', 'https://uttarakhandtourism.gov.in', 'Jul-Sep', 'None', 'Dehradun'),
        ('Dhanushkodi', 'Offbeat', 'TN', 'Ghost town', 'Photography', 'https://tntourism.tn.gov.in', 'Oct-Mar', 'None', 'Madurai'),
        ('Chitrakote', 'Offbeat', 'Chhattisgarh', 'Wide waterfall', 'Sightseeing', 'https://tourism.cgstate.gov.in', 'Jul-Mar', 'None', 'Raipur'),
        ('Udaipur', 'Offbeat', 'Rajasthan', 'Lake city', 'Palace visit', 'https://tourism.rajasthan.gov.in', 'Oct-Mar', 'None', 'Udaipur'),
        ('Halebidu', 'Offbeat', 'Karnataka', 'Temple art', 'Architecture', 'https://karnatakatourism.org', 'Oct-Mar', 'None', 'Bangalore'),
        ('Lonar', 'Offbeat', 'Maharashtra', 'Meteor lake', 'Geology', 'https://maharashtratourism.gov.in', 'Oct-Mar', 'None', 'Aurangabad'),
        ('Dawki', 'Offbeat', 'Meghalaya', 'Clear river', 'Boating', 'https://megtourism.gov.in', 'Oct-Apr', 'None', 'Shillong'),
        ('Kumbhalgarh', 'Offbeat', 'Rajasthan', 'Long wall', 'Fort hike', 'https://tourism.rajasthan.gov.in', 'Oct-Mar', 'None', 'Udaipur'),
        ('Gandikota', 'Offbeat', 'Andhra', 'Canyon', 'Hiking', 'https://aptdc.gov.in', 'Oct-Mar', 'None', 'Kadapa'),
        ('Auroville', 'Offbeat', 'TN', 'Unity village', 'Peaceful visit', 'https://auroville.org', 'Oct-Mar', 'None', 'Pondicherry'),
        ('Chettinad', 'Offbeat', 'TN', 'Mansions', 'Food tours', 'https://tntourism.tn.gov.in', 'Oct-Mar', 'None', 'Trichy'),
        ('Orchha', 'Offbeat', 'MP', 'Hidden palaces', 'History', 'https://mptourism.com', 'Oct-Mar', 'None', 'Gwalior'),
        ('Nubra Valley', 'Offbeat', 'Ladakh', 'Sand dunes', 'Camel ride', 'https://leh.nic.in', 'Jun-Sep', 'None', 'Leh'),
        ('Coorg', 'Offbeat', 'Karnataka', 'Nature', 'Coffee', 'https://karnatakatourism.org', 'Oct-Mar', 'None', 'Kannur')
    ]
    
    cursor.executemany("""
        INSERT INTO Places (name, category, region, description, activities, booking_link, best_time_to_visit, age_restriction, nearest_airport) 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, places_data)
    
    conn.commit()
    cursor.close()
    conn.close()
    print("Database setup finished successfully with 100 places!")

if __name__ == "__main__":
    setup_all_india_database()