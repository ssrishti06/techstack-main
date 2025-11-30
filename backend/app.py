from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# ------------ Load All Cities -------------
path = os.path.join(os.path.dirname(__file__), "destinations.json")

try:
    with open(path, "r", encoding="utf-8") as f:
        DESTINATIONS = json.load(f)
except:
    DESTINATIONS = []


# --------- Helper: Find matching destination ----------
def find_city(user_text):
    msg = user_text.lower()
    for d in DESTINATIONS:
        if d["city"].lower() in msg:
            return d
    return None


# --------- Build perfect answers ----------
def build_answer(city, msg):
    name = city["city"]
    places = ", ".join(city["places"])
    first_place = city["places"][0]
    foods = [f["q"] for f in city["faqs"]]

    # BEST TIME
    if "best time" in msg or "weather" in msg:
        for faq in city["faqs"]:
            if "best" in faq["q"].lower() or "time" in faq["q"].lower():
                return f"🌤 **Best time to visit {name}:** {faq['a']}"

    # PLACES
    if "place" in msg or "visit" in msg or "where to go" in msg:
        return (f"🏙️ **Top places to visit in {name}:**\n"
                f"- " + "\n- ".join(city["places"]) +
                "\n\nWant itinerary? Ask me: *3-day plan for {name}*")

    # HOTELS
    if "hotel" in msg or "stay" in msg or "resort" in msg:
        hotels = "\n".join([f"- {h['name']} ({h['price']})" for h in city["stays"]])
        return (f"🏨 **Best stays in {name}:**\n{hotels}\n"
                f"\nTell me your budget for exact suggestions!")

    # FOOD
    if "food" in msg or "eat" in msg:
        return (f"🍽️ **Famous foods in {name}:**\n"
                f"- " + "\n- ".join([f['a'] for f in city["faqs"] if 'food' not in f['q'].lower()]) +
                "\n\nWant best restaurants? Ask me!")

    # SAFETY
    if "safe" in msg or "safety" in msg:
        return (f"🛡️ **Safety in {name}:**\n"
                f"- {city['faqs'][0]['a']}")

    # ITINERARY
    if "1 day" in msg:
        return (
            f"🗓️ **1-Day Itinerary for {name}:**\n"
            f"• Morning → {first_place}\n"
            f"• Afternoon → Local food & markets\n"
            f"• Evening → Sunset point\n"
            f"• Night → Explore cafes"
        )

    if "2 day" in msg:
        return (
            f"🗓️ **2-Day Itinerary for {name}:**\n"
            f"**Day 1:**\n"
            f"• {city['places'][0]}\n• {city['places'][1]}\n\n"
            f"**Day 2:**\n"
            f"• Adventure + markets + cafes"
        )

    if "3 day" in msg:
        return (
            f"🗓️ **3-Day Itinerary for {name}:**\n"
            f"**Day 1:**\n• {city['places'][0]}\n• {city['places'][1]}\n\n"
            f"**Day 2:**\n• Nature + museums\n\n"
            f"**Day 3:**\n• Shopping + local food"
        )

    # GENERIC “Tell me about city”
    if any(x in msg for x in ["tell me", "about", "info", "details"]):
        return (
            f"🌍 **About {name}:**\n"
            f"- Famous places: {places}\n"
            f"- Hotels: {city['stays'][0]['name']}, {city['stays'][1]['name']}\n"
            f"- Best time: {city['faqs'][0]['a']}\n"
            f"- Food: Ask me *food in {name}*!"
        )

    # If city matched but question unknown
    return f"I know about **{name}**! Ask me about weather, hotels, places, food, or itinerary."


# --------- UNIVERSAL CHATBOT ----------
def universal_reply(msg):
    return ("I can give perfect details for ANY city! 🌍\n"
            "Try asking:\n"
            "• Best time to visit Paris\n"
            "• Hotels in Tokyo\n"
            "• Food in Bangkok\n"
            "• 3 day itinerary for Bali")


# --------- MAIN AI LOGIC ----------
def travel_ai(user_msg):

    city = find_city(user_msg)

    if city:
        return build_answer(city, user_msg.lower())

    return universal_reply(user_msg)


# --------- API ROUTES ----------
@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message", "")
    reply = travel_ai(msg)
    return jsonify({"reply": reply})


@app.route("/destinations/details")
def destinations():
    return jsonify(DESTINATIONS)


@app.route("/")
def home():
    return {"message": "Backend running!"}


if __name__ == "__main__":
    app.run(debug=True)
