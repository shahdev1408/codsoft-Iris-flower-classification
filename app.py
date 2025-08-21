import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import random

# -----------------------------
# Load model and scaler
# -----------------------------
model = joblib.load('iris_model.pkl')
scaler = joblib.load('scaler.pkl')

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(page_title="Ultimate Futuristic Iris Dashboard", page_icon="🌸", layout="wide")

# -----------------------------
# CSS for futuristic style, blooms, petals, and floating flowers
# -----------------------------
st.markdown(""" 
<style>
body { margin:0; padding:0; font-family: 'Segoe UI', sans-serif; background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #0f2027); background-size:400% 400%; animation: gradientBG 20s ease infinite; overflow-x:hidden; color:white;}
@keyframes gradientBG { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }

.glass-card { background: rgba(255,255,255,0.05); backdrop-filter: blur(15px); border-radius: 20px; padding: 20px; border: 1px solid rgba(255,255,255,0.2); box-shadow: 0 8px 32px rgba(0,0,0,0.6); text-align: center; transition: transform 0.3s ease, box-shadow 0.3s ease;}
.glass-card:hover { transform: scale(1.03); }

.stButton>button { background: linear-gradient(135deg,#6C63FF,#5750d4); color:white; font-size:18px; padding:12px 30px; border-radius:15px; border:none; cursor:pointer; transition: all 0.3s ease; box-shadow: 0 4px 20px rgba(108,99,255,0.5);}
.stButton>button:hover { background: linear-gradient(135deg,#5750d4,#6C63FF); transform: translateY(-3px) scale(1.02); box-shadow: 0 8px 30px rgba(108,99,255,0.8);}

.prediction-card { background: rgba(44,83,100,0.6); backdrop-filter: blur(15px); padding: 30px; border-radius: 25px; text-align:center; color: #FFD700; font-size: 36px; font-weight: bold; box-shadow: 0 12px 40px rgba(0,0,0,0.7); border: 3px solid #6C63FF; transition: transform 0.3s ease, box-shadow 0.3s ease;}
.prediction-card:hover { transform: scale(1.05); }

.flower-container { position: absolute; width: 80px; height: 80px; animation-iteration-count: infinite; }
.iris-flower { transform-origin: center center; animation: rotateFlower 5s linear infinite; }
@keyframes rotateFlower { 0% { transform: rotate(0deg);} 100% { transform: rotate(360deg);} }

@keyframes drift1 {0%{transform:translate(0,0) rotate(0deg);}25%{transform:translate(50px,-30px) rotate(20deg);}50%{transform:translate(100px,20px) rotate(-15deg);}75%{transform:translate(50px,40px) rotate(10deg);}100%{transform:translate(0,0) rotate(0deg);} }
@keyframes drift2 {0%{transform:translate(0,0) rotate(0deg);}25%{transform:translate(-60px,40px) rotate(-20deg);}50%{transform:translate(-120px,-30px) rotate(15deg);}75%{transform:translate(-60px,-50px) rotate(-10deg);}100%{transform:translate(0,0) rotate(0deg);} }
@keyframes drift3 {0%{transform:translate(0,0) rotate(0deg);}25%{transform:translate(40px,50px) rotate(15deg);}50%{transform:translate(80px,-20px) rotate(-10deg);}75%{transform:translate(20px,-40px) rotate(20deg);}100%{transform:translate(0,0) rotate(0deg);} }

.particle { position: absolute; width: 4px; height: 4px; background: rgba(255,255,255,0.7); border-radius: 50%; filter: drop-shadow(0 0 6px #ffffff); animation-name: floatParticle; animation-iteration-count: infinite; animation-timing-function: linear; }
@keyframes floatParticle { 0% {transform: translateY(0px) translateX(0px);} 25% {transform: translateY(-20px) translateX(15px);} 50% {transform: translateY(-40px) translateX(-10px);} 75% {transform: translateY(-60px) translateX(20px);} 100% {transform: translateY(-80px) translateX(0px);} }

.bloom-flower { position: absolute; top: 40%; left: 50%; transform: translate(-50%, -50%) scale(0); z-index: 999; animation: bloom 1.2s ease-out forwards; opacity: 0.8;}
@keyframes bloom { 0% {transform: translate(-50%, -50%) scale(0); opacity:0;} 50% {transform: translate(-50%, -50%) scale(1.2); opacity:1;} 100% {transform: translate(-50%, -50%) scale(1); opacity:0;} }

@keyframes driftPetal { 0% {transform: translate(0,0) rotate(0deg);} 25% {transform: translate(50px, 20px) rotate(30deg);} 50% {transform: translate(-50px, 50px) rotate(-15deg);} 75% {transform: translate(30px, 80px) rotate(20deg);} 100% {transform: translate(0, 100px) rotate(0deg);} }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Flower generator functions
# -----------------------------
def generate_flower(top, left, drift, speed, color="#6C63FF"):
    return f"""
    <div class="flower-container" style="top:{top}%; left:{left}%; animation:{drift} {speed}s linear infinite;">
        <svg class="iris-flower" width="50" height="50" viewBox="0 0 100 100">
            <ellipse cx="50" cy="30" rx="15" ry="30" fill="{color}" transform="rotate(-30 50 50)" />
            <ellipse cx="50" cy="30" rx="15" ry="30" fill="{color}" transform="rotate(30 50 50)" />
            <ellipse cx="50" cy="30" rx="15" ry="30" fill="{color}" transform="rotate(0 50 50)" />
            <ellipse cx="50" cy="30" rx="15" ry="30" fill="{color}" transform="rotate(60 50 50)" />
            <ellipse cx="50" cy="30" rx="15" ry="30" fill="{color}" transform="rotate(-60 50 50)" />
            <circle cx="50" cy="50" r="10" fill="#FFD700" />
        </svg>
    </div>
    """

def predicted_flowers_html_dynamic(color, count=8):
    flowers=""
    for _ in range(count):
        top = random.randint(5,50)
        left = random.randint(10,90)
        size = random.randint(40,80)
        drift = random.choice(["drift1","drift2","drift3"])
        speed = random.uniform(15,25)
        flowers += f"""
        <div class="flower-container" style="top:{top}%; left:{left}%; z-index:-1; animation:{drift} {speed}s linear infinite;">
            <svg class="iris-flower" width="{size}" height="{size}" viewBox="0 0 100 100">
                <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(-30 50 50)" />
                <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(30 50 50)" />
                <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(0 50 50)" />
                <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(60 50 50)" />
                <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(-60 50 50)" />
                <circle cx="50" cy="50" r="12" fill="#FFFFFF" />
            </svg>
        </div>
        """
    return flowers



# -----------------------------
# Add drifting flowers, particles, petals to background
# -----------------------------
flowers_html = ""
for f in [(10,10,"drift1",15),(40,80,"drift2",20),(70,50,"drift3",18),(20,60,"drift1",12),(60,20,"drift2",22)]:
    flowers_html += generate_flower(*f)
st.markdown(flowers_html, unsafe_allow_html=True)

particles_html = ""
for i in range(60):
    top = random.randint(0,100)
    left = random.randint(0,100)
    duration = random.uniform(10,25)
    delay = random.uniform(0,5)
    size = random.randint(2,5)
    particles_html += f"""
    <div class="particle" style="
        top:{top}%;
        left:{left}%;
        width:{size}px;
        height:{size}px;
        animation-duration:{duration}s;
        animation-delay:{delay}s;
    "></div>
    """
st.markdown(particles_html, unsafe_allow_html=True)

petals_html = ""
petal_colors = ["#FFB6C1","#FFC0CB","#FF69B4","#FF1493"]
for i in range(50):
    top = random.randint(-10,100)
    left = random.randint(0,100)
    size = random.randint(15,40)
    color = random.choice(petal_colors)
    duration = random.uniform(15,30)
    delay = random.uniform(0,5)
    petals_html += f"""
    <div class="petal" style="
        position:absolute;
        top:{top}%;
        left:{left}%;
        width:{size}px;
        height:{size}px;
        background: {color};
        border-radius: 50%;
        opacity: 0.6;
        filter: drop-shadow(0 0 5px {color});
        animation: driftPetal {duration}s linear {delay}s infinite;
    "></div>
    """
st.markdown(petals_html, unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.markdown("""
<div style="text-align:center; color:white; padding:20px;">
    <h1 style='font-size:48px; text-shadow:2px 2px 15px #6C63FF;'>🌸 Ultimate Futuristic Iris Dashboard</h1>
    <p style='font-size:18px;'>AI-powered interactive dashboard with drifting flowers, glowing particles, floating petals, and bloom effect</p>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# Input Panels
# -----------------------------
with st.container():
    col1, col2 = st.columns([1,1])
    with col1:
        st.markdown("<div class='glass-card'><h2>Sepal Features</h2></div>", unsafe_allow_html=True)
        sepal_length = st.number_input("Sepal Length (cm)", 0.0, 10.0, 5.1)
        sepal_width = st.number_input("Sepal Width (cm)", 0.0, 10.0, 3.5)
    with col2:
        st.markdown("<div class='glass-card'><h2>Petal Features</h2></div>", unsafe_allow_html=True)
        petal_length = st.number_input("Petal Length (cm)", 0.0, 10.0, 1.4)
        petal_width = st.number_input("Petal Width (cm)", 0.0, 10.0, 0.2)

st.markdown("<br>", unsafe_allow_html=True)

# -----------------------------
# Predict Button
# -----------------------------
if st.button("Predict", key="predict_button"):
    input_df = pd.DataFrame([[sepal_length,sepal_width,petal_length,petal_width]],
                            columns=['sepal_length','sepal_width','petal_length','petal_width'])
    input_scaled = scaler.transform(input_df)
    
    prediction_array = model.predict(input_scaled)
    prediction = prediction_array[0]
    predicted_species = str(prediction)
    
    color_map = {'Iris-setosa': '#FFB6C1','Iris-versicolor': '#FF6C63','Iris-virginica': '#FFD700'}
    color = color_map.get(predicted_species, "#FFD700")
    
    st.markdown(f"<div class='prediction-card'>Predicted Iris Species: {predicted_species}</div>", unsafe_allow_html=True)
    
    # Bloom flower animation
    st.markdown(f"""
    <div class="bloom-flower">
        <svg width="150" height="150" viewBox="0 0 100 100">
            <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(-30 50 50)" />
            <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(30 50 50)" />
            <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(0 50 50)" />
            <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(60 50 50)" />
            <ellipse cx="50" cy="30" rx="20" ry="40" fill="{color}" transform="rotate(-60 50 50)" />
            <circle cx="50" cy="50" r="12" fill="#FFFFFF" />
        </svg>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature importance chart
    importance = np.abs(input_scaled[0])
    fig = px.bar(
        x=['Sepal Length','Sepal Width','Petal Length','Petal Width'],
        y=importance,
        labels={'x':'Feature','y':'Importance'},
        title='Feature Contribution to Prediction',
        color=importance,
        color_continuous_scale='Turbo'
    )
    
    # Chart container with flowers behind
    st.markdown(f"""
    <div style="position: relative; width:100%;">
        <div style="position:absolute; top:0; left:0; width:100%; height:100%; z-index:-1;">
            {predicted_flowers_html_dynamic(color, count=8)}
        </div>
    """, unsafe_allow_html=True)
    
    st.plotly_chart(fig, use_container_width=True)  # Keep chart interactive
    
    st.markdown("</div>", unsafe_allow_html=True)  # Close container
