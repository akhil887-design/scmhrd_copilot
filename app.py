import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="SCMHRD Leadership Co-Pilot",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for SCMHRD Blue and Gold Theme
st.markdown("""
<style>
    /* Main theme colors - SCMHRD Blue and Gold */
    :root {
        --scmhrd-blue: #1e3a5f;
        --scmhrd-gold: #d4a534;
        --scmhrd-light-blue: #2c5282;
        --scmhrd-cream: #f8f5e6;
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #1e3a5f 0%, #2c5282 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .main-header h1 {
        color: #d4a534;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .main-header p {
        color: #ffffff;
        font-size: 1.1rem;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e3a5f 0%, #2c5282 100%);
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: white;
    }
    
    [data-testid="stSidebar"] label {
        color: white !important;
    }
    
    /* Card styling */
    .metric-card {
        background: linear-gradient(135deg, #1e3a5f 0%, #2c5282 100%);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #d4a534;
        color: white;
        margin-bottom: 1rem;
    }
    
    .metric-card h3 {
        color: #d4a534;
        margin-bottom: 0.5rem;
    }
    
    .metric-card .value {
        font-size: 2rem;
        font-weight: bold;
        color: white;
    }
    
    /* Feature card */
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #1e3a5f;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin-bottom: 1rem;
    }
    
    .feature-card h3 {
        color: #1e3a5f;
        border-bottom: 2px solid #d4a534;
        padding-bottom: 0.5rem;
    }
    
    /* Chat message styling */
    .user-message {
        background: #1e3a5f;
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        margin-left: 20%;
    }
    
    .bot-message {
        background: #f8f5e6;
        color: #1e3a5f;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        margin-right: 20%;
        border: 1px solid #d4a534;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #1e3a5f 0%, #2c5282 100%);
        color: white;
        border: 2px solid #d4a534;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #d4a534 0%, #b8922d 100%);
        color: #1e3a5f;
    }
    
    /* Text area styling */
    .stTextArea textarea {
        border: 2px solid #1e3a5f;
        border-radius: 5px;
    }
    
    .stTextArea textarea:focus {
        border-color: #d4a534;
        box-shadow: 0 0 0 2px rgba(212, 165, 52, 0.2);
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #f8f5e6;
        border-radius: 5px;
        color: #1e3a5f;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #1e3a5f !important;
        color: #d4a534 !important;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 1rem;
        color: #1e3a5f;
        border-top: 2px solid #d4a534;
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🎓 SCMHRD Leadership Co-Pilot</h1>
    <p>Empowering Future Business Leaders with AI-Driven Insights</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 📚 Navigation")
    st.markdown("---")
    
    feature = st.radio(
        "Select Feature:",
        ["🏠 Home", "📄 Case Study Summarizer", "💬 HR Interview Bot", "📊 Leadership Dashboard"],
        index=0
    )
    
    st.markdown("---")
    st.markdown("### About SCMHRD")
    st.markdown("""
    Symbiosis Centre for Management and Human Resource Development (SCMHRD) 
    is a premier B-school focused on developing industry-ready leaders.
    """)
    
    st.markdown("---")
    st.markdown("##### Powered by AI ✨")

# Initialize session state for chat
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "case_summary" not in st.session_state:
    st.session_state.case_summary = ""

# HR Interview Bot responses
hr_responses = {
    "greeting": [
        "Hello! Welcome to your HR interview practice session. I'm here to help you prepare for your placement interviews. How are you feeling today?",
        "Hi there! I'm your HR Interview practice bot. Let's work together to boost your confidence. What area would you like to focus on?"
    ],
    "strength": [
        "Great question to prepare for! When discussing strengths, remember the STAR method. Share a specific example where your strength made a measurable impact. What strength would you like to highlight?",
        "Excellent! For strengths, focus on qualities relevant to the role. Back them with concrete examples. Common strengths include: leadership, analytical thinking, communication, and adaptability."
    ],
    "weakness": [
        "When discussing weaknesses, show self-awareness and growth mindset. Pick a genuine weakness, but one you're actively working to improve. Avoid clichés like 'I'm a perfectionist' unless you have a real example.",
        "Smart to prepare this! Frame your weakness as an area of development. Show what steps you're taking to improve. For example: 'I sometimes take on too much, but I've started using project management tools to better delegate.'"
    ],
    "leadership": [
        "Leadership is key for SCMHRD graduates! Prepare examples showing: 1) Taking initiative, 2) Motivating others, 3) Handling conflicts, 4) Achieving team goals. Can you think of a specific leadership situation?",
        "For leadership questions, remember these elements: Vision setting, Team motivation, Conflict resolution, Results delivery. Share stories from academics, internships, or extracurriculars."
    ],
    "default": [
        "That's a thoughtful question! In HR interviews, authenticity matters most. Would you like me to help you structure your answer using the STAR method (Situation, Task, Action, Result)?",
        "Good point to consider! Remember, HR interviews assess cultural fit and soft skills. Be genuine, show enthusiasm for the company, and demonstrate your values align with theirs.",
        "Let me help you with that! Key HR interview tips: 1) Research the company culture, 2) Prepare 3-4 strong examples, 3) Practice but don't memorize, 4) Ask thoughtful questions. What specific aspect would you like to explore?"
    ]
}

def get_bot_response(user_input):
    """Generate a response based on user input keywords."""
    user_input_lower = user_input.lower()
    
    if any(word in user_input_lower for word in ["hi", "hello", "hey", "start"]):
        return random.choice(hr_responses["greeting"])
    elif any(word in user_input_lower for word in ["strength", "strong", "good at"]):
        return random.choice(hr_responses["strength"])
    elif any(word in user_input_lower for word in ["weakness", "weak", "improve", "development"]):
        return random.choice(hr_responses["weakness"])
    elif any(word in user_input_lower for word in ["leader", "leadership", "lead", "team"]):
        return random.choice(hr_responses["leadership"])
    else:
        return random.choice(hr_responses["default"])

def generate_summary(text):
    """Generate a basic summary of the case study."""
    sentences = text.replace('\n', ' ').split('.')
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
    
    if len(sentences) == 0:
        return "Please provide more text for a meaningful summary."
    
    # Simple extractive summary - take key sentences
    num_sentences = min(5, len(sentences))
    summary_sentences = sentences[:num_sentences]
    
    summary = f"""
**📋 Case Study Summary**

**Key Points Identified:**
"""
    for i, sent in enumerate(summary_sentences, 1):
        summary += f"\n{i}. {sent.strip()}."
    
    word_count = len(text.split())
    summary += f"""

---
**📊 Analysis Metrics:**
- Original Word Count: {word_count}
- Summary Points: {num_sentences}
- Compression Ratio: {round((num_sentences * 20 / word_count) * 100, 1)}%

**💡 Recommended Actions:**
- Identify the core business problem
- Analyze stakeholder perspectives
- Evaluate alternative solutions
- Consider implementation challenges
"""
    return summary

# Main content based on selection
if feature == "🏠 Home":
    st.markdown("## Welcome to SCMHRD Leadership Co-Pilot")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>📄 Case Study Summarizer</h3>
            <p>Paste any case study and get instant AI-powered summaries with key insights and action points.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>💬 HR Interview Bot</h3>
            <p>Practice your HR interview skills with our intelligent chatbot. Get feedback and tips for improvement.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>📊 Leadership Dashboard</h3>
            <p>Track your progress with sample leadership metrics and performance analytics.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.info("👈 **Select a feature from the sidebar to get started!**")

elif feature == "📄 Case Study Summarizer":
    st.markdown("## 📄 Case Study Summarizer")
    st.markdown("*Paste your case study text below to generate an AI-powered summary with key insights.*")
    
    st.markdown("---")
    
    case_text = st.text_area(
        "Paste your case study here:",
        height=300,
        placeholder="Enter or paste your case study content here...\n\nExample: Company XYZ faced a significant challenge when their market share dropped by 15% over two quarters. The CEO needed to decide between three strategic options..."
    )
    
    col1, col2 = st.columns([1, 4])
    with col1:
        summarize_btn = st.button("📝 Summarize", use_container_width=True)
    with col2:
        clear_btn = st.button("🗑️ Clear", use_container_width=True)
    
    if summarize_btn and case_text:
        with st.spinner("Analyzing case study..."):
            import time
            time.sleep(1)  # Simulate processing
            st.session_state.case_summary = generate_summary(case_text)
    
    if clear_btn:
        st.session_state.case_summary = ""
        st.rerun()
    
    if st.session_state.case_summary:
        st.markdown("---")
        st.markdown(st.session_state.case_summary)

elif feature == "💬 HR Interview Bot":
    st.markdown("## 💬 HR Interview Practice Bot")
    st.markdown("*Practice your interview skills with our AI-powered HR bot. Type your questions or responses below.*")
    
    st.markdown("---")
    
    # Display chat history
    chat_container = st.container()
    
    with chat_container:
        if not st.session_state.chat_history:
            st.markdown("""
            <div class="bot-message">
                <strong>🤖 HR Bot:</strong><br>
                Hello! Welcome to your HR interview practice session. I'm here to help you prepare for your placement interviews. 
                You can ask me about common HR questions, how to answer them, or practice your responses. What would you like to discuss?
            </div>
            """, unsafe_allow_html=True)
        
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.markdown(f"""
                <div class="user-message">
                    <strong>👤 You:</strong><br>
                    {message["content"]}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="bot-message">
                    <strong>🤖 HR Bot:</strong><br>
                    {message["content"]}
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick prompts
    st.markdown("**Quick Topics:**")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("💪 Strengths"):
            user_input = "How should I answer questions about my strengths?"
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            st.session_state.chat_history.append({"role": "bot", "content": get_bot_response(user_input)})
            st.rerun()
    
    with col2:
        if st.button("🎯 Weaknesses"):
            user_input = "How do I talk about my weaknesses?"
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            st.session_state.chat_history.append({"role": "bot", "content": get_bot_response(user_input)})
            st.rerun()
    
    with col3:
        if st.button("👑 Leadership"):
            user_input = "Tell me about leadership questions"
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            st.session_state.chat_history.append({"role": "bot", "content": get_bot_response(user_input)})
            st.rerun()
    
    with col4:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()
    
    # User input
    user_input = st.chat_input("Type your message here...")
    
    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        bot_response = get_bot_response(user_input)
        st.session_state.chat_history.append({"role": "bot", "content": bot_response})
        st.rerun()

elif feature == "📊 Leadership Dashboard":
    st.markdown("## 📊 Leadership Development Dashboard")
    st.markdown("*Track your leadership journey with comprehensive metrics and analytics.*")
    
    st.markdown("---")
    
    # Sample metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>📚 Case Studies</h3>
            <div class="value">24</div>
            <small>Completed this semester</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>💬 Mock Interviews</h3>
            <div class="value">12</div>
            <small>Practice sessions done</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>👥 Team Projects</h3>
            <div class="value">8</div>
            <small>Leadership roles taken</small>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>⭐ Skill Score</h3>
            <div class="value">87%</div>
            <small>Overall assessment</small>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Skill Development Progress")
        
        skills_data = pd.DataFrame({
            'Skill': ['Communication', 'Strategic Thinking', 'Team Leadership', 'Problem Solving', 'Decision Making', 'Emotional Intelligence'],
            'Current Score': [85, 78, 82, 88, 75, 80],
            'Target Score': [95, 90, 90, 95, 85, 90]
        })
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            name='Current Score',
            x=skills_data['Skill'],
            y=skills_data['Current Score'],
            marker_color='#1e3a5f'
        ))
        fig.add_trace(go.Bar(
            name='Target Score',
            x=skills_data['Skill'],
            y=skills_data['Target Score'],
            marker_color='#d4a534'
        ))
        fig.update_layout(
            barmode='group',
            height=400,
            xaxis_tickangle=-45,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📊 Monthly Activity Trend")
        
        months = ['Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'Jan']
        activities = [12, 18, 15, 22, 20, 24]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=months,
            y=activities,
            mode='lines+markers',
            name='Activities',
            line=dict(color='#1e3a5f', width=3),
            marker=dict(size=10, color='#d4a534')
        ))
        fig.update_layout(
            height=400,
            xaxis_title="Month",
            yaxis_title="Number of Activities"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Leadership competencies radar chart
    st.markdown("### 🎯 Leadership Competency Assessment")
    
    categories = ['Vision & Strategy', 'People Management', 'Communication', 
                  'Decision Making', 'Innovation', 'Execution']
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=[82, 78, 85, 75, 80, 88],
        theta=categories,
        fill='toself',
        name='Your Score',
        fillcolor='rgba(30, 58, 95, 0.5)',
        line=dict(color='#1e3a5f')
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=[90, 90, 90, 90, 90, 90],
        theta=categories,
        fill='toself',
        name='Target',
        fillcolor='rgba(212, 165, 52, 0.3)',
        line=dict(color='#d4a534')
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=True,
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Recent activities
    st.markdown("### 📋 Recent Activities")
    
    activities_df = pd.DataFrame({
        'Date': ['Jan 15, 2026', 'Jan 12, 2026', 'Jan 10, 2026', 'Jan 8, 2026', 'Jan 5, 2026'],
        'Activity': ['Case Study: Digital Transformation', 'Mock HR Interview', 'Team Leadership Workshop', 'Strategy Simulation', 'Communication Skills Session'],
        'Type': ['Case Study', 'Interview Prep', 'Workshop', 'Simulation', 'Skill Building'],
        'Score': ['92%', '88%', '95%', '85%', '90%'],
        'Status': ['✅ Completed', '✅ Completed', '✅ Completed', '✅ Completed', '✅ Completed']
    })
    
    st.dataframe(activities_df, use_container_width=True, hide_index=True)

# Footer
st.markdown("---")
st.markdown("""
<div class="footer">
    <p><strong>SCMHRD Leadership Co-Pilot</strong> | Symbiosis Centre for Management and Human Resource Development</p>
    <p>Built with ❤️ for future business leaders</p>
</div>
""", unsafe_allow_html=True)
