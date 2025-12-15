import streamlit as st
import pandas as pd
import numpy as np
from scipy.stats import kurtosis, pearsonr

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="NadiPulse Validator", page_icon="🩺")

# --- CORE ALGORITHM ---
def nadi_pulse_validator_v2(df):
    # 1. CALCULATE METRICS
    v = df['Vata']
    p = df['Pitta']
    k = df['Kapha']
    
    # Correlation (Sync Check)
    corr_vp, _ = pearsonr(v, p)
    corr_pk, _ = pearsonr(p, k)
    max_correlation = max(corr_vp, corr_pk)
    
    # Channel Health (Kurtosis & Variance)
    valid_channels = 0
    debug_info = []

    for col in ['Vata', 'Pitta', 'Kapha']:
        sig = df[col]
        kurt = kurtosis(sig)
        std = np.std(sig)
        
        # Rule A: Dead Flat (Table)
        if std < 15.0:
            debug_info.append(f"{col}: Too Flat (Table)")
            continue
            
        # Rule B: Boxy Shape (Motion Artifacts)
        if kurt < -1.0:
            debug_info.append(f"{col}: Boxy Shape (Motion)")
            continue
            
        # Rule C: Crazy Spikes (Hard Knocks)
        if kurt > 15.0:
            debug_info.append(f"{col}: Spike (Noise)")
            continue
            
        valid_channels += 1

    # 2. DECISION LOGIC
    
    # FAILURE 1: Synchronization
    if max_correlation < 0.5:
        return False, f"Sensors Not Synced (Max Corr: {max_correlation:.2f})", max_correlation, valid_channels

    # FAILURE 2: Signal Quality
    if valid_channels < 2:
        return False, f"Poor Signal Quality ({', '.join(debug_info)})", max_correlation, valid_channels

    return True, "Valid Pulse Detected", max_correlation, valid_channels

# --- UI LAYOUT ---
st.title("🩺 NadiPulse Off-Body Detector")
st.markdown("Upload a sensor file (`.txt`) to test the **High Accuracy Algorithm**.")

uploaded_file = st.file_uploader("Drag and drop file here", type=['txt'])

if uploaded_file is not None:
    try:
        # Auto-detect header
        line = uploaded_file.readline().decode('utf-8')
        skip = 0
        if "Start" in line:
            skip = 1
        uploaded_file.seek(0)
        
        # Read Data
        df = pd.read_csv(uploaded_file, skiprows=skip, header=None, names=['Vata', 'Pitta', 'Kapha'])
        
        # Run Check
        is_valid, message, corr, val_ch = nadi_pulse_validator_v2(df)
        
        st.divider()
        
        # Display Results
        col1, col2, col3 = st.columns(3)
        col1.metric("Sync Score", f"{corr:.2f}", help="Should be > 0.5")
        col2.metric("Valid Channels", f"{val_ch}/3", help="Needs at least 2")
        
        if is_valid:
            st.success("### ✅ DEVICE IS ON BODY")
            st.write(f"**Details:** {message}")
        else:
            st.error("### ❌ DEVICE IS OFF BODY")
            st.warning(f"**Reason:** {message}")
            
        # Visualization
        st.divider()
        st.subheader("Sensor Data Visualization")
        st.line_chart(df)
        
    except Exception as e:
        st.error(f"Error reading file: {e}")
        import streamlit as st
import pandas as pd
import numpy as np
from scipy.stats import kurtosis, pearsonr

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="NadiPulse Validator", page_icon="🩺")

# --- CORE ALGORITHM ---
def nadi_pulse_validator_v2(df):
    # 1. CALCULATE METRICS
    v = df['Vata']
    p = df['Pitta']
    k = df['Kapha']
    
    # Correlation (Sync Check)
    corr_vp, _ = pearsonr(v, p)
    corr_pk, _ = pearsonr(p, k)
    max_correlation = max(corr_vp, corr_pk)
    
    # Channel Health (Kurtosis & Variance)
    valid_channels = 0
    debug_info = []

    for col in ['Vata', 'Pitta', 'Kapha']:
        sig = df[col]
        kurt = kurtosis(sig)
        std = np.std(sig)
        
        # Rule A: Dead Flat (Table)
        if std < 15.0:
            debug_info.append(f"{col}: Too Flat (Table)")
            continue
            
        # Rule B: Boxy Shape (Motion Artifacts)
        if kurt < -1.0:
            debug_info.append(f"{col}: Boxy Shape (Motion)")
            continue
            
        # Rule C: Crazy Spikes (Hard Knocks)
        if kurt > 15.0:
            debug_info.append(f"{col}: Spike (Noise)")
            continue
            
        valid_channels += 1

    # 2. DECISION LOGIC
    
    # FAILURE 1: Synchronization
    if max_correlation < 0.5:
        return False, f"Sensors Not Synced (Max Corr: {max_correlation:.2f})", max_correlation, valid_channels

    # FAILURE 2: Signal Quality
    if valid_channels < 2:
        return False, f"Poor Signal Quality ({', '.join(debug_info)})", max_correlation, valid_channels

    return True, "Valid Pulse Detected", max_correlation, valid_channels

# --- UI LAYOUT ---
st.title("🩺 NadiPulse Off-Body Detector")
st.markdown("Upload a sensor file (`.txt`) to test the **High Accuracy Algorithm**.")

uploaded_file = st.file_uploader("Drag and drop file here", type=['txt'])

if uploaded_file is not None:
    try:
        # Auto-detect header
        line = uploaded_file.readline().decode('utf-8')
        skip = 0
        if "Start" in line:
            skip = 1
        uploaded_file.seek(0)
        
        # Read Data
        df = pd.read_csv(uploaded_file, skiprows=skip, header=None, names=['Vata', 'Pitta', 'Kapha'])
        
        # Run Check
        is_valid, message, corr, val_ch = nadi_pulse_validator_v2(df)
        
        st.divider()
        
        # Display Results
        col1, col2, col3 = st.columns(3)
        col1.metric("Sync Score", f"{corr:.2f}", help="Should be > 0.5")
        col2.metric("Valid Channels", f"{val_ch}/3", help="Needs at least 2")
        
        if is_valid:
            st.success("### ✅ DEVICE IS ON BODY")
            st.write(f"**Details:** {message}")
        else:
            st.error("### ❌ DEVICE IS OFF BODY")
            st.warning(f"**Reason:** {message}")
            
        # Visualization
        st.divider()
        st.subheader("Sensor Data Visualization")
        st.line_chart(df)
        
    except Exception as e:
        st.error(f"Error reading file: {e}")
        