# Education Mentor Crew  

## 🌍 Problem  
Students in Nigeria often lack access to mentors for exam guidance and career advice. Many also miss out on scholarships because they don’t know where to look.  

## 💡 Solution  
The **Education Mentor Crew** is an AI-powered education assistant powered by [crewAI](https://www.crewai.com/) that:  
- Provides personalized study and career advice.  
- Finds scholarships relevant to Nigerian students.  
- Aggregates everything into a structured **Education Success Plan**.  

## ⚙️ How It Works  
1. Student describes their academic background and needs.  
2. Mentor agent provides study guidance and exam prep tips.  
3. Scholarship finder searches for opportunities.  
4. Aggregator compiles a full Education Success Plan.  

## 📊 Example  
**Input:**  
I just finished secondary school in Lagos and I like computers. What jobs can I do?

**Output:**  
- Entry-level jobs (IT Support, Data Entry, Social Media Manager)  
- Free training programs (Google IT Cert, ALX, DSN Bootcamps)  
- Roadmap: IT Support → Data Analyst → Software Developer  

## 🚀 Impact  
Empowers Nigerian youths to find meaningful jobs, upskill effectively, and plan for long-term career growth.  

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/education_mentor/config/agents.yaml` to define your agents
- Modify `src/education_mentor/config/tasks.yaml` to define your tasks
- Modify `src/education_mentor/crew.py` to add your own logic, tools and specific args
- Modify `src/education_mentor/main.py` to add custom inputs for your agents and tasks

## Running the Project

### Option 1: Run the CrewAI Backend

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the education-mentor Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.

### Option 2: Run the Streamlit Demo App

For a user-friendly demo interface, run the Streamlit app:

```bash
# Install additional dependencies
pip install -r requirements.txt

# Run the Streamlit app
streamlit run streamlit_app.py
```

The Streamlit app provides:
- 🎯 Interactive demo of the Education Mentor Crew
- 📊 Visual representation of features and capabilities
- 🔧 Setup guide and technical documentation
- 📈 Impact metrics and future vision
- 📱 Mobile-responsive design for all devices

**Access the app**: Open your browser and navigate to `http://localhost:8501`

## Understanding Your Crew

The education-mentor Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

## 🎯 Demo & Presentation

### Streamlit Demo App
The project includes a comprehensive Streamlit demo application (`streamlit_app.py`) that showcases:
- **Interactive Demo**: Simulated AI agent interaction
- **Feature Showcase**: Visual representation of capabilities
- **Technical Documentation**: Setup guides and architecture details
- **Impact Metrics**: Success stories and future vision

### Presentation Materials
- **`PRESENTATION_WALKTHROUGH.md`**: Complete presentation guide with timing, talking points, and demo flow
- **Demo Scenarios**: Multiple student profiles for different use cases
- **Judging Criteria**: Alignment with hackathon evaluation standards
- **Troubleshooting**: Common issues and backup plans

### Quick Demo Setup
```bash
# Install demo dependencies
pip install -r requirements.txt

# Launch demo app
streamlit run streamlit_app.py

# Access at http://localhost:8501
```

## 📁 Project Structure

```
education_mentor/
├── src/education_mentor/          # Core CrewAI implementation
│   ├── config/
│   │   ├── agents.yaml           # Agent definitions and roles
│   │   └── tasks.yaml            # Task descriptions and workflows
│   ├── tools/                    # Custom tools and utilities
│   ├── crew.py                   # Crew orchestration logic
│   └── main.py                   # Entry point and CLI commands
├── streamlit_app.py              # 🆕 Interactive demo application
├── requirements.txt              # 🆕 Demo app dependencies
├── PRESENTATION_WALKTHROUGH.md   # 🆕 Complete presentation guide
├── tests/                        # Test files
├── pyproject.toml                # Project configuration and dependencies
└── README.md                     # This documentation file
```

## 🚀 Getting Started

1. **Clone the repository**
2. **Install dependencies**: `uv sync` (for CrewAI) + `pip install -r requirements.txt` (for demo)
3. **Configure OpenAI API**: Add your key to `.env` file
4. **Run the demo**: `streamlit run streamlit_app.py`


