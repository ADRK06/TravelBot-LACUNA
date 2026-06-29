from flask import Flask, render_template, request, jsonify
from database import get_db_connection
from thefuzz import process

app = Flask(__name__)

def get_all_places():
    conn = get_db_connection()
    if not conn: return []
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM Places")
    places = [row[0] for row in cursor.fetchall()]
    cursor.close()
    conn.close()
    return places

def get_all_categories():
    conn = get_db_connection()
    if not conn: return []
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT category FROM Places")
    categories = [row[0] for row in cursor.fetchall()]
    cursor.close()
    conn.close()
    return categories

def fetch_place_details(place_name):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT name, category, region, description, activities, 
               booking_link, best_time_to_visit, age_restriction, nearest_airport 
        FROM Places WHERE name = %s
    """, (place_name,))
    result = cursor.fetchone()
    conn.close()
    return result

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "").strip()
    
    if user_input.lower() in ["hello", "hi", "hey"]:
        return jsonify({"reply": "Hello! I'm Lacuna. You can ask me about a place (e.g., 'Ooty') or a category (e.g., 'Hill Stations')!"})
    
    all_places = get_all_places()
    all_categories = get_all_categories()
    
    # 1. PRIORITY: Match Place First (Strict threshold of 80%)
    match_place = process.extractOne(user_input, all_places)
    if match_place and match_place[1] >= 80:
        d = fetch_place_details(match_place[0])
        if d:
            reply_text = (
                f"<b>{d['name']}</b><br><br>"
                f"📍 <b>Category:</b> {d['category']}<br>"
                f"🌍 <b>Region:</b> {d['region']}<br>"
                f"📝 <b>About:</b> {d['description']}<br>"
                f"🎯 <b>Activities:</b> {d['activities']}<br>"
                f"📅 <b>Best Time:</b> {d['best_time_to_visit']}<br>"
                f"🔞 <b>Age Restriction:</b> {d['age_restriction']}<br>"
                f"✈️ <b>Nearest Airport:</b> {d['nearest_airport']}<br>"
                f"🎟️ <a href='{d['booking_link']}' target='_blank'>Book Tickets Here</a>"
            )
            return jsonify({"reply": reply_text})
    
    # 2. SECONDARY: Match Category
    match_cat = process.extractOne(user_input, all_categories)
    if match_cat and match_cat[1] >= 60:
        best_cat = match_cat[0]
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT name FROM Places WHERE category = %s", (best_cat,))
        places = [row['name'] for row in cursor.fetchall()]
        conn.close()
        return jsonify({"reply": f"Found these in <b>{best_cat}</b>: {', '.join(places)}. Which one would you like more info on?"})
    
    # 3. FALLBACK: Show all categories
    all_cat_list = ", ".join(all_categories)
    return jsonify({
        "reply": (
            f"I couldn't find a match for '{user_input}'. "
            f"Here are the categories you can explore: <b>{all_cat_list}</b>. "
            f"Or you can type the name of a specific place!"
        )
    })

if __name__ == "__main__":
    app.run(debug=True, port=5001)