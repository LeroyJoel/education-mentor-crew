#!/usr/bin/env python3
"""
Quick Demo Script for Education Mentor Crew
This script helps you test the Streamlit app before the hackathon presentation.
"""

import subprocess
import sys
import os
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    print("🔍 Checking dependencies...")
    
    try:
        import streamlit
        print(f"✅ Streamlit {streamlit.__version__} is installed")
    except ImportError:
        print("❌ Streamlit not found. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "streamlit"])
    
    try:
        import crewai
        print(f"✅ CrewAI is available")
    except ImportError:
        print("⚠️  CrewAI not found. Run 'uv sync' first for full functionality.")
    
    print("✅ Dependencies check complete!\n")

def run_streamlit():
    """Run the Streamlit app."""
    print("🚀 Starting Streamlit app...")
    print("📱 The app will open in your default browser")
    print("🌐 If it doesn't open automatically, go to: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the app\n")
    
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port", "8501",
            "--server.headless", "false"
        ])
    except KeyboardInterrupt:
        print("\n🛑 Streamlit app stopped")
    except Exception as e:
        print(f"❌ Error running Streamlit: {e}")

def show_demo_tips():
    """Show demo tips for the hackathon."""
    print("🎯 DEMO TIPS FOR HACKATHON:")
    print("=" * 50)
    print("1. 🏠 Start with the 'Home' section to explain the problem")
    print("2. 🎯 Use the 'Demo' section for live demonstration")
    print("3. 🤖 Show 'How It Works' to explain the AI architecture")
    print("4. 📊 Use 'Features' to highlight technical capabilities")
    print("5. 🔧 Use 'Setup Guide' to show technical depth")
    print("6. 📈 End with 'Impact' to show future vision")
    print("\n💡 DEMO SCENARIO:")
    print("- Student Name: Aisha")
    print("- Education Level: Secondary School")
    print("- Subjects: Mathematics, Computer Science")
    print("- Location: Lagos")
    print("- Career Interest: Software Development")
    print("- Budget: Free/Low Cost")
    print("\n🎬 Click 'Generate Education Success Plan' to show the magic!")

def main():
    """Main function to run the demo setup."""
    print("🎓 Education Mentor Crew - Demo Quick Start")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("streamlit_app.py").exists():
        print("❌ Error: streamlit_app.py not found!")
        print("Make sure you're in the education_mentor directory")
        return
    
    # Check dependencies
    check_dependencies()
    
    # Show demo tips
    show_demo_tips()
    
    # Ask user if they want to run the app
    print("\n" + "=" * 50)
    response = input("🚀 Ready to launch the Streamlit app? (y/n): ").lower().strip()
    
    if response in ['y', 'yes']:
        run_streamlit()
    else:
        print("📝 You can run the app later with: streamlit run streamlit_app.py")
        print("📚 Check PRESENTATION_WALKTHROUGH.md for presentation tips")

if __name__ == "__main__":
    main()
