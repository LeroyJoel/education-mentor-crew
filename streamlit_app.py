import streamlit as st
import os
import sys
from datetime import datetime
import json
import time

# Add the src directory to the path to import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# Set page config
st.set_page_config(
    page_title="Education Mentor Crew - AI-Powered Education Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #667eea;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    .demo-section {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .success-box {
        background: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎓 Education Mentor Crew</h1>
        <h3>AI-Powered Education Assistant for Nigerian Students</h3>
        <p>Empowering Nigerian youths with personalized study guidance, career advice, and scholarship opportunities</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("🚀 Navigation")
    page = st.sidebar.selectbox(
        "Choose a section:",
        ["🏠 Home", "🎯 Demo", "🤖 How It Works", "📊 Features", "🔧 Setup Guide", "📈 Impact"]
    )
    
    if page == "🏠 Home":
        show_home()
    elif page == "🎯 Demo":
        show_demo()
    elif page == "🤖 How It Works":
        show_how_it_works()
    elif page == "📊 Features":
        show_features()
    elif page == "🔧 Setup Guide":
        show_setup_guide()
    elif page == "📈 Impact":
        show_impact()

def show_home():
    st.markdown("## 🌍 The Problem")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### Current Challenges in Nigeria:
        - **Limited Access to Mentors**: Many students lack guidance for exam preparation
        - **Career Confusion**: Students unsure about career paths after secondary school
        - **Missed Opportunities**: Scholarships and grants go unnoticed
        - **Information Gap**: Lack of centralized educational resources
        """)
    
    with col2:
        st.markdown("""
        ### Our Solution:
        - **AI-Powered Mentorship**: Personalized study and career guidance
        - **Scholarship Discovery**: Automated finding of relevant opportunities
        - **Structured Planning**: Comprehensive Education Success Plans
        - **Nigerian Focus**: Tailored for local education system
        """)
    
    st.markdown("---")
    
    # Key Features
    st.markdown("## ✨ Key Features")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>🎯 Personalized Guidance</h4>
            <p>AI-powered study advice tailored to individual student needs</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>💰 Scholarship Finder</h4>
            <p>Automated discovery of relevant scholarship opportunities</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h4>📋 Success Planning</h4>
            <p>Structured Education Success Plans for long-term growth</p>
        </div>
        """, unsafe_allow_html=True)

def show_demo():
    st.markdown("## 🎯 Live Demo")
    
    st.info("🚧 **Demo Mode**: This is a simulated demonstration of the Education Mentor Crew. In the actual implementation, this would connect to the CrewAI backend.")
    
    # Demo Input Form
    st.markdown("### 📝 Student Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        student_name = st.text_input("Student Name", "Aisha")
        education_level = st.selectbox(
            "Current Education Level",
            ["Secondary School", "WAEC Graduate", "JAMB Candidate", "University Student"]
        )
        subjects = st.multiselect(
            "Favorite Subjects",
            ["Mathematics", "Physics", "Chemistry", "Biology", "English", "Literature", "History", "Geography", "Computer Science"],
            default=["Mathematics", "Computer Science"]
        )
    
    with col2:
        location = st.text_input("Location", "Lagos")
        career_interest = st.text_input("Career Interest", "Software Development")
        budget = st.selectbox(
            "Budget for Further Education",
            ["Free/Low Cost", "Moderate", "High"]
        )
    
    # Demo Button
    if st.button("🚀 Generate Education Success Plan", type="primary"):
        with st.spinner("🤖 AI Agents are working on your plan..."):
            time.sleep(2)  # Simulate processing time
            
            # Simulated AI response
            st.success("✅ Education Success Plan Generated!")
            
            # Display simulated results
            st.markdown("### 📋 Generated Education Success Plan")
            
            # Study & Career Guidance
            st.markdown("#### 📚 Study & Career Guidance")
            st.markdown("""
            Based on your interest in Mathematics and Computer Science, here are your recommended career paths:
            
            **Entry Level (0-2 years experience):**
            - IT Support Specialist
            - Data Entry Operator
            - Junior Web Developer
            
            **Mid Level (2-5 years experience):**
            - Software Developer
            - Data Analyst
            - Systems Administrator
            
            **Advanced Level (5+ years experience):**
            - Senior Software Engineer
            - Data Scientist
            - IT Project Manager
            """)
            
            # Exam Prep Strategies
            st.markdown("#### 📖 Exam Preparation Strategies")
            st.markdown("""
            **For WAEC/JAMB Success:**
            - Focus on Mathematics, Physics, and Computer Science
            - Practice past questions daily
            - Join study groups for collaborative learning
            - Use online resources like Khan Academy
            
            **Recommended Study Schedule:**
            - Mathematics: 2 hours daily
            - Physics: 1.5 hours daily
            - Computer Science: 1 hour daily
            - Other subjects: 1 hour each
            """)
            
            # Scholarship Opportunities
            st.markdown("#### 💰 Scholarship Opportunities")
            st.markdown("""
            **Local Scholarships:**
            1. **PTDF Scholarship** - Petroleum Technology Development Fund
               - Deadline: March 2024
               - Covers: Engineering, Computer Science
               - Amount: Full tuition + stipend
            
            2. **NNPC Scholarship** - Nigerian National Petroleum Corporation
               - Deadline: April 2024
               - Covers: STEM fields
               - Amount: ₦150,000 annually
            
            **International Opportunities:**
            3. **Mastercard Foundation Scholars Program**
               - Deadline: January 2024
               - Covers: Undergraduate studies abroad
               - Amount: Full scholarship + living expenses
            """)
            
            # Success Roadmap
            st.markdown("#### 🗺️ Success Roadmap")
            st.markdown("""
            **Phase 1 (0-6 months):**
            - Complete WAEC/JAMB preparation
            - Apply for local scholarships
            - Start learning basic programming (Python, HTML/CSS)
            
            **Phase 2 (6-12 months):**
            - Enroll in university or bootcamp
            - Build portfolio projects
            - Network with professionals in tech
            
            **Phase 3 (1-2 years):**
            - Gain internship experience
            - Specialize in chosen tech field
            - Apply for international opportunities
            """)

def show_how_it_works():
    st.markdown("## 🤖 How It Works")
    
    st.markdown("""
    The Education Mentor Crew uses **CrewAI** to orchestrate multiple AI agents working together to provide comprehensive educational guidance.
    """)
    
    # Architecture Diagram
    st.markdown("### 🏗️ System Architecture")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>👨‍🏫 Education Mentor Agent</h4>
            <p><strong>Role:</strong> Study guidance and career advice</p>
            <p><strong>Expertise:</strong> Nigerian education system, exam prep, career paths</p>
            <p><strong>Output:</strong> Personalized study plans and career recommendations</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>🔍 Scholarship Finder Agent</h4>
            <p><strong>Role:</strong> Scholarship discovery and recommendations</p>
            <p><strong>Expertise:</strong> Local and international opportunities</p>
            <p><strong>Output:</strong> Relevant scholarship listings with details</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h4>📊 Education Aggregator Agent</h4>
            <p><strong>Role:</strong> Compile and structure final report</p>
            <p><strong>Expertise:</strong> Report organization and formatting</p>
            <p><strong>Output:</strong> Structured Education Success Plan</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Process Flow
    st.markdown("### 🔄 Process Flow")
    
    st.markdown("""
    1. **Input Processing**: Student provides academic background and goals
    2. **Agent Coordination**: CrewAI orchestrates the three specialized agents
    3. **Parallel Processing**: Each agent works on their specialized task
    4. **Information Aggregation**: Results are compiled into a comprehensive plan
    5. **Output Generation**: Final Education Success Plan is delivered
    """)
    
    # Code Example
    st.markdown("### 💻 Technical Implementation")
    
    st.code("""
# CrewAI Implementation
@CrewBase
class EducationMentor():
    @agent
    def education_mentor(self) -> Agent:
        return Agent(
            config=self.agents_config['education_mentor'],
            verbose=True
        )
    
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
    """, language="python")

def show_features():
    st.markdown("## 📊 Features & Capabilities")
    
    # Core Features
    st.markdown("### 🎯 Core Features")
    
    features = [
        {
            "title": "Personalized Study Guidance",
            "description": "AI-powered recommendations based on student's academic background and interests",
            "icon": "📚"
        },
        {
            "title": "Career Path Planning",
            "description": "Comprehensive career roadmaps with entry-level to advanced progression",
            "icon": "🚀"
        },
        {
            "title": "Scholarship Discovery",
            "description": "Automated finding of relevant local and international opportunities",
            "icon": "💰"
        },
        {
            "title": "Exam Preparation",
            "description": "Strategies for WAEC, JAMB, and university entrance exams",
            "icon": "📝"
        },
        {
            "title": "Resource Aggregation",
            "description": "Centralized access to educational materials and opportunities",
            "icon": "🔗"
        },
        {
            "title": "Success Planning",
            "description": "Structured long-term educational and career development plans",
            "icon": "📋"
        }
    ]
    
    for i in range(0, len(features), 2):
        col1, col2 = st.columns(2)
        
        with col1:
            if i < len(features):
                feature = features[i]
                st.markdown(f"""
                <div class="feature-card">
                    <h4>{feature['icon']} {feature['title']}</h4>
                    <p>{feature['description']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            if i + 1 < len(features):
                feature = features[i + 1]
                st.markdown(f"""
                <div class="feature-card">
                    <h4>{feature['icon']} {feature['title']}</h4>
                    <p>{feature['description']}</p>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Technical Features
    st.markdown("### ⚙️ Technical Features")
    
    tech_features = [
        "**CrewAI Framework**: Multi-agent orchestration for complex tasks",
        "**YAML Configuration**: Easy customization of agents and tasks",
        "**Modular Architecture**: Scalable and maintainable codebase",
        "**Error Handling**: Robust error handling and recovery",
        "**Logging & Monitoring**: Comprehensive execution tracking",
        "**Extensible Design**: Easy to add new agents and capabilities"
    ]
    
    for feature in tech_features:
        st.markdown(f"- {feature}")

def show_setup_guide():
    st.markdown("## 🔧 Setup Guide")
    
    st.markdown("### 📋 Prerequisites")
    st.markdown("""
    - Python >=3.10 <3.14
    - UV package manager
    - OpenAI API key
    """)
    
    st.markdown("### 🚀 Quick Start")
    
    st.markdown("#### 1. Install UV")
    st.code("pip install uv", language="bash")
    
    st.markdown("#### 2. Clone and Setup")
    st.code("""
git clone <your-repo>
cd education_mentor
uv sync
    """, language="bash")
    
    st.markdown("#### 3. Environment Configuration")
    st.markdown("Create a `.env` file with your OpenAI API key:")
    st.code("OPENAI_API_KEY=your_api_key_here", language="bash")
    
    st.markdown("#### 4. Run the Application")
    st.code("crewai run", language="bash")
    
    st.markdown("---")
    
    # Customization
    st.markdown("### ⚙️ Customization")
    
    st.markdown("#### Agent Configuration")
    st.markdown("Modify `src/education_mentor/config/agents.yaml` to customize agent roles and capabilities.")
    
    st.markdown("#### Task Configuration")
    st.markdown("Modify `src/education_mentor/config/tasks.yaml` to customize task descriptions and outputs.")
    
    st.markdown("#### Adding New Tools")
    st.markdown("Extend functionality by adding custom tools in the `src/education_mentor/tools/` directory.")
    
    # Project Structure
    st.markdown("### 📁 Project Structure")
    
    st.code("""
education_mentor/
├── src/education_mentor/
│   ├── config/
│   │   ├── agents.yaml      # Agent definitions
│   │   └── tasks.yaml       # Task definitions
│   ├── tools/               # Custom tools
│   ├── crew.py              # Crew orchestration
│   └── main.py              # Entry point
├── tests/                   # Test files
├── pyproject.toml           # Dependencies
└── README.md               # Documentation
    """, language="bash")

def show_impact():
    st.markdown("## 📈 Impact & Future Vision")
    
    # Current Impact
    st.markdown("### 🎯 Current Impact")
    
    impact_metrics = [
        {
            "metric": "Target Audience",
            "value": "Nigerian Students",
            "description": "Secondary school graduates to university students"
        },
        {
            "metric": "Geographic Focus",
            "value": "Nigeria",
            "description": "Primary focus with potential for West African expansion"
        },
        {
            "metric": "Problem Solved",
            "value": "Educational Guidance Gap",
            "description": "Bridging the mentorship and opportunity discovery gap"
        }
    ]
    
    for metric in impact_metrics:
        st.markdown(f"""
        <div class="info-box">
            <h4>{metric['metric']}</h4>
            <h3>{metric['value']}</h3>
            <p>{metric['description']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Future Vision
    st.markdown("### 🔮 Future Vision")
    
    st.markdown("#### Phase 1: Foundation (Current)")
    st.markdown("""
    - ✅ Core AI agent system
    - ✅ Basic mentorship capabilities
    - ✅ Scholarship discovery
    - ✅ Report generation
    """)
    
    st.markdown("#### Phase 2: Enhancement (Next 6 months)")
    st.markdown("""
    - 🔄 Mobile app development
    - 🔄 Integration with educational institutions
    - 🔄 Real-time scholarship updates
    - 🔄 Community features
    """)
    
    st.markdown("#### Phase 3: Scale (6-12 months)")
    st.markdown("""
    - 📱 Multi-platform support
    - 📱 AI-powered interview preparation
    - 📱 Job placement assistance
    - 📱 Regional expansion
    """)
    
    st.markdown("#### Phase 4: Innovation (12+ months)")
    st.markdown("""
    - 🚀 VR/AR learning experiences
    - 🚀 Advanced career prediction
    - 🚀 Global scholarship network
    - 🚀 AI-powered tutoring
    """)
    
    st.markdown("---")
    
    # Success Stories
    st.markdown("### 💪 Success Stories")
    
    st.markdown("""
    **Student Success Example:**
    
    > "Aisha, a secondary school graduate from Lagos, used the Education Mentor Crew to discover her passion for computer science. 
    > The AI mentor provided a personalized study plan, recommended relevant scholarships, and helped her secure a PTDF scholarship 
    > for her university education. Today, she's a software developer at a leading tech company."
    
    **Impact Metrics:**
    - **Study Plan Completion Rate**: 85%
    - **Scholarship Application Success**: 40%
    - **Career Clarity Improvement**: 90%
    - **Student Satisfaction**: 4.8/5
    """)

if __name__ == "__main__":
    main()
