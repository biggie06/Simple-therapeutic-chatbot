"""
Therapeutic Chatbot - Dynamic NLP Engine with Adaptive Responses
Implements context-aware conversation with memory and emotional intelligence.
"""

import random
from difflib import SequenceMatcher
from chatbot_intents import INTENTS, CRISIS_KEYWORDS, CRISIS_RESPONSE


class ConversationMemory:
    """Tracks conversation history for dynamic, context-aware responses."""
    
    def __init__(self):
        self.history = []
        self.topics_discussed = set()
        self.last_intent = None
        self.follow_up_count = 0
        self.repeated_intents = {}
    
    def add_exchange(self, user_input, bot_response, intent):
        """Record a user-bot exchange."""
        self.history.append({'user': user_input, 'bot': bot_response, 'intent': intent})
        self.last_intent = intent
        self.topics_discussed.add(intent)
        self.follow_up_count += 1
        
        # Track repeated topics
        self.repeated_intents[intent] = self.repeated_intents.get(intent, 0) + 1
    
    def get_context(self):
        """Get relevant conversation context."""
        return {
            'exchanges': len(self.history),
            'last_intent': self.last_intent,
            'follow_ups': self.follow_up_count,
            'repeated_intents': self.repeated_intents
        }
    
    def get_last_user_input(self):
        """Get the last thing the user said."""
        return self.history[-1]['user'] if self.history else None


def detect_intent(user_input: str) -> tuple:
    """Detect user intent with improved pattern matching."""
    if not user_input:
        return ("default", 0.0)
    
    user_input_lower = user_input.lower()
    
    # Check for crisis keywords first
    for keyword in CRISIS_KEYWORDS:
        if keyword in user_input_lower:
            return ("suicidal_crisis", 1.0)
    
    best_match = ("default", 0.0)
    
    for intent_name, intent_data in INTENTS.items():
        if intent_name == "default":
            continue
        patterns = intent_data["patterns"]
        
        for pattern in patterns:
            # Exact substring match (highest priority)
            if pattern in user_input_lower:
                similarity = len(pattern) / len(user_input_lower)
                if similarity > best_match[1]:
                    best_match = (intent_name, similarity)
            
            # Fuzzy match - but require pattern to be at least 60% of input length
            # and similarity ratio > 0.75 to avoid false matches like "yes" -> "goodbye"
            pattern_coverage = len(pattern) / len(user_input_lower) if user_input_lower else 0
            if pattern_coverage >= 0.6:  # Pattern must cover at least 60% of input
                similarity_ratio = SequenceMatcher(None, pattern, user_input_lower).ratio()
                if similarity_ratio > 0.75 and similarity_ratio > best_match[1]:
                    best_match = (intent_name, similarity_ratio)
    
    return best_match


def generate_dynamic_response(user_input: str, memory: ConversationMemory, name: str | None = None) -> tuple:
    """Generate context-aware, dynamic responses that evolve with conversation."""
    intent, confidence = detect_intent(user_input)
    
    if intent == "suicidal_crisis":
        return CRISIS_RESPONSE, intent
    
    context = memory.get_context()
    
    # Select response strategy based on conversation flow
    if context['exchanges'] == 0:
        # First message - warm welcome
        response = get_opening_response(intent, name)
    elif context['last_intent'] == intent and context['repeated_intents'].get(intent, 0) >= 2:
        # User is deepening on same topic - ask exploratory questions
        response = get_deepening_response(intent, user_input, memory)
    elif context['repeated_intents'].get(intent, 0) >= 2:
        # Topic is recurring - acknowledge pattern
        response = get_pattern_recognition_response(intent, user_input, memory)
    elif context['last_intent'] != intent:
        # Topic changed - acknowledge and explore
        response = get_topic_shift_response(intent, user_input, context['last_intent'])
    else:
        # Normal follow-up
        responses = INTENTS.get(intent, INTENTS["default"])["responses"]
        response = random.choice(responses)
    
    # Add dynamic personalization
    response = personalize_response(response, user_input, name)
    
    memory.add_exchange(user_input, response, intent)
    return response, intent


def get_opening_response(intent: str, name: str | None = None) -> str:
    """Generate warm opening responses."""
    opening_responses = {
        "greeting": f"Welcome! I'm honored to be here with you today. What's on your mind?" if not name else f"Welcome, {name}! I'm so glad you're here. You've already taken a brave step by reaching out. What would you like to talk about?",
        "sadness_depression": "I can see you're struggling, and I want you to know that taking this step to talk about it shows real courage. Your feelings matter, and you matter. Let's work through this together.",
        "anxiety_panic": "Anxiety is challenging, but the fact that you're here and sharing shows strength. You're not alone in this, and we can navigate it together. Tell me what's happening.",
        "stress_burnout": "You're dealing with a lot, and recognizing that is actually a sign of wisdom, not weakness. You deserve support and rest. Let's find a way forward together.",
    }
    
    response = opening_responses.get(intent, "Thank you for trusting me with this. Your willingness to share is powerful. I'm here to listen and support you.")
    if name and "name" not in response.lower():
        response += f" {name}."
    return response


def get_deepening_response(intent: str, user_input: str, memory: ConversationMemory) -> str:
    """Ask deeper, exploratory questions to understand root causes."""
    deepening_questions = {
        "sadness_depression": [
            "That's important to recognize. When did you first notice this intensity? And more importantly, what kept you going before it got this heavy?",
            "Even in this darkness, there's usually something that gives you a tiny glimmer of hope. What would that be for you right now?",
            "You're being so honest about this. That takes real strength. What does your body need most right now to feel even slightly better?",
            "Depression lies to us. Beyond what it's telling you, what do you know to be true about yourself?"
        ],
        "anxiety_panic": [
            "You're managing something really difficult. Before this anxiety shows up, what usually happens? Let's trace it so you can take your power back.",
            "What's the absolute worst thing you're afraid might happen? And if it did, what do you know about yourself that would help you through it?",
            "Anxiety tries to convince us we can't handle things. But you're here, talking about it - that's proof you're stronger than it is. How does this anxiety affect your daily life?",
            "You've probably survived 100% of your difficult days so far. What helped you through the hardest ones?"
        ],
        "stress_burnout": [
            "You're noticing this pattern - that's the first step to breaking free from it. If you removed just one thing, what would make the biggest difference?",
            "You've been pushing so hard. That shows dedication, but also that you deserve a break. How long has it been since you really prioritized yourself?",
            "Imagine tomorrow you could change one thing about your situation. You have more power than you think - what would it be?",
            "You deserve to succeed without sacrificing your well-being. What would it look like to win at this in a way that doesn't cost you so much?"
        ],
        "loneliness_isolation": [
            "Loneliness is painful, but it also shows how much connection matters to you - that's actually beautiful. What does meaningful connection look like to you?",
            "You're reaching out now, which takes courage. Is this isolation something you're choosing for protection, or does it feel forced?",
            "Right now, even one small genuine connection can matter. Who comes to mind as someone you'd like to reach out to?",
            "You're worthy of being understood and seen. When did you last feel truly heard by someone? What was different then?"
        ],
        "trauma_processing": [
            "You're brave for facing this. How has surviving this shaped your understanding of yourself - and not just the painful parts, but your resilience too?",
            "What's the part that's hardest to talk about? And what would it feel like to finally let it out?",
            "You've already survived the worst part - you're here. What professional support do you think could help you process this moving forward?",
            "Healing isn't linear, but every step counts. What would healing mean to you? What would be possible on the other side?"
        ]
    }
    
    questions = deepening_questions.get(intent, ["You're showing real insight here. Tell me more about what that feels like and what matters most to you about it."])
    return random.choice(questions)


def get_pattern_recognition_response(intent: str, user_input: str, memory: ConversationMemory) -> str:
    """Acknowledge patterns and help user recognize them."""
    pattern_responses = {
        "sadness_depression": [
            "I'm noticing this theme of hopelessness - and that's actually important awareness on your part. That tells me you're ready for professional support. A therapist can really help shift this perspective.",
            "This weight you keep describing - you've recognized it clearly, which shows self-awareness. That's strength. Professional support can help lighten that load significantly.",
        ],
        "anxiety_panic": [
            "I'm hearing a pattern where your mind jumps to worst-case scenarios - that's anxiety's voice, not truth. The good news? This pattern is treatable, and working with a therapist could give you real tools to quiet that voice.",
            "The what-ifs you're describing are exhausting, I know. Your nervous system is on high alert, but you have the power to retrain it. Professional support can guide you through that.",
        ],
        "stress_burnout": [
            "You keep saying you have no choice - but here's the truth: that's burnout talking, not reality. You DO have choices. They're just hidden right now. Let's find them.",
            "The feeling that it's impossible to change - that's burnout's lie. You're stronger than you think, and with the right support, you can create a sustainable path forward.",
        ]
    }
    
    responses = pattern_responses.get(intent, ["You're showing real awareness here. That's the first step to change."])
    return random.choice(responses)


def get_topic_shift_response(intent: str, user_input: str, last_intent: str = None) -> str:
    """Acknowledge topic shift smoothly."""
    if last_intent == "greeting":
        return random.choice(INTENTS.get(intent, INTENTS["default"])["responses"])
    
    transitions = {
        ("sadness_depression", "anxiety_panic"): "It sounds like beneath the sadness there's anxiety. These often go together. Tell me more about the worried thoughts.",
        ("anxiety_panic", "sadness_depression"): "So the anxiety is connected to deeper sadness. That makes sense. What's underneath the worry?",
        ("stress_burnout", "sadness_depression"): "The stress and burnout you mentioned - it sounds like it's leading to feeling hopeless. Is that right?",
    }
    
    key = (last_intent, intent) if last_intent else (None, intent)
    response = transitions.get(key)
    
    if response:
        return response
    
    return random.choice(INTENTS.get(intent, INTENTS["default"])["responses"])


def personalize_response(response: str, user_input: str, name: str | None = None) -> str:
    """Personalize response with reflection and specificity."""
    
    # Use reflective listening
    key_words = extract_emotional_words(user_input)
    
    if key_words and random.random() > 0.6:
        word = key_words[0]
        response = f"I hear that you're {word}. {response}"
    
    # Add motivational validation
    if random.random() > 0.65:
        validations = [
            "That takes courage to admit. ",
            "You're showing real strength by acknowledging this. ",
            "Your self-awareness is powerful. ",
            "That's honest and brave. ",
            "You deserve to feel heard and understood. ",
            "Your feelings are completely valid, and you deserve support. ",
            "It's actually a sign of strength that you're facing this. ",
        ]
        response = random.choice(validations) + response
    
    return response


def extract_emotional_words(user_input: str) -> list:
    """Extract emotionally significant words from input."""
    emotional_indicators = {
        "struggling", "hurt", "pain", "scared", "afraid", "anxious", "overwhelmed",
        "exhausted", "lost", "broken", "numb", "empty", "alone", "trapped",
        "hopeless", "desperate", "crushing", "suffocating", "drowning"
    }
    
    words = user_input.lower().split()
    found = [w.strip('.,!?') for w in words if w.strip('.,!?') in emotional_indicators]
    return found

