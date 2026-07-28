# AI Research Assistant

A comprehensive research assistant that leverages multiple AI models (OpenAI GPT and Google Gemini) with intelligent routing, caching, budget management, and cost estimation.

## Features

- 🤖 **Multi-Model Support**: Seamlessly switch between OpenAI (GPT-4, GPT-3.5) and Google Gemini models
- 🧠 **Intelligent Routing**: Automatically routes queries to the most appropriate model based on query type and topic complexity
- 💾 **Smart Caching**: 24-hour TTL cache to avoid duplicate API calls and reduce costs
- 💰 **Budget Management**: Daily and monthly spending limits with real-time cost tracking
- 🔍 **Deduplication**: Prevents redundant queries for the same topics
- 📊 **Token Counting**: Accurate token estimation for both OpenAI and Gemini models
- 🗣️ **Multi-turn Conversation**: Maintains conversation history for contextual responses

## Project Structure

```
├── core/
│   ├── budget.py         # Budget management and cost tracking
│   ├── cache.py          # Query result caching with TTL
│   └── router.py         # Intelligent model routing
├── models/
│   ├── gemini_client.py  # Google Gemini API integration
│   └── openai_client.py  # OpenAI API integration
├── utils/
│   ├── token_counter.py  # Token counting for both model types
│   ├── cost_estimator.py # Cost estimation utilities
│   └── deduplicator.py   # Query deduplication
├── research_assistant.py # Main research assistant class
├── config.py             # Configuration settings
├── main.py               # CLI entry point
└── requirements.txt      # Project dependencies
```

## Installation

### Prerequisites
- Python 3.8+
- pip or conda

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/ai-research-assistant.git
cd ai-research-assistant
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure API keys:
Create a `.env` file in the project root and add your API keys:
```bash
OPENAI_API_KEY=your_openai_key_here
GOOGLE_API_KEY=your_gemini_key_here
```

## Usage

### Basic Example

```python
from research_assistant import AIResearchAssistant

# Initialize with budget limits
assistant = AIResearchAssistant(daily_budget=0.02, monthly_budget=0.30)

# Research a topic
response = assistant.research("Quantum Entanglement", query_type="deep_analysis")
print(response)

# Get statistics
stats = assistant.get_stats()
print(stats)
```

### Command Line Usage

```bash
python main.py "Your research topic" --query-type deep_analysis
```

## Configuration

### Budget Management

Set daily and monthly spending limits:
```python
assistant = AIResearchAssistant(
    daily_budget=0.02,      # $0.02 per day
    monthly_budget=0.30     # $0.30 per month
)
```

### Query Types

- `quick_lookup`: Fast, simple queries (Gemini by default)
- `deep_analysis`: Complex, detailed analysis (GPT-4 by default)

## API Keys

This project requires API keys for:
- **OpenAI**: https://platform.openai.com/api-keys
- **Google Gemini**: https://makersuite.google.com/app/apikey

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions, please open an issue on GitHub.
