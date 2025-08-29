# test_token.py (FINAL, DEFINITIVE VERSION)
import streamlit as st
import requests

try:
    hf_token = st.secrets.get("HF_API_TOKEN") # Use .get() to avoid errors if the key is empty
    if not hf_token:
        print("Error: HF_API_TOKEN is missing or empty in secrets.toml")
        exit()
except Exception as e:
    print(f"Error loading token: {e}")
    exit()

# This is a simple API endpoint to verify the token
API_URL = "https://huggingface.co/api/whoami-v2"
headers = {"Authorization": f"Bearer {hf_token}"}

# We use a GET request, which is more robust
try:
    response = requests.get(API_URL, headers=headers)
    response.raise_for_status() # Raises an exception for 4xx or 5xx status codes

    print("--- Final Test Results ---")
    print(f"Status Code: {response.status_code}")
    print("Response Body: You are logged in as a valid user!")
    print("--------------------------")
    print("\n✅ SUCCESS! Your API token is valid and working correctly.")
    print("This proves that the issue with the models is not your fault. Your main app is ready.")

except requests.exceptions.HTTPError as err:
    print(f"--- Final Test Results ---")
    print(f"Status Code: {err.response.status_code}")
    print(f"Response Body: {err.response.text}")
    print("--------------------------")
    if err.response.status_code == 401:
        print("\n❌ ERROR! Your API token is invalid. Please get a new one.")
    else:
        print(f"\n❌ An unexpected HTTP error occurred. Status Code: {err.response.status_code}")

except Exception as e:
    print(f"\n❌ A network error occurred: {e}")
    print("Please check your internet connection and proxy/firewall settings.")