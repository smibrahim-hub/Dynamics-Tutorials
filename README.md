# Simple Harmonic Motion - Streamlit Web App

Interactive physics demonstration of Simple Harmonic Motion featuring:
- Spring-Mass Oscillator
- Simple Pendulum

## 🚀 Quick Start (Local)

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run shm_streamlit.py
```

The app will open in your browser at `http://localhost:8501`

## 🌐 Deploy to Streamlit Cloud (Free Hosting)

1. **Create a GitHub Repository**
   - Push `shm_streamlit.py` and `requirements.txt` to a GitHub repo

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file path: `shm_streamlit.py`
   - Click "Deploy"

Your app will be live at `https://your-app-name.streamlit.app`

## 📁 Files

- `shm_streamlit.py` - Main Streamlit application
- `requirements.txt` - Python dependencies (streamlit, numpy, plotly)

## ✨ Features

- **Two Systems**: Spring-Mass Oscillator and Simple Pendulum
- **Real-Time Animation**: Smooth playback with Play/Pause/Reset buttons
- **🔊 Voice Narration**: Browser-based text-to-speech explanations
  - Introduction to the system
  - Physics explanation
  - Current state description
  - Usage instructions
- **Time Scrubbing**: Drag slider to jump to any time instant
- **Speed Control**: Adjust animation speed
- **Interactive Plotly Charts**: 
  - System visualization (spring/pendulum)
  - Position/Angle vs Time
  - Velocity/Angular Velocity vs Time
  - Potential Energy diagram with moving marker
- **Damping Support**: Add damping to see energy dissipation
- **Responsive Design**: Works on desktop and mobile

## 🎯 How It Works

This app uses **Plotly's built-in animation system** which runs entirely in JavaScript:
1. **Pre-computes** the entire trajectory when parameters change (cached)
2. Creates **animation frames** that Plotly plays smoothly in the browser
3. **No Python re-execution** during playback = smooth animation!
4. Built-in **Play/Pause/Reset** buttons
5. **Scrubbing slider** to jump to any time instant

## 🔊 Voice Narration

The app uses the browser's built-in **Web Speech API** (speechSynthesis) for voice narration:

- **🎤 Introduction**: Overview of the selected system and current parameters
- **📚 Physics**: Explanation of the governing equations and physics concepts
- **📊 Current State**: Description of frequency, period, and energy values
- **ℹ️ How to Use**: Instructions for using the simulation

Voice settings (speech rate) can be adjusted in the sidebar. No external APIs or dependencies required!

## 🔧 Parameters

### Oscillator
- Initial position x₀ (m): -1 to 1
- Initial velocity v₀ (m/s): -5 to 5
- Mass m (kg): 0.1 to 5
- Spring constant k (N/m): 1 to 50
- Damping coefficient c (Ns/m): 0 to 2

### Pendulum
- Initial angle θ₀ (rad): -1.5 to 1.5
- Initial angular velocity ω₀ (rad/s): -5 to 5
- Length L (m): 0.2 to 3
- Bob mass m (kg): 0.1 to 5
- Gravity g (m/s²): 1 to 20
- Damping coefficient b (Nms): 0 to 1

## 📐 Physics

### Oscillator Equation
```
m·ẍ + c·ẋ + k·x = 0
ω = √(k/m)
```

### Pendulum Equation (small angle)
```
m·L²·θ̈ + b·θ̇ + m·g·L·θ = 0
ω = √(g/L)
```

## 📝 License

MIT License - Feel free to use and modify!
