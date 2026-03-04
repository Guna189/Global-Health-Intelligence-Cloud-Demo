import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="GIMW Demo", layout="wide")

# ---------------- Sidebar Navigation ----------------
st.sidebar.title("🌐 GIMW Platform")
page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Patient Digital Twin",
        "Doctor Intelligence",
        "Government Dashboard",
        "Pharma & Research Insights"
    ]
)

# ---------------- HOME ----------------
# ---------------- HOME ----------------
if page == "Home":
    st.title("Global Intelligent Medical Web (GIMW)")
    st.subheader("AI-Powered Global Healthcare Intelligence & Digital Twin Platform")

    st.info("Note: Access to sensitive patient or clinical data pages is restricted to authorized users only.")

    st.markdown("""
    ### Vision
    Unify global medical knowledge, healthcare resources, clinical infrastructure, drug ecosystems, 
    and patient-level digital twins into a single AI-powered system accessible to patients, doctors, 
    hospitals, researchers, pharma companies, and public health agencies.
    ...
    """)

# ---------------- PATIENT DIGITAL TWIN ----------------
elif page == "Patient Digital Twin":
    st.title("🧬 Patient Digital Twin")

    st.warning("⚠️ Authorized access only: Patients and verified healthcare providers can view this page.")

    # Input fields and simulation code here
    name = st.text_input("Patient Name")
    age = st.slider("Age", 1, 100, 35)
    condition = st.selectbox(
        "Primary Condition",
        ["Diabetes", "Heart Disease", "Cancer", "Hypertension", "Asthma", "Rare Disease"]
    )
    medications = st.text_area("Current Medications (comma-separated)")
    lifestyle = st.text_area("Lifestyle Data (exercise, diet, sleep)")

    if st.button("Run AI Digital Twin Simulation"):
        st.success(f"Digital Twin Simulation for {name}")
        risk_score = np.random.randint(10, 90)
        st.metric("Predicted Health Risk Score (%)", risk_score)
        if risk_score > 60:
            st.warning("High risk detected. Preventive interventions recommended.")
        else:
            st.info("Moderate/Low risk. Continue monitoring.")
        st.markdown("### Personalized Recommendations")
        st.write("- Lifestyle optimization")
        st.write("- Medication adherence tracking")
        st.write("- Specialist consultation")
        st.write("- Predictive preventive health measures")

# ---------------- DOCTOR INTELLIGENCE ----------------
elif page == "Doctor Intelligence":
    st.title("👩‍⚕️ Doctor AI Intelligence Portal")
    st.warning("⚠️ Authorized access only: Verified doctors and clinical staff can view this page.")

    query = st.text_area("Enter Clinical Query or Patient Case")
    if st.button("Generate AI Insights"):
        st.subheader("AI Recommendation")
        st.write("""
        - Uses global treatment data and clinical guidelines
        - Matches with ongoing clinical trials
        - Predicts patient-specific treatment outcomes via digital twin
        """)
        st.markdown("### Suggested Actions & Resources")
        st.write("- Recommended treatment protocols")
        st.write("- Specialist referral suggestions")
        st.write("- Medical equipment availability across regions")
        st.write("- Rare disease expertise locator")

# ---------------- GOVERNMENT DASHBOARD ----------------
elif page == "Government Dashboard":
    st.title("🏥 Public Health & Government Analytics")
    st.warning("⚠️ Authorized access only: Verified government/public health agencies can view this page.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Hospital Capacity Utilization", "78%")
    col2.metric("Predicted Outbreak Risk", "Low")
    col3.metric("Medicine & Vaccine Shortage Alerts", "2 Regions")

    st.subheader("Global Disease Trends")
    data = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Reported Cases": np.random.randint(1000, 5000, 6)
    })
    st.line_chart(data.set_index("Month"))
    st.info("AI-powered outbreak prediction and resource allocation simulation.")

# ---------------- PHARMA & RESEARCH INSIGHTS ----------------
elif page == "Pharma & Research Insights":
    st.title("💊 Pharma & Research Analytics")
    st.warning("⚠️ Authorized access only: Verified pharma, research institutions, and clinical partners can view this page.")

    st.markdown("""
    **Global Clinical Trial Matching & Research Intelligence**
    - Real-time patient recruitment insights
    - Drug impact modeling using anonymized digital twins
    - Global disease trend visualization
    - Research-to-clinical translation analytics
    """)
    trial_data = pd.DataFrame({
        "Trial": ["Trial A", "Trial B", "Trial C", "Trial D"],
        "Phase": ["Phase 3", "Phase 2", "Phase 1", "Phase 3"],
        "Recruitment Status": ["Open", "Closing", "Open", "Open"],
        "Eligible Patients": [120, 45, 200, 75]
    })
    st.table(trial_data)
