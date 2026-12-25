import streamlit as st
import phonenumbers
from phonenumbers import geocoder, carrier, timezone

st.set_page_config(page_title="Phone Number Lookup", page_icon="📞")

st.title("📞 Phone Number Basic Lookup")
st.write("Kisi bhi international phone number ki basic public details (Country, Operator, Timezone) check karein.")

phone_number = st.text_input("Phone number dalein (Country code ke saath, jaise +919876543210):")

if st.button("Check Details"):
    if phone_number:
        try:
            parsed_number = phonenumbers.parse(phone_number)
            
            if not phonenumbers.is_valid_number(parsed_number):
                st.error("❌ Invalid phone number! Country code zaroor lagayein (e.g., +91).")
            else:
                region = geocoder.description_for_number(parsed_number, "en")
                operator = carrier.name_for_number(parsed_number, "en")
                time_zones = timezone.time_zones_for_number(parsed_number)

                st.success("✅ Valid Number Found!")
                st.write(f"**Number:** {phone_number}")
                st.write(f"**Country / Region:** {region if region else 'Unknown'}")
                st.write(f"**Telecom Operator:** {operator if operator else 'Unknown'}")
                st.write(f"**Timezone:** {', '.join(time_zones)}")

        except phonenumbers.NumberParseException as e:
            st.error(f"⚠️ Error: {e}")
    else:
        st.warning("Pehle koi phone number type karein.")
