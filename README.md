# 🚦 Disaster Traffic Decision Support System (Chennai)

## Overview
An AI-assisted emergency traffic planning system designed to optimize traffic flow during natural disasters in Chennai. This system uses Large Language Models (LLM) to provide intelligent recommendations for emergency vehicle routing and traffic management.

## Features
- **Disaster Detection**: Supports Flood, Earthquake, and Cyclone scenarios
- **Zone-Based Dispatch**: Emergency vehicles can be dispatched from multiple zones (Zone-A, Zone-B, Zone-C)
- **Severity Levels**: Classifies disasters as Low, Medium, or High severity
- **Intelligent Routing**: AI-powered route optimization for emergency response
- **Real-time Map Visualization**: Interactive Folium-based map showing emergency routes and traffic signals
- **Traffic Signal Management**: Simulated countdown timers for intelligent signal coordination

## Project Structure
```
disaster_traffic_llm/
├── app.py                    # Main Streamlit application
├── main.py                   # CLI entry point for testing
├── requirements.txt          # Python dependencies
├── models/
│   ├── llm_engine.py        # LLM-based decision engine (distilgpt2)
│   ├── map_engine.py        # Folium-based map visualization
│   └── prompt_builder.py    # LLM prompt generation
├── data/
│   └── scenario.py          # Disaster scenario data model
├── app/
│   └── ui.py                # Alternative Streamlit UI
└── cache/                   # Model cache directory
```

## Tech Stack
- **Frontend**: Streamlit (web UI)
- **Mapping**: Folium (interactive maps)
- **LLM**: Hugging Face Transformers (distilgpt2 model)
- **Routing Logic**: Custom road-based route definitions

## Installation

1. Clone the repository:
```bash
git clone https://github.com/TheRealJahaan/Disaster_Traffic_LLM.git
cd Disaster_Traffic_LLM
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run the Streamlit App
```bash
streamlit run app.py
```

### Run CLI Tests
```bash
python main.py
```

## Key Components

### LLM Engine
- Uses distilgpt2 for lightweight, local execution
- Generates traffic management recommendations
- No external API calls required

### Map Engine
- Visual representation of Chennai zones
- Disaster epicenter with severity-based styling
- Emergency route highlighting with color-coded paths
- Interactive traffic signal markers with countdown timers

### Scenario Builder
- Configurable disaster types, zones, and severity levels
- Blocked road definitions for impact assessment
- Dynamic prompt generation for LLM analysis

## Future Enhancements
- Integration with real traffic data APIs
- Machine learning-based severity prediction
- Multi-vehicle routing optimization
- Real-time collaboration features
- Mobile app version

## License
MIT License

## Author
Jahaan Suthar ([@TheRealJahaan](https://github.com/TheRealJahaan))
