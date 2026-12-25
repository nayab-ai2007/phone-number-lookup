# Phone Number Basic Lookup Tool 📞

A lightweight Python script that extracts basic public metadata (Country/Region, Telecom Carrier, and Timezone) from any valid international phone number using Google's `phonenumbers` library.

## ⚠️ Disclaimer
This tool is created **strictly for educational purposes and basic OSINT (Open Source Intelligence) learning**. 
- It **does not** track real-time GPS location.
- It **does not** access private call logs, SMS, or personal user data.
- All information is derived solely from publicly available international telecom numbering plans.

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd phone-number-lookup
   ```

2. **Install the required library:**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

Run the Python script from your terminal:

```bash
python number_info.py
```

Enter the phone number along with its country code when prompted (e.g., `+919876543210`).

### Example Output
```text
=== Phone Number Basic OSINT Tool ===
Enter phone number with country code (e.g., +919876543210): +919876543210

--- Phone Number Details ---
Number           : +919876543210
Country / Region : India
Telecom Operator : Airtel
Timezone         : Asia/Calcutta
----------------------------
```

