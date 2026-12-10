
import streamlit as st

st.set_page_config(
    page_title="Ira Dental Clinic",
    page_icon="🦷",
    layout="wide"
)

# CUSTOM DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

.stApp {
    background-color: #F4F9FC;
}

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.block-container {
    max-width: 1300px;
    padding-top: 2rem;
}

h1, h2, h3 {
    color: #123B56;
}

.stButton button {
    background: linear-gradient(90deg,#087E8B,#21B6A8);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: 600;
    min-height: 45px;
}

.stButton button:hover {
    background: #065E68;
    color: white;
}

div[data-testid="stImage"] img {
    border-radius: 18px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #DCEBEF;
}

</style>
""", unsafe_allow_html=True)


# NAVIGATION
nav1, nav2 = st.columns([3, 1])

with nav1:
    st.title("🦷 Ira Dental Clinic")

with nav2:
    st.write("")
    if st.button("Book Appointment"):
        st.session_state.show_booking = True


st.divider()


# HERO SECTION
left, right = st.columns([1.1, 1])

with left:
    st.write("")
    st.write("")
    st.caption("WELCOME TO IRA DENTAL CLINIC")

    st.title("Your Smile, Our Passion!")

    st.subheader("Healthy Teeth. Beautiful Smiles.")

    st.write(
        "Experience modern, comfortable and personalized "
        "dental care for your entire family."
    )

    if st.button("📅 Schedule Your Visit", key="hero"):
        st.session_state.show_booking = True

    st.write("✨ Quality Care | ❤️ Patient First | 🦷 Healthy Smiles")

with right:
    st.image(
        "https://images.unsplash.com/photo-1606811971618-4486d14f3f99?w=1000",
        use_container_width=True
    )


st.divider()


# SERVICES
st.header("Our Dental Services")
st.caption("Complete dental solutions for your beautiful smile.")

services = [
    (
        "General Dentistry",
        "https://images.unsplash.com/photo-1609840114035-3c981b782dfe?w=700",
        "Routine dental checkups, cleaning and preventive care."
    ),
    (
        "Teeth Whitening",
        "https://images.unsplash.com/photo-1606811841689-23dfddce3e95?w=700",
        "Professional teeth whitening for a brighter smile."
    ),
    (
        "Dental Implants",
        "https://images.unsplash.com/photo-1606265752439-1f18756aa5fc?w=700",
        "Solutions for replacing missing teeth."
    ),
    (
        "Orthodontics",
        "https://images.unsplash.com/photo-1598256989800-fe5f95da9787?w=700",
        "Braces and teeth alignment treatments."
    ),
    (
        "Root Canal",
        "https://images.unsplash.com/photo-1629909613654-28e377c37b09?w=700",
        "Treatment to help preserve natural teeth."
    ),
    (
        "Pediatric Dentistry",
        "https://images.unsplash.com/photo-1588776814546-1ffcf47267a5?w=700",
        "Gentle dental care for children."
    )
]

for i in range(0, len(services), 3):
    cols = st.columns(3)

    for col, service in zip(cols, services[i:i+3]):
        with col:
            st.image(service[1], use_container_width=True)
            st.subheader(service[0])
            st.write(service[2])
            st.write("")


st.divider()


# WHY CHOOSE US
st.header("Why Choose Ira Dental Clinic?")

f1, f2, f3, f4 = st.columns(4)

with f1:
    st.info("🩺 **Expert Care**")
    st.caption("Professional dental attention.")

with f2:
    st.success("💎 **Modern Technology**")
    st.caption("Contemporary dental equipment.")

with f3:
    st.warning("❤️ **Patient Comfort**")
    st.caption("Friendly and caring environment.")

with f4:
    st.info("✨ **Personalized Care**")
    st.caption("Care designed around your needs.")


st.divider()


# ABOUT US
st.header("About Ira Dental Clinic")

a1, a2 = st.columns(2)

with a1:
    st.image(
        "https://images.unsplash.com/photo-1629909613654-28e377c37b09?w=1000",
        use_container_width=True
    )

with a2:
    st.subheader("Making Every Smile Special ❤️")

    st.write(
        "At Ira Dental Clinic, we believe every smile deserves "
        "the best care."
    )

    st.write(
        "Our goal is to provide a welcoming environment, "
        "personalized treatment and quality dental care."
    )

    st.markdown("""
    - Patient-first approach
    - Comfortable treatment experience
    - Personalized dental care
    - Family-friendly environment
    - Focus on healthy smiles
    """)


st.divider()


# APPOINTMENT BOOKING
st.header("📅 Book Your Appointment")
st.caption("Fill in your details and request an appointment.")

with st.form("appointment_form"):

    name = st.text_input("Full Name")

    c1, c2 = st.columns(2)

    with c1:
        phone = st.text_input("Mobile Number")

    with c2:
        date = st.date_input("Preferred Appointment Date")

    treatment = st.selectbox(
        "Select Dental Service",
        [
            "General Dentistry",
            "Teeth Whitening",
            "Dental Implants",
            "Orthodontics",
            "Root Canal",
            "Pediatric Dentistry",
            "Other"
        ]
    )

    message = st.text_area("Additional Message")

    submitted = st.form_submit_button(
        "Submit Appointment Request",
        use_container_width=True
    )

    if submitted:

        if not name.strip() or not phone.strip():
            st.error("Please enter your name and mobile number.")

        elif not phone.isdigit() or len(phone) != 10:
            st.error("Enter a valid 10-digit mobile number.")

        else:
            st.success("🎉 Appointment request submitted!")

            st.write("Name:", name)
            st.write("Phone:", phone)
            st.write("Date:", date)
            st.write("Service:", treatment)


st.divider()


# CONTACT
st.header("Ready for a Beautiful Smile? 😁")
st.write("Visit Ira Dental Clinic and give your smile the care it deserves.")

c1, c2, c3 = st.columns(3)

with c1:
    st.subheader("📍 Address")
    st.write("Plot 13 ,Patel Enclave,Sainkpuri,500067")

with c2:
    st.subheader("📞 Contact")
    st.write("Add clinic phone number")

with c3:
    st.subheader("🕒 Timings")
    st.write("Add clinic working hours")


st.divider()

st.subheader("🦷 Ira Dental Clinic")
st.caption("Your Smile, Our Passion! | © 2026 Ira Dental Clinic")
