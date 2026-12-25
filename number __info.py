import phonenumbers
from phonenumbers import geocoder, carrier, timezone

def get_number_details(phone_number):
    try:
        parsed_number = phonenumbers.parse(phone_number)
        
        if not phonenumbers.is_valid_number(parsed_number):
            print("\n[!] Invalid phone number! Please include the country code (e.g., +91).")
            return

        region = geocoder.description_for_number(parsed_number, "en")
        operator = carrier.name_for_number(parsed_number, "en")
        time_zones = timezone.time_zones_for_number(parsed_number)

        print("\n--- Phone Number Details ---")
        print(f"Number           : {phone_number}")
        print(f"Country / Region : {region if region else 'Unknown'}")
        print(f"Telecom Operator : {operator if operator else 'Unknown'}")
        print(f"Timezone         : {', '.join(time_zones)}")
        print("----------------------------\n")

    except phonenumbers.NumberParseException as e:
        print(f"\n[!] Error: {e}\n")

if __name__ == "__main__":
    print("=== Phone Number Basic OSINT Tool ===")
    number = input("Enter phone number with country code (e.g., +919876543210): ")
    get_number_details(number)
