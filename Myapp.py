import streamlit as st
from datetime import datetime

# 1. पेज की सेटिंग और ब्राउज़र टैब का नाम
st.set_page_config(page_title="विनोद शर्मा - जय माता दी ज्योतिष", page_icon="🕉️")

# 2. आपका लोगो और नाम (Header)
# ध्यान दें: अगर आपने logo.png अपलोड की है तो यह दिखेगा
try:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("logo.png", width=200) # अपनी फाइल का नाम logo.png रखें
except:
    st.markdown("<h1 style='text-align: center;'>🕉️</h1>", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #D4AF37;'>जय माता दी ज्योतिष और वास्तु</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center;'>पंडित विनोद शर्मा</h3>", unsafe_allow_html=True)
st.divider()

# 3. कुंडली इनपुट फॉर्म
with st.form("kundli_form"):
    st.subheader("📝 कुंडली के लिए विवरण भरें")
    
    yajman_name = st.text_input("यजमान का नाम", placeholder="उदा. राहुल कुमार")
    
    col_a, col_b = st.columns(2)
    with col_a:
        dob = st.date_input("जन्म तिथि", min_value=datetime(1900, 1, 1))
    with col_b:
        tob = st.time_input("जन्म समय")
        
    pob = st.text_input("जन्म स्थान (शहर/राज्य)", placeholder="उदा. सोलापुर, महाराष्ट्र")
    
    submit = st.form_submit_button("कुंडली और विवरण जनरेट करें")

# 4. रिजल्ट और डाउनलोड का सेक्शन
if submit:
    if yajman_name and pob:
        st.success(f"✅ श्री {yajman_name} जी का कुंडली विवरण तैयार है!")
        
        # डिस्प्ले बॉक्स
        result_box = f"""
        🚩 **जय माता दी ज्योतिष और वास्तु** 🚩
        -----------------------------------
        यजमान का नाम: {yajman_name}
        जन्म तिथि: {dob.strftime('%d-%m-%Y')}
        जन्म समय: {tob.strftime('%I:%M %p')}
        जन्म स्थान: {pob}
        -----------------------------------
        ज्योतिषी: विनोद शर्मा
        """
        st.info(result_box)
        
        # डाउनलोड बटन (Text File के लिए)
        st.download_button(
            label="📩 विवरण डाउनलोड करें और भेजें",
            data=result_box,
            file_name=f"{yajman_name}_Kundli.txt",
            mime="text/plain"
        )
    else:
        st.error("कृपया सभी जानकारी भरें!")

# 5. फुटर (Footer)
st.markdown("---")
st.caption("संपर्क: पंडित विनोद शर्मा | जय माता दी ज्योतिष और वास्तु")

