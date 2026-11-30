# ✈️ TripPilot AI – Agentic AI Travel Planning Platform

**TripPilot AI** is an intelligent, AI-powered travel planning platform built using Python, Streamlit, LangChain and Google Gemini. It simplifies travel planning by generating personalized recommendations for flights, hotels, weather, destinations, itineraries and travel budgets.

Powered by an Agentic AI workflow, TripPilot uses an AI travel agent to process user requirements and utilize available travel tools to create a personalized travel plan.

## 🌟 Key Features

- ✈️ **Smart Flight Recommendations:** Get flight suggestions based on cheapest or fastest travel preferences.
- 🏨 **Hotel Recommendations:** Discover hotel options suited to your travel requirements and budget.
- 🌤️ **Weather Insights:** Retrieve destination weather information to support travel planning.
- 🗺️ **Destination Discovery:** Explore recommended attractions and places to visit.
- 📅 **Personalized Itinerary:** Generate structured, day-wise travel plans.
- 💰 **Smart Budget Planning:** Get a complete estimated budget breakdown.
- 🤖 **Agentic AI Travel Assistant:** Use an AI-powered travel agent to process travel requirements and coordinate available tools.
- 🎨 **Interactive User Interface:** Plan trips through a clean and responsive Streamlit interface.

## 🤖 Agentic AI Architecture

TripPilot AI goes beyond basic prompt-based responses by incorporating an agent-based travel planning workflow.

The application uses **LangChain and Google Gemini** to power its AI travel agent.

### Agentic AI Capabilities

- **User Intent Understanding:** Interprets travel requirements, destinations, budgets and preferences.
- **Intelligent Task Processing:** Processes complex travel requests through an AI-powered workflow.
- **Tool Utilization:** Uses available travel tools to gather relevant travel information.
- **Multi-Step Travel Planning:** Coordinates flight, hotel, weather and destination recommendations.
- **Contextual Recommendations:** Generates travel suggestions based on user-provided requirements.
- **Dynamic Itinerary Generation:** Produces personalized travel plans with day-wise activities and budget estimates.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| AI Framework | LangChain |
| LLM | Google Gemini |
| AI Integration | langchain-google-genai |
| HTTP Requests | Requests |
| Environment Management | python-dotenv |

## ⚙️ How It Works

1. **Enter Travel Details:** Provide departure city, destination, number of travelers, trip duration and budget.
2. **Select Preferences:** Choose your preferred flight option – Cheapest or Fastest.
3. **AI Agent Execution:** LangChain and Google Gemini power the travel-planning workflow.
4. **Travel Information Retrieval:** The agent uses available travel tools to obtain relevant information.
5. **Personalized Planning:** Generate flight and hotel recommendations, weather insights, attractions, itinerary and budget breakdown.
6. **View Travel Plan:** Receive your personalized travel plan through the Streamlit interface.

## 📂 Project Structure

```text
TripPilot-AI/
│
├── app.py
│
├── agent/
│   └── travel_agent.py
│
├── requirements.txt
├── .env
├── .gitignore
│
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd TripPilot-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Replace the placeholder with your own API key.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## 📁 Complete Project Files

The complete project source code and supporting resources are available through the following Google Drive folder:

### [📂 Access Complete TripPilot AI Project](https://drive.google.com/drive/folders/1pMdC9wOWtmfPfQLc3RqxPbYgVVIIl5uP?usp=drive_link)

## 🎯 Project Objective

The primary objective of TripPilot AI is to explore the practical implementation of Generative AI and Agentic AI in the travel industry by developing an intelligent travel assistant that simplifies personalized trip planning.

## 🔮 Future Enhancements

- Real-time flight availability and booking integrations.
- Hotel booking integrations.
- Interactive maps and route optimization.
- Live weather updates.
- Enhanced multi-agent travel planning.
- Travel expense tracking.
- Personalized travel history and preferences.

## ⚠️ Disclaimer

TripPilot AI is an educational and experimental project. Travel recommendations, prices and availability should be independently verified before making actual bookings.

---

**Built with ❤️ using Python, LangChain, Google Gemini and Agentic AI.**
