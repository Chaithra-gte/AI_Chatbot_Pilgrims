import json
import re

# ========================
# RULE-BASED CHATBOT - CLEAN OUTPUT (NO API REQUIRED)
# ========================

GREETINGS = ["hello", "hi", "namaste", "hey", "good morning", "good evening", "good afternoon"]

EMERGENCY_KEYWORDS = ["lost", "wallet", "child", "accident", "danger", "police", "hospital"]

def detect_intent(message: str) -> str:
    """Detect user intent from message."""
    message_lower = message.lower().strip()
    
    # Check for emergency first (highest priority)
    for keyword in EMERGENCY_KEYWORDS:
        if keyword in message_lower:
            return "emergency"
    
    # Check for greetings
    for greeting in GREETINGS:
        if message_lower == greeting or message_lower.startswith(greeting + " "):
            return "greeting"
    
    # Check for specific intents
    if any(word in message_lower for word in ["dress", "wear", "cloth", "attire", "costume"]):
        return "dress_code"
    
    if any(word in message_lower for word in ["travel", "transport", "bus", "train", "flight", "reach", "route", "how to go", "way"]):
        return "travel"
    
    if any(word in message_lower for word in ["timing", "time", "when", "open", "close", "hours", "schedule"]):
        return "timing"
    
    if any(word in message_lower for word in ["crowd", "busy", "rush", "queue", "waiting", "wait time"]):
        return "crowd"
    
    if any(word in message_lower for word in ["darshan", "visit", "entry"]):
        return "darshan"
    
    if any(word in message_lower for word in ["stay", "hotel", "room", "accommodation", "lodge", "guest house", "dharamshala"]):
        return "accommodation"
    
    if any(word in message_lower for word in ["prasad", "prasadam", "food", "langar", "laddu", "meal"]):
        return "prasadam"
    
    if any(word in message_lower for word in ["seva", "puja", "pooja", "archana", "abhishekam", "homam", "ritual"]):
        return "seva"
        
    if any(word in message_lower for word in ["review", "rating", "feedback"]):
        return "review"
    
    if any(word in message_lower for word in ["book", "booking", "ticket", "reserve", "registration"]):
        return "booking"
        
    if any(word in message_lower for word in ["help", "assist", "support", "info", "information"]):
        return "help"
    
    return "default"


def get_clean_response(intent: str, context_data: dict, user_message: str = "") -> str:
    """Generate clean, human-readable response based on intent and strict rules."""
    
    msg_lower = user_message.lower()

    if intent == "emergency":
        return """🚨 EMERGENCY SUPPORT
Call immediately:
Temple Control Room: 108
Security Desk: 100

Go to nearest help center."""

    if intent == "greeting":
        return """Namaste! I am your Temple AI Assistant.
• Ask about bookings
• Ask about timings
• Ask about dress code
• Ask about travel routes"""

    if intent == "dress_code":
        men_keywords = ["men", "man", "boy", "male", "gent"]
        women_keywords = ["women", "woman", "girl", "female", "lady"]
        
        is_men = any(k in msg_lower for k in men_keywords)
        is_women = any(k in msg_lower for k in women_keywords)
        
        # Exact rule: valid for "dress code", "dress code for men", "dress code for women"
        
        men_rule = """Men Dress Code:
• Dhotis or pyjamas with upper cloth
• Formal trousers and shirts
• No shorts or lungis
• No sleeveless tops"""

        women_rule = """Women Dress Code:
• Sarees or churidars with pyjama
• Pavadz with half-saree
• No sleeveless tops
• No tight-fitting clothes"""

        if is_women and not is_men:
            return women_rule
        elif is_men and not is_women:
            return men_rule
        else:
            return men_rule + "\n\n" + women_rule

    if intent == "booking":
        return """Darshan Booking Steps:
1. Go to official temple website
2. Click on 'Darshan Booking'
3. Select date and slot
4. Enter pilgrim details
5. Make payment
6. Download receipt"""

    if intent == "travel":
        return """Travel Routes:
• By Air: Nearest airport is 30km away
• By Train: Main railway station is 5km away
• By Bus: Regular state buses available
• By Road: Connected via National Highway"""

    if intent == "timing":
        return """Temple timings:
Morning: 5:00 AM – 12:00 PM
Evening: 4:00 PM – 9:00 PM"""

    if intent == "crowd":
        return """Crowd Status:
• Current status: Normal
• Average wait time: 30-45 mins
• Peak hours: 10 AM - 12 PM"""

    if intent == "darshan":
        return """Darshan Booking Steps:
1. Login to temple portal
2. Select Darshan type
3. Choose time slot
4. Enter devotee details
5. Confirm and pay"""

    if intent == "accommodation":
        return """Room Booking Steps:
1. Visit accommodation portal
2. Choose room type (AC/Non-AC)
3. Select check-in/out dates
4. Fill pilgrim details
5. Pay verification amount"""

    if intent == "prasadam":
        return """Prasadam Booking Steps:
1. Go to E-Seva/Prasadam section
2. Select Prasadam type
3. Enter quantity
4. Pay online
5. Collect at counter with receipt"""

    if intent == "seva":
        return """Seva Booking Steps:
1. Check Seva availability online
2. Select Seva type
3. Choose date
4. Enter kartha details
5. Complete payment"""
        
    if intent == "review":
        return """Review Steps:
1. Log in to your account
2. Go to 'My Visit' history
3. Click 'Write Review'
4. Rate your experience
5. Submit feedback"""

    if intent == "help":
        return """I can help with:
• Temple timings
• Dress code rules
• Booking steps (Darshan, Seva, Rooms)
• Travel routes
• Emergency support"""

    # Default response
    return """Only temple related queries please.
• Timings
• Dress code
• Bookings
• Travel"""


def get_chatbot_response(user_question: str, context: str) -> str:
    """Generate clean response based on user question."""
    
    try:
        # Parse context (kept for compatibility, though largely unused by strict rules)
        context_data = {}
        if context:
            try:
                context_data = json.loads(context)
            except:
                context_data = {}
        
        # Detect intent
        intent = detect_intent(user_question)
        
        # Get clean response with strict rules, passing user_question for gender detection
        response = get_clean_response(intent, context_data, user_question)
        
        return response
        
    except Exception as e:
        return "Error in processing request. Please try again."
