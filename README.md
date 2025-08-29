# GourmetBot 🤖 - Your AI Restaurant Concierge

A conversational AI chatbot built with Python, Streamlit, and a locally-run LLM using Ollama. This project demonstrates the ability to build and run a complete generative AI application from the ground up without relying on external APIs.

---

##  Demo 🎬

**(This is the most important part!)**
*Use a screen recorder (like the free tools ScreenToGif or Kap) to record a short video of you interacting with the chatbot. Convert it to a GIF and drag-and-drop it here on the GitHub website.*



---

## ✨ Features

- **Conversational Menu Expert:** Answers detailed questions about the restaurant's menu items.
- **Friendly Persona:** Engages users with a warm and helpful personality.
- **Local AI Model:** Runs completely offline using the TinyLlama model via Ollama.
- **Interactive UI:** A clean and simple user interface built with Streamlit.

---

## 🛠️ Tech Stack

- **Language:** Python
- **Frameworks:** Streamlit (for UI), Ollama (for local LLM hosting)
- **AI Model:** TinyLlama (`tinyllama:1.1b`)

---

## 🚀 How to Run Locally

To run this project on your own machine, please follow these steps:

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/aylarajesh/Bot.git](https://github.com/aylarajesh/Bot.git)
    cd your-repo-name
    ```

2.  **Install Ollama:**
    - Download and install Ollama from [ollama.com](https://ollama.com/).

3.  **Download the AI Model:**
    - Open your terminal and run:
    ```bash
    ollama run tinyllama
    ```

4.  **Set up Python Environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

5.  **Run the App:**
    ```bash
    streamlit run app.py
    ```