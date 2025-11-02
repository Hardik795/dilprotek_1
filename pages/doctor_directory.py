import streamlit as st
import pandas as pd

st.markdown('<div class="app-card">', unsafe_allow_html=True)
st.markdown("<h2>👩‍⚕ Doctor Directory</h2>", unsafe_allow_html=True)
st.write("Find nearby specialists and contact details.")

try:
    df = pd.read_csv("doctor.csv")
except Exception as e:
    st.error("doctors.csv not found or unreadable.")
    st.stop()

# normalize headers if needed
df.columns = df.columns.str.strip().str.lower()

# quick filters
city_list = ["All"] + sorted(df['location'].dropna().unique().tolist())
spec_list = ["All"] + sorted(df['specialization'].dropna().unique().tolist())

col1, col2 = st.columns(2)
with col1:
    city = st.selectbox("Filter by City", city_list)
with col2:
    spec = st.selectbox("Filter by Specialization", spec_list)

results = df.copy()
if city != "All":
    results = results[results['location'] == city]
if spec != "All":
    results = results[results['specialization'] == spec]

st.markdown("### Available Doctors")
for _, r in results.iterrows():
    html = f'''
    <div class="doctor-card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <div>
          <div style="font-weight:700; font-size:16px; color:#0f172a;">🩺 {r['name']}</div>
          <div style="font-size:13px; color:#6b7280;">{r['specialization']} • {r['location']}</div>
        </div>
        <div style="text-align:right;">
          <div style="font-weight:600; color:#2563eb;">{r.get('contact','—')}</div>
          <div style="font-size:12px; color:#9ca3af;">{r.get('hospital','')}</div>
        </div>
      </div>
    </div>
    '''
    st.markdown(html, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)