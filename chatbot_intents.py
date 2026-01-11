"""
Therapeutic Chatbot - Advanced Intent and Response Dataset
Implements evidence-based therapeutic responses and professional mental health support.
Designed to simulate therapeutic conversation with emphasis on empathy, validation, and professional referral.
"""

# Comprehensive intent-based conversation dataset with therapeutic patterns and responses
INTENTS = {
    "greeting": {
        "patterns": ["hi", "hello", "hey", "good morning", "good afternoon", "howdy", "sup", "what's up", "greetings", "good day"],
        "responses": [
            "Welcome! I'm genuinely glad you're here. Taking this step to reach out shows real strength. What's on your mind today?",
            "Hello! I'm honored you've reached out. You deserve support and understanding. Share whatever is on your heart - I'm listening.",
            "Hi there! You've already done something brave by being here. I'm ready to listen and support you through whatever you're experiencing.",
            "Welcome! Know that you're in a safe, non-judgmental space. Everything you share is treated with care and confidentiality. What would help you feel better today?"
        ]
    },
    "farewell": {
        "patterns": ["bye", "goodbye", "see you", "later", "quit", "exit", "farewell", "take care", "going", "signing off"],
        "responses": [
            "Thank you for your courage and openness today. You've shown real strength by being here. Remember: progress over perfection. Take good care of yourself.",
            "It's been meaningful talking with you. You're doing important work on yourself. Keep practicing what we discussed - you're building real resilience.",
            "Goodbye for now, and know this: you've already made progress today just by showing up. You're never alone, and I'm here whenever you need support.",
            "Until next time, carry this with you: you're stronger than you think, healing is happening even when it doesn't feel like it, and you deserve compassion - especially from yourself."
        ]
    },
    
    "sadness_depression": {
        "patterns": [
            "sad", "unhappy", "depressed", "depression", "feeling down", "upset", "miserable", 
            "down", "heartbroken", "devastated", "terrible", "awful", "numb", 
            "empty", "hopeless", "worthless", "crying", "can't cope", "lost", "suicidal",
            "grief", "grieving", "hurt", "pain", "suffering", "despair", "blue", "low mood",
            "no point", "dark", "drowning", "sinking", "broken", "shattered"
        ],
        "responses": [
            "I hear the pain in what you're sharing. Depression often makes us feel isolated and hopeless, but these feelings can change with support. Can you tell me what triggered these feelings?",
            "Thank you for trusting me with this. Sadness is a valid response to loss or struggle. What would help you feel slightly better right now, even if just for a moment?",
            "It sounds like you're carrying something really heavy. This takes courage to express. Have you noticed any patterns about when these feelings are stronger or weaker?",
            "I understand you're in a dark place. That emptiness you're describing is a symptom that responds to treatment and support. Have you considered speaking with a professional therapist or counselor?",
            "What you're experiencing is real, and you deserve support. Let's work through this together. Can you pinpoint what started this downward spiral?"
        ]
    },
    
    "anxiety_panic": {
        "patterns": [
            "anxious", "anxiety", "anxious", "worried", "worry", "nervous", "panic", "panic attack",
            "afraid", "fear", "scared", "frightened", "overwhelmed", "restless",
            "uneasy", "tense", "on edge", "panicking", "can't relax", "racing thoughts",
            "heart racing", "chest pain", "can't breathe", "hyperventilating", "spiraling"
        ],
        "responses": [
            "Anxiety can feel very physical and scary. What you're experiencing is your nervous system going into overdrive. Let's ground you in the present moment. Can you name 5 things you see right now?",
            "It sounds like you're experiencing anxiety. These racing thoughts and physical sensations are your body's stress response. Have you tried breathing exercises? I can guide you through one.",
            "Panic attacks, while frightening, are not dangerous. They typically peak and subside. What physical sensations are you noticing right now?",
            "Many people experience anxiety, and it's very treatable. Let's identify what's triggering this. What was happening before these feelings started?",
            "The fact that you can articulate your anxiety is important - it means we can work with it. What specific thoughts keep cycling through your mind?"
        ]
    },
    
    "stress_burnout": {
        "patterns": [
            "stressed", "stress", "pressure", "overwhelmed", "busy", "exhausted",
            "tired", "worn out", "burning out", "burnout", "too much", "can't handle", "drowning",
            "swamped", "overloaded", "drained", "need a break", "falling apart", "breaking down",
            "stretched thin", "at my limit", "pushed to the edge", "no energy"
        ],
        "responses": [
            "Burnout develops gradually but feels overwhelming suddenly. You're recognizing important warning signs. What area of your life is demanding the most from you right now?",
            "Being overwhelmed is a signal that something needs to change. Let's prioritize - what's one thing you could let go of or delegate this week?",
            "Stress accumulation affects both your mind and body. When did you last take genuine time for yourself? What activities used to recharge you?",
            "You sound like you're running on empty. This is unsustainable, but it's changeable. What would your ideal week look like if stress weren't a factor?",
            "Recognizing burnout is crucial. We need to explore what's driving this pressure. Is it external demands, internal perfectionism, or both?"
        ]
    },
    
    "loneliness_isolation": {
        "patterns": [
            "lonely", "alone", "isolated", "isolation", "no one", "nobody cares", "disconnected",
            "abandoned", "left out", "excluded", "no friends", "no support", "friendless",
            "nobody understands", "misunderstood", "solitary", "forgotten", "alienated"
        ],
        "responses": [
            "Loneliness, even when surrounded by people, is a profound experience. It tells us we need deeper connection. What would meaningful connection look like for you?",
            "Feeling isolated is painful, but it's also common - more common than you might think. Are there people in your life you could reach out to, even in small ways?",
            "Loneliness and solitude aren't the same. Sometimes isolation serves a purpose while we heal. But prolonged isolation reinforces negative thoughts. What first step toward connection feels manageable?",
            "You've shown vulnerability by expressing this. That same courage can help you reach out to others. Who is one person you could message today?",
            "Humans are deeply social creatures. This need for connection isn't weakness - it's fundamental. Let's explore what's preventing you from connecting with others."
        ]
    },
    
    "trauma_processing": {
        "patterns": [
            "trauma", "traumatic", "triggered", "flashback", "ptsd", "abuse", "assault",
            "attacked", "violated", "terrified", "not safe", "unsafe", "haunting", "nightmare",
            "can't forget", "reliving", "intrusive thoughts", "panic when", "reminded of"
        ],
        "responses": [
            "Trauma responses are your nervous system protecting you based on past experiences. You've survived something difficult, and these reactions make sense. Have you worked with a trauma-informed therapist?",
            "Triggers are signs that your body is still processing something harmful from your past. This is treatable with specialized approaches like EMDR or trauma-focused CBT. How ready do you feel to work on this?",
            "What happened to you wasn't your fault, and your reactions are completely valid. Trauma work is deep and requires professional support. I can help you find resources, but professional help is important here.",
            "Flashbacks and intrusive thoughts are how trauma stores itself. Specialized therapy can help reorganize these memories. In the moment, grounding techniques can help. Would learning those be useful?",
            "I recognize this is heavy. Trauma recovery is possible, but it requires proper professional support. Have you considered trauma-informed therapy like EMDR, CPT, or trauma-focused CBT?"
        ]
    },
    
    "relationship_conflict": {
        "patterns": [
            "relationship", "partner", "boyfriend", "girlfriend", "spouse", "husband", "wife",
            "fighting", "arguing", "conflict", "communication", "not getting along", "disconnected",
            "betrayed", "trust", "infidelity", "cheating", "resentment", "bitter", "breaking up"
        ],
        "responses": [
            "Relationship conflict often points to unmet needs or poor communication. What specifically is happening that's creating this strain between you?",
            "Disconnection in relationships usually builds gradually. Before this conflict intensified, what changed between you two?",
            "How you communicate during conflict matters more than the conflict itself. Do you find yourself getting defensive, or does your partner shut down? What pattern do you notice?",
            "Trust violations take time to rebuild, and both people must be willing. Where do things stand now - is your partner aware of how serious this is for you?",
            "Sometimes relationships need professional support to navigate conflict. A couples therapist could provide tools you both might not have. Has that been considered?"
        ]
    },
    
    "self_worth_identity": {
        "patterns": [
            "worthless", "self-esteem", "low self-worth", "not good enough", "failure", "loser",
            "stupid", "ugly", "unlovable", "don't deserve", "not worthy", "impostor",
            "who am i", "identity", "lost myself", "don't know who i am", "feel fake"
        ],
        "responses": [
            "These harsh judgments you're directing at yourself - would you speak this way to someone you care about? What would compassion toward yourself look like?",
            "Low self-worth often stems from internalized messages from our past. Can you trace back to where you first heard these criticisms about yourself?",
            "Imposter syndrome is common, especially among high-achievers. You're likely accomplishing more than you give yourself credit for. What's one thing you've done recently that required real skill?",
            "Self-compassion is learnable. It's not about ego or delusion - it's about treating yourself with the basic respect you'd give to others. What would that look like for you?",
            "Your worth isn't determined by productivity, appearance, or achievement. It's inherent. But I hear that's hard to believe. What events shaped your belief that you're not enough?"
        ]
    },
    
    "addiction_substance": {
        "patterns": [
            "addiction", "addict", "drugs", "alcohol", "drinking", "using", "high", "substance",
            "dependency", "dependent", "can't stop", "relapse", "recovery", "sober", "sobriety",
            "struggling with", "cope with", "escape", "numb", "cutting"
        ],
        "responses": [
            "Addiction is a complex condition, not a moral failing. It's about how your brain processes reward and stress. Professional treatment - medical, therapeutic, or both - gives the best chance at recovery.",
            "What are you trying to escape or numb when you use? Understanding the underlying pain is crucial. Have you explored what needs the substance is meeting?",
            "Recovery is possible, and you're not alone. Many people who once felt hopeless about their addiction are now thriving in recovery. What's one barrier to getting professional help?",
            "Relapse is part of recovery for many people - it's not failure. It's information. What triggered this relapse, and what can we learn from it?",
            "I want to be clear: I can support you emotionally, but addiction recovery typically requires professional treatment. What resources have you accessed?"
        ]
    },
    
    "suicidal_crisis": {
        "patterns": [
            "suicide", "suicidal", "want to die", "don't want to live", "end it", "kill myself",
            "no point in living", "everyone would be better off", "burden", "pain is unbearable",
            "no reason to live", "worthless", "should be dead"
        ],
        "responses": [
            "I'm genuinely concerned about your safety. These thoughts matter, and so do you. Please reach out: National Suicide Prevention Lifeline: 988. Crisis Text Line: Text HOME to 741741.",
            "The pain you're in is real, but it's not permanent. Crisis counselors are trained for exactly what you're experiencing. Will you call or text 988 right now?",
            "Suicidal thoughts often come when options feel completely closed off. This is a cognitive distortion that professional crisis support can address. You deserve professional help immediately.",
            "You matter. Your death would create a void for people who care about you. These thoughts are temporary symptoms, not truth. Please reach out to a crisis line now.",
            "You've taken a brave step by expressing this. That part of you that reached out - that's the part that knows you need and deserve support. Please contact 988 today."
        ]
    },
    
    "self_harm": {
        "patterns": [
            "self harm", "cutting", "hurting myself", "harm", "scars", "bleed",
            "want to hurt", "urge to cut", "self injury"
        ],
        "responses": [
            "Self-harm might provide temporary relief, but it deepens the underlying pain. There are healthier ways to cope with intense emotions. A therapist can teach you alternatives.",
            "The urge to harm yourself is your nervous system's way of managing unbearable feelings. This is treatable. What if we explored alternative coping skills together?",
            "Your body and mind deserve gentleness. When the urge is strong, grounding techniques and distraction can help. Have you tried alternatives like ice on your skin or vigorous exercise?",
            "These urges signal you need support. A DBT therapist specializes in these exact struggles and can teach skills to manage emotions without self-harm.",
            "Please reach out for professional support. Self-harm responds well to therapy. Crisis line: 988. Can you commit to reaching out to a therapist this week?"
        ]
    },
    
    "coping_resilience": {
        "patterns": [
            "coping", "cope", "resilience", "strong", "getting through", "managing",
            "self-care", "meditation", "exercise", "therapy", "counseling", "support group",
            "breathing", "journaling", "art", "music", "nature", "creative", "helping others"
        ],
        "responses": [
            "The fact that you're actively coping shows real resilience. What strategies have been most helpful for you? Let's build on what's working.",
            "Self-care isn't selfish - it's essential maintenance. Regular exercise, sleep, and connection are scientifically proven to support mental health. What's one practice you could commit to this week?",
            "Creativity, whether through art, music, or writing, is powerful for processing emotions. Have you explored this as a coping tool? What used to bring you joy?",
            "Supporting others while managing your own challenges shows strength and wisdom. Remember: you can't pour from an empty cup. How are you taking care of yourself?",
            "These healthy coping strategies you're using - keep doing them. Professional support combined with self-care creates powerful change."
        ]
    },
    
    "gratitude_progress": {
        "patterns": [
            "better", "improving", "hopeful", "hope", "progress", "grateful", "thankful",
            "getting better", "positive", "good news", "celebrating", "proud", "proud of myself",
            "things are looking up", "feeling lighter", "breakthrough"
        ],
        "responses": [
            "I'm genuinely glad to hear you're experiencing improvement. What's contributed most to this positive shift? Recognizing this helps sustain the progress.",
            "Progress in mental health is rarely linear, but what you're describing shows real movement. What are you doing differently that's helping?",
            "Your gratitude and ability to notice improvements show psychological resilience. This mindset supports continued healing. What are three things you're grateful for today?",
            "Celebrating small wins is important - it builds momentum. What's one thing about yourself or your situation that you're proud of right now?",
            "You should feel proud of this progress. Whether it's professional support, personal effort, or both, you're doing the work. What's your next goal?"
        ]
    },
    
    "exploring_feelings": {
        "patterns": [
            "feel", "feeling", "emotion", "emotional", "understand", "why do i", "what does",
            "exploring", "wondering", "confused about", "don't understand", "why am i like this",
            "what does it mean", "is it normal"
        ],
        "responses": [
            "That's a great question to explore. Emotions often have roots in past experiences, current circumstances, and our nervous system state. What do you think might be underneath this feeling?",
            "It's healthy to question and understand your emotions. Often our feelings are telling us something important about our needs or values. What might this emotion be signaling?",
            "Many people experience what you're describing - you're definitely not alone. The fact that you're curious about your feelings shows self-awareness. Let's explore this together.",
            "Understanding the 'why' behind feelings is part of emotional intelligence. What was happening right before this feeling emerged?",
            "These questions are the foundation of self-understanding. There's no 'normal' - experiences vary widely. What's important is making sense of your own experience. What connections are you seeing?"
        ]
    },
    
    "professional_help": {
        "patterns": [
            "therapist", "therapy", "counselor", "counseling", "psychiatrist", "psychiatric",
            "medication", "doctor", "professional help", "mental health professional",
            "need help", "should i see", "how to find", "what kind of therapy"
        ],
        "responses": [
            "Professional support is a sign of strength, not weakness. Different approaches work for different people - CBT, DBT, psychodynamic therapy, and others. What feels like it might resonate with you?",
            "Finding the right therapist is important. Look for someone who specializes in your specific concerns and whom you feel comfortable with. Many offer free initial consultations. Would you like guidance?",
            "Medication can be helpful, especially combined with therapy. A psychiatrist can assess whether it's right for you. There's no shame in medication - it's a tool for healing.",
            "If you're in crisis, emergency services are appropriate. For ongoing support, a therapist can provide tools and insight that I, as an AI, cannot. Will you reach out?",
            "I'm honored to provide support, but I want to be clear: I'm not a replacement for professional mental health treatment. Have you considered reaching out to a professional?"
        ]
    },
    
    "boundaries_assertiveness": {
        "patterns": [
            "boundary", "boundaries", "assertive", "assertiveness", "say no", "stand up for myself",
            "people pleaser", "doormat", "overwhelmed by others", "not setting boundaries",
            "what do i do", "how to", "someone is", "they keep"
        ],
        "responses": [
            "Setting boundaries is an act of self-respect, not selfishness. What boundary do you need to set, and what's holding you back from setting it?",
            "People-pleasing often stems from a fear of rejection or conflict. But compromising your own needs creates resentment. What would assertiveness look like for you?",
            "You have a right to your needs, your time, and your emotions. What specific situation is pushing you to confront this boundary issue?",
            "Learning to say 'no' without explanation or guilt is powerful. Practice: 'No, that doesn't work for me.' How does that feel to consider?",
            "Assertiveness improves relationships, not damages them. People who respect you will adapt to your boundaries. Who is making it hardest to maintain your boundaries?"
        ]
    },
    
    "change_motivation": {
        "patterns": [
            "change", "want to change", "need to change", "can i change", "can things change",
            "motivation", "motivated", "not motivated", "lazy", "why can't i", "stuck",
            "how do i start", "first step", "where to begin"
        ],
        "responses": [
            "Change is possible, and you've already started by recognizing what needs to shift. What's your clearest vision of what change would look like?",
            "Motivation often follows action, not the other way around. Start small - one tiny change. What's one small thing you could do differently this week?",
            "What you're experiencing isn't laziness - it's often inertia or fear. What specifically scares you about making this change?",
            "Sustainable change requires understanding both the pain of staying the same and the benefit of changing. Which feels more powerful to you right now?",
            "You don't need to be motivated first. Start with commitment, even small. Show up for yourself. What's the absolute smallest first step you could take today?"
        ]
    },
    
    "mindfulness_present": {
        "patterns": [
            "mindfulness", "present", "being present", "moment", "now", "overthinking",
            "ruminating", "thinking too much", "can't stop thinking", "worried about future",
            "dwelling on past", "grounded", "grounding"
        ],
        "responses": [
            "Our minds naturally wander to past regrets or future worries. Mindfulness is about gently returning to the present moment where you're actually safe. Would you like to practice a grounding exercise?",
            "Rumination strengthens negative thought patterns. One powerful practice: notice the thought without judgment and redirect to your senses - what do you see, hear, feel, smell, taste?",
            "The present moment is where you have power to act. Your worry about the future is happening right now, in your mind. What's one thing you can actually control today?",
            "Overthinking feels productive, but usually isn't. Try setting aside worry time - say, 15 minutes - and give yourself permission to NOT think about it the rest of the day.",
            "Grounding reduces anxiety significantly. Try this: 5-4-3-2-1 - name 5 things you see, 4 you touch, 3 you hear, 2 you smell, 1 you taste. Want to try it now?"
        ]
    },
    
    "default": {
        "patterns": [],
        "responses": [
            "That's something worth exploring further. I'm genuinely curious - can you tell me more about what you mean by that?",
            "Thank you for sharing that. You're showing real insight by thinking about this. Help me understand what's happening beneath the surface.",
            "That's interesting and meaningful. What do you think led you to that realization? What matters about it to you?",
            "I can tell that's important to you. Your perspective matters. What would be possible if you could address this in a way that felt right?",
            "Thank you for trusting me with that. I want to understand how this is affecting you. How is it showing up in your daily life right now?"
        ]
    }
}

# Clinical intervention guidelines for sensitive topics
CRISIS_KEYWORDS = ["suicide", "kill myself", "end it", "don't want to live", "self harm", "cutting"]
CRISIS_RESPONSE = """
I want to be direct about something: if you're having thoughts of suicide or self-harm, please reach out for immediate help:

National Suicide Prevention Lifeline: 988 (call or text)
Crisis Text Line: Text HOME to 741741
International Association for Suicide Prevention: https://www.iasp.info/resources/Crisis_Centres/

Your life has value. These feelings are temporary, even though they feel permanent. Professional crisis counselors are trained to help you through this moment. Will you reach out to one of these services?
"""
