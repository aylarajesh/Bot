# chatbot_logic.py
import requests
import json

OLLAMA_API_URL = "http://localhost:11434/api/generate"

# This new function is much simpler. It just takes the final, complete prompt.
def get_chatbot_response(full_prompt):
    """
    Gets a response from the local Ollama server with a single, complete prompt.
    """
    payload = {
        "model": "tinyllama", # Using the faster model
        "prompt": full_prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()
        
        full_response_text = ""
        # The response from Ollama is a stream of JSON objects, we take the last one
        for line in response.text.strip().split('\n'):
            json_line = json.loads(line)
            full_response_text += json_line.get("response", "")

        return full_response_text.strip()

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return "Error: Could not connect to the local Ollama server. Is it running?"
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        print(f"An error occurred parsing the response: {e}")
        return "Sorry, I received an unexpected response from the local AI model."