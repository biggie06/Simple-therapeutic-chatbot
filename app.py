#!/usr/bin/env python3
"""
Therapeutic Chatbot - Streamlit Web Interface
A modern, responsive mental health support interface with dynamic conversation.
"""

import streamlit as st
from chatbot_nlp import generate_dynamic_response, ConversationMemory
from chatbot_intents import INTENTS

# Configure Streamlit page
st.set_page_config(
    page_title="Therapeutic Support Companion",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #1565c0;
    }
    .bot-message {
        background-color: #f1f8e9;
        border-left: 4px solid #2e7d32;
    }
    .crisis-message {
        background-color: #ffebee;
        border-left: 4px solid #c62828;
        font-weight: bold;
    }
    .header {
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        padding: 2rem;
        background: rgba(0,0,0,0.1);
        border-radius: 10px;
    }
    .header h1 {
        margin: 0;
        font-size: 2.5rem;
    }
    .header p {
        margin: 0.5rem 0 0 0;
        font-size: 0.95rem;
        opacity: 0.95;
    }
    .disclaimer {
        background-color: #fff3e0;
        padding: 1rem;
        border-left: 4px solid #f57c00;
        border-radius: 5px;
        margin-bottom: 1.5rem;
        font-size: 0.9rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if "memory" not in st.session_state:
    st.session_state.memory = ConversationMemory()

if "name" not in st.session_state:
    st.session_state.name = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_ended" not in st.session_state:
    st.session_state.conversation_ended = False

# Header
st.markdown("""
    <div class="header">
        <h1>Therapeutic Support Companion</h1>
        <p>Evidence-based Support | Non-judgmental | Confidential Space</p>
        <p style="font-size: 0.85rem; margin-top: 1rem;">For crisis situations, contact 988 (Suicide & Crisis Lifeline)</p>
    </div>
    """, unsafe_allow_html=True)

# Disclaimer
st.markdown("""
    <div class="disclaimer">
        <strong>Important:</strong> I'm here to provide compassionate support and encourage professional help when needed. 
        I'm not a replacement for a licensed therapist. If you're in crisis, please call 988 or go to your nearest emergency room.
    </div>
    """, unsafe_allow_html=True)

# Name collection
if st.session_state.name is None and not st.session_state.conversation_ended:
    col1, col2 = st.columns([3, 1])
    with col1:
        name_input = st.text_input(
            "What's your name? (optional)",
            placeholder="Enter your name or press Enter to skip",
            key="name_input"
        )
    with col2:
        if st.button("Start", key="start_btn"):
            if name_input:
                st.session_state.name = name_input
            else:
                st.session_state.name = ""
            st.rerun()
    
    if not st.session_state.name:
        st.info("Press 'Start' to begin our conversation")
        st.stop()

# Display chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    elif message["role"] == "crisis":
        with st.chat_message("assistant"):
            st.markdown(f'<div class="crisis-message">{message["content"]}</div>', unsafe_allow_html=True)
    else:
        st.chat_message("assistant").write(message["content"])

# Initial greeting (only once)
if len(st.session_state.messages) == 0 and st.session_state.name is not None:
    name_part = f", {st.session_state.name}" if st.session_state.name else ""
    greeting = f"Hello{name_part}! I'm here to listen and support you. Feel free to share what's on your mind."
    st.session_state.messages.append({"role": "assistant", "content": greeting})
    st.rerun()

# Chat input
if not st.session_state.conversation_ended:
    user_input = st.chat_input(
        "Share what's on your mind...",
        key="chat_input",
        disabled=st.session_state.conversation_ended
    )
    
    if user_input:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        st.chat_message("user").write(user_input)
        
        # Generate bot response
        response, intent = generate_dynamic_response(
            user_input,
            st.session_state.memory,
            st.session_state.name if st.session_state.name else None
        )
        
        # Display bot response
        if intent == "suicidal_crisis":
            st.session_state.messages.append({"role": "crisis", "content": response})
            with st.chat_message("assistant"):
                st.markdown(f'<div class="crisis-message">{response}</div>', unsafe_allow_html=True)
            st.warning("If you're in immediate danger, please call 911 or go to your nearest emergency room.")
        else:
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.chat_message("assistant").write(response)
        
        # Check if conversation should end (only on explicit farewell patterns)
        farewell_triggers = ["goodbye", "bye", "see you", "farewell", "exit", "quit"]
        if any(trigger in user_input.lower() for trigger in farewell_triggers) and intent == "farewell":
            st.session_state.conversation_ended = True
            st.rerun()

# End of conversation UI
if st.session_state.conversation_ended:
    st.success("Thank you for talking with me today. Remember, you're never alone. Take care of yourself.")
    col1, col2, col3 = st.columns(3)
    with col2:
        if st.button("Start New Conversation", key="restart_btn"):
            st.session_state.memory = ConversationMemory()
            st.session_state.name = None
            st.session_state.messages = []
            st.session_state.conversation_ended = False
            st.rerun()

# Sidebar with resources
with st.sidebar:
    st.markdown("## Resources")
    st.markdown("""
    **Crisis Support:**
    - **988 Suicide & Crisis Lifeline:** Call or text 988
    - **Crisis Text Line:** Text HOME to 741741
    - **International Association for Suicide Prevention:** https://www.iasp.info/resources/Crisis_Centres/
    
    **Mental Health Support:**
    - NAMI Helpline: 1-800-950-NAMI
    - SAMHSA National Helpline: 1-800-662-4357
    """)
    
    st.markdown("---")
    st.markdown("""
    **About This Chatbot:**
    
    This is a therapeutic support tool designed to:
    - Listen without judgment
    - Validate your feelings
    - Encourage professional help when needed
    - Provide evidence-based responses
    
    **Remember:** Professional mental health support is invaluable. This tool complements, not replaces, therapy.
    """)
