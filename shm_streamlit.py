"""
Simple Harmonic Motion - Streamlit Web Application with Voiceover
==================================================================
Interactive demonstration with REAL-TIME ANIMATION and VOICE NARRATION
using browser's built-in speechSynthesis API.

Run with: streamlit run shm_streamlit.py

Author: Claude
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="Simple Harmonic Motion",
    page_icon="🎢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 0.8rem;
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 15px;
    }
    .voice-btn {
        background-color: #28a745;
        color: white;
        padding: 10px 20px;
        border-radius: 5px;
        border: none;
        cursor: pointer;
        margin: 5px;
    }
    .voice-btn:hover {
        background-color: #218838;
    }
</style>
""", unsafe_allow_html=True)


# ==================== VOICEOVER FUNCTIONS ====================

def speak_text(text, rate=1.0, pitch=1.0):
    """Generate JavaScript to speak text using browser's speechSynthesis"""
    js_code = f"""
    <script>
        // Cancel any ongoing speech
        window.speechSynthesis.cancel();
        
        // Create new utterance
        var utterance = new SpeechSynthesisUtterance("{text}");
        utterance.rate = {rate};
        utterance.pitch = {pitch};
        utterance.volume = 1.0;
        
        // Try to use a good English voice
        var voices = window.speechSynthesis.getVoices();
        for (var i = 0; i < voices.length; i++) {{
            if (voices[i].lang.startsWith('en') && voices[i].name.includes('Google')) {{
                utterance.voice = voices[i];
                break;
            }}
        }}
        
        window.speechSynthesis.speak(utterance);
    </script>
    """
    return js_code


def create_voice_component(text, rate=1.0, auto_speak=False):
    """Create an HTML component with speech synthesis"""
    auto_js = "speakText();" if auto_speak else ""
    
    html_code = f"""
    <div style="display: none;">
        <script>
            function speakText() {{
                window.speechSynthesis.cancel();
                var utterance = new SpeechSynthesisUtterance("{text}");
                utterance.rate = {rate};
                utterance.pitch = 1.0;
                utterance.volume = 1.0;
                
                // Wait for voices to load
                var voices = window.speechSynthesis.getVoices();
                if (voices.length > 0) {{
                    for (var i = 0; i < voices.length; i++) {{
                        if (voices[i].lang.startsWith('en')) {{
                            utterance.voice = voices[i];
                            break;
                        }}
                    }}
                }}
                window.speechSynthesis.speak(utterance);
            }}
            
            // Auto-speak if enabled
            {auto_js}
        </script>
    </div>
    """
    return html_code


def create_voice_buttons():
    """Create voice control buttons with multiple narration options"""
    html_code = """
    <div style="padding: 10px; background: #f8f9fa; border-radius: 8px; margin: 10px 0;">
        <button onclick="stopSpeech()" style="background:#dc3545;color:white;padding:8px 16px;border:none;border-radius:5px;cursor:pointer;margin:3px;">
            🔇 Stop Voice
        </button>
        <button onclick="speakIntro()" style="background:#007bff;color:white;padding:8px 16px;border:none;border-radius:5px;cursor:pointer;margin:3px;">
            🎤 Introduction
        </button>
        <button onclick="speakPhysics()" style="background:#28a745;color:white;padding:8px 16px;border:none;border-radius:5px;cursor:pointer;margin:3px;">
            📚 Physics Explanation
        </button>
        <button onclick="speakCurrentState()" style="background:#17a2b8;color:white;padding:8px 16px;border:none;border-radius:5px;cursor:pointer;margin:3px;">
            📊 Current State
        </button>
        <button onclick="speakInstructions()" style="background:#6c757d;color:white;padding:8px 16px;border:none;border-radius:5px;cursor:pointer;margin:3px;">
            ℹ️ How to Use
        </button>
    </div>
    """
    return html_code


def get_narration_scripts(system_type, params, nat_freq, period, energy):
    """Generate narration scripts for different contexts"""
    
    if system_type == "oscillator":
        intro_text = f"""Welcome to the Spring Mass Oscillator simulation. 
        This system demonstrates simple harmonic motion, where a mass attached to a spring 
        oscillates back and forth around its equilibrium position. 
        The current setup has a mass of {params['m']:.1f} kilograms, 
        a spring constant of {params['k']:.1f} Newtons per meter, 
        and starts at position {params['x0']:.2f} meters with velocity {params['v0']:.1f} meters per second."""
        
        physics_text = f"""In the spring mass system, the restoring force is proportional to displacement, 
        following Hooke's Law: F equals negative k times x. 
        This creates sinusoidal motion with natural frequency omega equals square root of k over m, 
        which gives us {nat_freq:.2f} radians per second. 
        The period of oscillation is {period:.2f} seconds. 
        Total mechanical energy, {energy:.2f} Joules, remains constant as it converts between 
        kinetic and potential energy."""
        
        state_text = f"""Current system state: Natural frequency is {nat_freq:.2f} radians per second. 
        Period is {period:.2f} seconds. Total energy is {energy:.2f} Joules. 
        The mass oscillates between plus and minus {abs(params['x0']):.2f} meters from equilibrium."""
        
    else:  # pendulum
        intro_text = f"""Welcome to the Simple Pendulum simulation. 
        This classic physics demonstration shows oscillatory motion under gravity. 
        The current setup has a bob mass of {params['m']:.1f} kilograms, 
        a pendulum length of {params['L']:.1f} meters, 
        and starts at angle {params['theta0']:.2f} radians with angular velocity {params['omega0']:.1f} radians per second."""
        
        physics_text = f"""The simple pendulum undergoes simple harmonic motion for small angles. 
        The restoring torque comes from gravity, giving natural frequency omega equals square root of g over L. 
        With length {params['L']:.1f} meters and gravity {params['g']:.1f} meters per second squared, 
        we get frequency {nat_freq:.2f} radians per second and period {period:.2f} seconds. 
        Note that the period is independent of mass, a fact discovered by Galileo."""
        
        state_text = f"""Current system state: Natural frequency is {nat_freq:.2f} radians per second. 
        Period is {period:.2f} seconds. Total energy is {energy:.2f} Joules. 
        The pendulum swings between plus and minus {abs(params['theta0']):.2f} radians."""
    
    instructions_text = """Here's how to use this simulation: 
    Use the sidebar to select either the Spring Mass Oscillator or Simple Pendulum. 
    Adjust the parameters using the sliders. 
    Click the Play button to start the animation. 
    Use Pause to stop, and Reset to return to the beginning. 
    You can also drag the time slider to explore specific moments. 
    Add damping to see how energy dissipates over time."""
    
    return {
        'intro': intro_text.replace('\n', ' ').replace('  ', ' '),
        'physics': physics_text.replace('\n', ' ').replace('  ', ' '),
        'state': state_text.replace('\n', ' ').replace('  ', ' '),
        'instructions': instructions_text.replace('\n', ' ').replace('  ', ' ')
    }


def create_full_voice_component(narrations, speech_rate=1.0):
    """Create complete voice component with all narration scripts"""
    html_code = f"""
    <div id="voice-controls" style="padding: 15px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
         border-radius: 10px; margin: 15px 0; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
        <div style="color: white; font-weight: bold; margin-bottom: 10px; font-size: 1.1em;">
            🔊 Voice Narration Controls
        </div>
        <button onclick="stopSpeech()" style="background:#dc3545;color:white;padding:10px 20px;border:none;border-radius:5px;cursor:pointer;margin:5px;font-size:14px;">
            🔇 Stop
        </button>
        <button onclick="speakIntro()" style="background:#ffffff;color:#333;padding:10px 20px;border:none;border-radius:5px;cursor:pointer;margin:5px;font-size:14px;">
            🎤 Introduction
        </button>
        <button onclick="speakPhysics()" style="background:#ffffff;color:#333;padding:10px 20px;border:none;border-radius:5px;cursor:pointer;margin:5px;font-size:14px;">
            📚 Physics
        </button>
        <button onclick="speakState()" style="background:#ffffff;color:#333;padding:10px 20px;border:none;border-radius:5px;cursor:pointer;margin:5px;font-size:14px;">
            📊 Current State
        </button>
        <button onclick="speakInstructions()" style="background:#ffffff;color:#333;padding:10px 20px;border:none;border-radius:5px;cursor:pointer;margin:5px;font-size:14px;">
            ℹ️ How to Use
        </button>
        <div style="color: rgba(255,255,255,0.8); font-size: 12px; margin-top: 8px;">
            Click any button to hear voice narration
        </div>
    </div>
    
    <script>
        var speechRate = {speech_rate};
        
        var narrations = {{
            intro: `{narrations['intro']}`,
            physics: `{narrations['physics']}`,
            state: `{narrations['state']}`,
            instructions: `{narrations['instructions']}`
        }};
        
        function speak(text) {{
            window.speechSynthesis.cancel();
            var utterance = new SpeechSynthesisUtterance(text);
            utterance.rate = speechRate;
            utterance.pitch = 1.0;
            utterance.volume = 1.0;
            
            // Get voices and select English voice
            var voices = window.speechSynthesis.getVoices();
            for (var i = 0; i < voices.length; i++) {{
                if (voices[i].lang.startsWith('en')) {{
                    utterance.voice = voices[i];
                    break;
                }}
            }}
            
            window.speechSynthesis.speak(utterance);
        }}
        
        function stopSpeech() {{
            window.speechSynthesis.cancel();
        }}
        
        function speakIntro() {{
            speak(narrations.intro);
        }}
        
        function speakPhysics() {{
            speak(narrations.physics);
        }}
        
        function speakState() {{
            speak(narrations.state);
        }}
        
        function speakInstructions() {{
            speak(narrations.instructions);
        }}
        
        // Ensure voices are loaded
        if (window.speechSynthesis.onvoiceschanged !== undefined) {{
            window.speechSynthesis.onvoiceschanged = function() {{}};
        }}
    </script>
    """
    return html_code


# ==================== PHYSICS COMPUTATION ====================

@st.cache_data
def compute_trajectory(system_type, x0, v0, k, m, c, theta0, omega0, L, g, b, m_pend, 
                       t_max=10, dt=0.05):
    """Pre-compute the entire trajectory"""
    t = np.arange(0, t_max, dt)
    n = len(t)
    positions = np.zeros(n)
    velocities = np.zeros(n)
    
    if system_type == "oscillator":
        omega_n = np.sqrt(k / m)
        zeta = c / (2 * np.sqrt(k * m)) if k * m > 0 else 0
        
        if 0 < zeta < 1:
            omega_d = omega_n * np.sqrt(1 - zeta**2)
            exp_term = np.exp(-zeta * omega_n * t)
            A, B = x0, (v0 + zeta * omega_n * x0) / omega_d if omega_d > 0 else 0
            positions = exp_term * (A * np.cos(omega_d * t) + B * np.sin(omega_d * t))
            velocities = exp_term * ((-zeta * omega_n * A + omega_d * B) * np.cos(omega_d * t) - 
                                    (zeta * omega_n * B + omega_d * A) * np.sin(omega_d * t))
        else:
            A, B = x0, v0 / omega_n if omega_n > 0 else 0
            positions = A * np.cos(omega_n * t) + B * np.sin(omega_n * t)
            velocities = -A * omega_n * np.sin(omega_n * t) + B * omega_n * np.cos(omega_n * t)
        
        nat_freq, period = omega_n, 2 * np.pi / omega_n
        energy = 0.5 * k * x0**2 + 0.5 * m * v0**2
    else:
        omega_n = np.sqrt(g / L) if L > 0 else 1
        zeta = b / (2 * m_pend * L * omega_n) if (m_pend * L * omega_n) > 0 else 0
        
        if 0 < zeta < 1:
            omega_d = omega_n * np.sqrt(1 - zeta**2)
            exp_term = np.exp(-zeta * omega_n * t)
            A, B = theta0, (omega0 + zeta * omega_n * theta0) / omega_d if omega_d > 0 else 0
            positions = exp_term * (A * np.cos(omega_d * t) + B * np.sin(omega_d * t))
            velocities = exp_term * ((-zeta * omega_n * A + omega_d * B) * np.cos(omega_d * t) - 
                                    (zeta * omega_n * B + omega_d * A) * np.sin(omega_d * t))
        else:
            A, B = theta0, omega0 / omega_n if omega_n > 0 else 0
            positions = A * np.cos(omega_n * t) + B * np.sin(omega_n * t)
            velocities = -A * omega_n * np.sin(omega_n * t) + B * omega_n * np.cos(omega_n * t)
        
        nat_freq, period = omega_n, 2 * np.pi / omega_n
        energy = m_pend * g * L * (1 - np.cos(theta0)) + 0.5 * m_pend * L**2 * omega0**2
    
    return t, positions, velocities, nat_freq, period, energy


# ==================== PLOTLY ANIMATION ====================

def create_oscillator_animation(t_data, pos_data, vel_data, k, m, x0, v0):
    """Create animated oscillator with Play/Pause"""
    n_frames = len(t_data)
    eq_pos = 1.8
    E_total = 0.5 * k * x0**2 + 0.5 * m * v0**2
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Spring-Mass Oscillator', 'Potential Energy', 
                       'Displacement vs Time', 'Velocity vs Time'),
        specs=[[{"type": "xy"}, {"type": "xy"}],
               [{"type": "xy"}, {"type": "xy"}]],
        vertical_spacing=0.12, horizontal_spacing=0.08
    )
    
    x = pos_data[0]
    mass_x = eq_pos + x
    
    # Wall and ground
    fig.add_shape(type="rect", x0=-0.1, y0=-0.4, x1=0, y1=0.4,
                  fillcolor="gray", opacity=0.5, row=1, col=1)
    fig.add_shape(type="line", x0=0, y0=-0.4, x1=0, y1=0.4,
                  line=dict(color="black", width=3), row=1, col=1)
    fig.add_shape(type="line", x0=-0.1, y0=-0.25, x1=3.2, y1=-0.25,
                  line=dict(color="black", width=2), row=1, col=1)
    fig.add_shape(type="line", x0=eq_pos, y0=-0.3, x1=eq_pos, y1=0.3,
                  line=dict(color="gray", width=1, dash="dash"), row=1, col=1)
    
    # Spring
    spring_n = 20
    spring_x = np.linspace(0.05, mass_x - 0.05, spring_n)
    spring_y = 0.06 * np.sin(np.linspace(0, 6 * np.pi, spring_n))
    fig.add_trace(go.Scatter(x=spring_x, y=spring_y, mode='lines',
                            line=dict(color='black', width=2), showlegend=False), row=1, col=1)
    
    # Mass
    fig.add_trace(go.Scatter(x=[mass_x + 0.15], y=[0], mode='markers',
                            marker=dict(size=40, color='#4169E1', symbol='square',
                                       line=dict(color='black', width=2)),
                            showlegend=False), row=1, col=1)
    
    # Position text
    fig.add_trace(go.Scatter(x=[mass_x + 0.15], y=[0.35], mode='text',
                            text=[f'x = {x:.3f} m'], textfont=dict(size=14),
                            showlegend=False), row=1, col=1)
    
    # Energy diagram
    x_range = np.linspace(-1.2, 1.2, 100)
    U_curve = 0.5 * k * x_range**2
    fig.add_trace(go.Scatter(x=x_range, y=U_curve, mode='lines',
                            line=dict(color='blue', width=2), name='U = ½kx²',
                            fill='tozeroy', fillcolor='rgba(0,100,255,0.1)'), row=1, col=2)
    fig.add_hline(y=E_total, line=dict(color='green', width=2, dash='dash'), row=1, col=2)
    fig.add_trace(go.Scatter(x=[x], y=[0.5 * k * x**2], mode='markers',
                            marker=dict(size=15, color='red'), showlegend=False), row=1, col=2)
    
    # Time series
    fig.add_trace(go.Scatter(x=t_data, y=pos_data, mode='lines',
                            line=dict(color='blue', width=1.5), opacity=0.5), row=2, col=1)
    fig.add_trace(go.Scatter(x=[t_data[0]], y=[pos_data[0]], mode='markers',
                            marker=dict(size=12, color='red'), showlegend=False), row=2, col=1)
    
    fig.add_trace(go.Scatter(x=t_data, y=vel_data, mode='lines',
                            line=dict(color='green', width=1.5), opacity=0.5), row=2, col=2)
    fig.add_trace(go.Scatter(x=[t_data[0]], y=[vel_data[0]], mode='markers',
                            marker=dict(size=12, color='red'), showlegend=False), row=2, col=2)
    
    # Frames
    frames = []
    for i in range(n_frames):
        x = pos_data[i]
        mass_x = eq_pos + x
        spring_x = np.linspace(0.05, mass_x - 0.05, spring_n)
        
        frame_data = [
            go.Scatter(x=spring_x, y=spring_y),
            go.Scatter(x=[mass_x + 0.15], y=[0]),
            go.Scatter(x=[mass_x + 0.15], y=[0.35], text=[f'x = {x:.3f} m']),
            go.Scatter(x=x_range, y=U_curve),
            go.Scatter(x=[x], y=[0.5 * k * x**2]),
            go.Scatter(x=t_data, y=pos_data),
            go.Scatter(x=[t_data[i]], y=[pos_data[i]]),
            go.Scatter(x=t_data, y=vel_data),
            go.Scatter(x=[t_data[i]], y=[vel_data[i]]),
        ]
        frames.append(go.Frame(data=frame_data, name=str(i)))
    
    fig.frames = frames
    
    # Animation controls
    fig.update_layout(
        updatemenus=[dict(
            type="buttons", showactive=False, y=1.15, x=0.0, xanchor="left",
            buttons=[
                dict(label="▶ Play", method="animate",
                     args=[None, {"frame": {"duration": 50, "redraw": True},
                                 "fromcurrent": True, "transition": {"duration": 0}}]),
                dict(label="⏸ Pause", method="animate",
                     args=[[None], {"frame": {"duration": 0, "redraw": False},
                                   "mode": "immediate"}]),
                dict(label="🔄 Reset", method="animate",
                     args=[[str(0)], {"frame": {"duration": 0, "redraw": True},
                                     "mode": "immediate"}]),
            ]
        )],
        sliders=[{
            "active": 0, "currentvalue": {"prefix": "Time: ", "suffix": " s", "visible": True},
            "pad": {"b": 10, "t": 50}, "len": 0.9, "x": 0.05,
            "steps": [{"args": [[str(i)], {"frame": {"duration": 0, "redraw": True}, "mode": "immediate"}],
                      "label": f"{t_data[i]:.2f}", "method": "animate"} 
                     for i in range(0, n_frames, max(1, n_frames//50))]
        }]
    )
    
    fig.update_xaxes(range=[-0.2, 3.2], showticklabels=False, showgrid=False, row=1, col=1)
    fig.update_yaxes(range=[-0.5, 0.5], showticklabels=False, showgrid=False, row=1, col=1)
    fig.update_xaxes(title_text="x (m)", range=[-1.3, 1.3], row=1, col=2)
    fig.update_yaxes(title_text="U (J)", range=[-0.5, max(10, E_total*1.3)], row=1, col=2)
    fig.update_xaxes(title_text="t (s)", row=2, col=1)
    fig.update_yaxes(title_text="x (m)", row=2, col=1)
    fig.update_xaxes(title_text="t (s)", row=2, col=2)
    fig.update_yaxes(title_text="v (m/s)", row=2, col=2)
    
    fig.update_layout(height=650, showlegend=False, margin=dict(l=60, r=40, t=80, b=60))
    return fig


def create_pendulum_animation(t_data, pos_data, vel_data, L, m, g, theta0, omega0):
    """Create animated pendulum with Play/Pause"""
    n_frames = len(t_data)
    E_total = m * g * L * (1 - np.cos(theta0)) + 0.5 * m * L**2 * omega0**2
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Simple Pendulum', 'Potential Energy', 
                       'Angle vs Time', 'Angular Velocity vs Time'),
        specs=[[{"type": "xy"}, {"type": "xy"}],
               [{"type": "xy"}, {"type": "xy"}]],
        vertical_spacing=0.12, horizontal_spacing=0.08
    )
    
    theta = pos_data[0]
    bob_x, bob_y = L * np.sin(theta), -L * np.cos(theta)
    
    # Support
    fig.add_shape(type="rect", x0=-0.25, y0=0, x1=0.25, y1=0.08,
                  fillcolor="gray", opacity=0.5, row=1, col=1)
    fig.add_shape(type="line", x0=-0.25, y0=0, x1=0.25, y1=0,
                  line=dict(color="black", width=3), row=1, col=1)
    
    # Arc
    arc_theta = np.linspace(-np.pi/2, np.pi/2, 50)
    fig.add_trace(go.Scatter(x=0.25*np.sin(arc_theta), y=-0.25*np.cos(arc_theta),
                            mode='lines', line=dict(color='gray', width=1, dash='dash'),
                            showlegend=False), row=1, col=1)
    
    # Rod, pivot, bob
    fig.add_trace(go.Scatter(x=[0, bob_x], y=[0, bob_y], mode='lines',
                            line=dict(color='black', width=3), showlegend=False), row=1, col=1)
    fig.add_trace(go.Scatter(x=[0], y=[0], mode='markers',
                            marker=dict(size=10, color='black'), showlegend=False), row=1, col=1)
    fig.add_trace(go.Scatter(x=[bob_x], y=[bob_y], mode='markers',
                            marker=dict(size=35, color='#4169E1',
                                       line=dict(color='black', width=2)),
                            showlegend=False), row=1, col=1)
    fig.add_trace(go.Scatter(x=[0], y=[0.25], mode='text',
                            text=[f'θ = {theta:.3f} rad'], textfont=dict(size=14),
                            showlegend=False), row=1, col=1)
    
    # Energy
    theta_range = np.linspace(-np.pi, np.pi, 100)
    U_curve = m * g * L * (1 - np.cos(theta_range))
    fig.add_trace(go.Scatter(x=theta_range, y=U_curve, mode='lines',
                            line=dict(color='blue', width=2),
                            fill='tozeroy', fillcolor='rgba(0,100,255,0.1)'), row=1, col=2)
    fig.add_hline(y=E_total, line=dict(color='green', width=2, dash='dash'), row=1, col=2)
    fig.add_trace(go.Scatter(x=[theta], y=[m*g*L*(1-np.cos(theta))], mode='markers',
                            marker=dict(size=15, color='red'), showlegend=False), row=1, col=2)
    
    # Time series
    fig.add_trace(go.Scatter(x=t_data, y=pos_data, mode='lines',
                            line=dict(color='blue', width=1.5), opacity=0.5), row=2, col=1)
    fig.add_trace(go.Scatter(x=[t_data[0]], y=[pos_data[0]], mode='markers',
                            marker=dict(size=12, color='red'), showlegend=False), row=2, col=1)
    
    fig.add_trace(go.Scatter(x=t_data, y=vel_data, mode='lines',
                            line=dict(color='green', width=1.5), opacity=0.5), row=2, col=2)
    fig.add_trace(go.Scatter(x=[t_data[0]], y=[vel_data[0]], mode='markers',
                            marker=dict(size=12, color='red'), showlegend=False), row=2, col=2)
    
    # Frames
    frames = []
    for i in range(n_frames):
        theta = pos_data[i]
        bob_x, bob_y = L * np.sin(theta), -L * np.cos(theta)
        
        frame_data = [
            go.Scatter(x=0.25*np.sin(arc_theta), y=-0.25*np.cos(arc_theta)),
            go.Scatter(x=[0, bob_x], y=[0, bob_y]),
            go.Scatter(x=[0], y=[0]),
            go.Scatter(x=[bob_x], y=[bob_y]),
            go.Scatter(x=[0], y=[0.25], text=[f'θ = {theta:.3f} rad']),
            go.Scatter(x=theta_range, y=U_curve),
            go.Scatter(x=[theta], y=[m*g*L*(1-np.cos(theta))]),
            go.Scatter(x=t_data, y=pos_data),
            go.Scatter(x=[t_data[i]], y=[pos_data[i]]),
            go.Scatter(x=t_data, y=vel_data),
            go.Scatter(x=[t_data[i]], y=[vel_data[i]]),
        ]
        frames.append(go.Frame(data=frame_data, name=str(i)))
    
    fig.frames = frames
    
    fig.update_layout(
        updatemenus=[dict(
            type="buttons", showactive=False, y=1.15, x=0.0, xanchor="left",
            buttons=[
                dict(label="▶ Play", method="animate",
                     args=[None, {"frame": {"duration": 50, "redraw": True},
                                 "fromcurrent": True, "transition": {"duration": 0}}]),
                dict(label="⏸ Pause", method="animate",
                     args=[[None], {"frame": {"duration": 0, "redraw": False},
                                   "mode": "immediate"}]),
                dict(label="🔄 Reset", method="animate",
                     args=[[str(0)], {"frame": {"duration": 0, "redraw": True},
                                     "mode": "immediate"}]),
            ]
        )],
        sliders=[{
            "active": 0, "currentvalue": {"prefix": "Time: ", "suffix": " s", "visible": True},
            "pad": {"b": 10, "t": 50}, "len": 0.9, "x": 0.05,
            "steps": [{"args": [[str(i)], {"frame": {"duration": 0, "redraw": True}, "mode": "immediate"}],
                      "label": f"{t_data[i]:.2f}", "method": "animate"} 
                     for i in range(0, n_frames, max(1, n_frames//50))]
        }]
    )
    
    lim = L + 0.3
    fig.update_xaxes(range=[-lim, lim], showticklabels=False, showgrid=False, row=1, col=1)
    fig.update_yaxes(range=[-L-0.4, 0.35], showticklabels=False, showgrid=False, row=1, col=1)
    fig.update_xaxes(title_text="θ (rad)", range=[-np.pi, np.pi], row=1, col=2)
    fig.update_yaxes(title_text="U (J)", range=[-0.5, max(15, E_total*1.3)], row=1, col=2)
    fig.update_xaxes(title_text="t (s)", row=2, col=1)
    fig.update_yaxes(title_text="θ (rad)", row=2, col=1)
    fig.update_xaxes(title_text="t (s)", row=2, col=2)
    fig.update_yaxes(title_text="ω (rad/s)", row=2, col=2)
    
    fig.update_layout(height=650, showlegend=False, margin=dict(l=60, r=40, t=80, b=60))
    return fig


# ==================== MAIN APP ====================

st.markdown('<div class="main-header"><h1>🎢 Simple Harmonic Motion</h1>'
            '<p>Interactive Physics Demonstration with Voice Narration</p></div>', 
            unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ System Selection")
    system_type = st.radio("Choose System:", ["Spring-Mass Oscillator", "Simple Pendulum"],
                          label_visibility="collapsed")
    
    st.markdown("---")
    st.header("📐 Parameters")
    
    x0, v0, k, m, c = 0.5, 0.0, 10.0, 1.0, 0.0
    theta0, omega0, L, g, b, m_pend = 0.4, 0.0, 1.0, 9.81, 0.0, 1.0
    
    if system_type == "Spring-Mass Oscillator":
        st.subheader("Initial Conditions")
        x0 = st.slider("Initial Position x₀ (m)", -1.0, 1.0, 0.5, 0.01)
        v0 = st.slider("Initial Velocity v₀ (m/s)", -5.0, 5.0, 0.0, 0.1)
        
        st.subheader("System Properties")
        m = st.slider("Mass m (kg)", 0.1, 5.0, 1.0, 0.1)
        k = st.slider("Spring Constant k (N/m)", 1.0, 50.0, 10.0, 0.5)
        c = st.slider("Damping c (Ns/m)", 0.0, 2.0, 0.0, 0.05)
        
        params = {'x0': x0, 'v0': v0, 'm': m, 'k': k, 'c': c}
        sys_key = "oscillator"
    else:
        st.subheader("Initial Conditions")
        theta0 = st.slider("Initial Angle θ₀ (rad)", -1.5, 1.5, 0.4, 0.01)
        omega0 = st.slider("Initial Angular Vel ω₀ (rad/s)", -5.0, 5.0, 0.0, 0.1)
        
        st.subheader("System Properties")
        L = st.slider("Length L (m)", 0.2, 3.0, 1.0, 0.1)
        m_pend = st.slider("Bob Mass m (kg)", 0.1, 5.0, 1.0, 0.1)
        g = st.slider("Gravity g (m/s²)", 1.0, 20.0, 9.81, 0.1)
        b = st.slider("Damping b (Nms)", 0.0, 1.0, 0.0, 0.01)
        
        params = {'theta0': theta0, 'omega0': omega0, 'L': L, 'm': m_pend, 'g': g, 'b': b}
        sys_key = "pendulum"
    
    st.markdown("---")
    st.subheader("🎬 Animation")
    anim_duration = st.slider("Duration (s)", 5, 20, 10, 1)
    
    st.markdown("---")
    st.subheader("🔊 Voice Settings")
    speech_rate = st.slider("Speech Rate", 0.5, 1.5, 1.0, 0.1)

# Compute trajectory
t_data, pos_data, vel_data, nat_freq, period, energy = compute_trajectory(
    sys_key, x0, v0, k, m, c, theta0, omega0, L, g, b, m_pend, t_max=anim_duration
)

# System info in sidebar
with st.sidebar:
    st.markdown("---")
    st.subheader("📊 System Info")
    col1, col2 = st.columns(2)
    col1.metric("ω (rad/s)", f"{nat_freq:.3f}")
    col2.metric("T (s)", f"{period:.3f}")
    st.metric("Total Energy E (J)", f"{energy:.3f}")

# Generate narrations
narrations = get_narration_scripts(sys_key, params, nat_freq, period, energy)

# Voice controls
st.components.v1.html(create_full_voice_component(narrations, speech_rate), height=120)

# Animation instructions
st.info("🎬 **Animation Controls:** Click ▶ Play to start | ⏸ Pause to stop | 🔄 Reset to restart | "
        "Drag slider to scrub time\n\n"
        "🔊 **Voice Narration:** Click buttons above to hear explanations")

# Create and display animation
if sys_key == "oscillator":
    fig = create_oscillator_animation(t_data, pos_data, vel_data, k, m, x0, v0)
else:
    fig = create_pendulum_animation(t_data, pos_data, vel_data, L, m_pend, g, theta0, omega0)

st.plotly_chart(fig, use_container_width=True)

# Equations
with st.expander("📚 Governing Equations"):
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Spring-Mass Oscillator**")
        st.latex(r"m\ddot{x} + c\dot{x} + kx = 0")
        st.latex(r"\omega_n = \sqrt{k/m}")
    with col2:
        st.markdown("**Simple Pendulum (small angle)**")
        st.latex(r"mL^2\ddot{\theta} + b\dot{\theta} + mgL\theta = 0")
        st.latex(r"\omega_n = \sqrt{g/L}")

# Footer
st.markdown("---")
st.caption("🎢 Simple Harmonic Motion with Voice Narration | Click 🎤 buttons for audio explanations!")
