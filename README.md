# 🚀 AI-Based Content Optimizer

A comprehensive Streamlit-based marketing automation platform that leverages AI to generate, optimize, and test marketing content across multiple platforms.

## Features

### 📝 Content Generation
- AI-powered content creation using Groq/Gemini APIs
- Multi-platform support (Twitter, LinkedIn, Instagram, Facebook, YouTube)
- Customizable tone, audience targeting, and keyword optimization
- Batch generation of content variations

### 🎯 Trend Optimization
- Real-time trend analysis and hashtag scoring
- Content optimization based on trending topics
- Automatic hashtag management and placement
- Platform-specific content adaptation

### 💬 Sentiment Analysis
- VADER sentiment analysis with polarity scoring
- Toxicity detection for content safety
- Multi-language support
- Detailed sentiment breakdowns

### 🧪 A/B Testing
- Comprehensive A/B testing simulation
- Click-through rate (CTR) and conversion rate analysis
- Statistical significance testing
- Winner variant identification with detailed metrics

### 📊 Metrics & Reporting
- Google Sheets integration for data persistence
- Slack notifications for campaign winners
- Performance dashboards and analytics
- Historical metrics tracking

## Installation

### Prerequisites
- Python 3.8+
- Streamlit
- All dependencies listed in `requirements.txt`

### Setup

1. **Clone or download the repository:**
   ```bash
   cd "AI-Based Content Optimizer"
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` with your API keys:
   - `GROQ_API_KEY` - Groq API key
   - `GENAI_API_KEY` - Google GenAI API key
   - `SLACK_BOT_TOKEN` - Slack bot token (optional)
   - Google Sheets credentials

5. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

## Project Structure

```
AI-Based Content Optimizer/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── LICENSE                        # MIT License
├── credentials/                   # API credentials (gitignored)
├── data/                          # CSV data files
├── models/                        # Trained ML models
└── app/
    ├── __init__.py
    ├── content_engine/            # Content generation & optimization
    │   ├── content_generator.py
    │   ├── dynamic_prompt.py
    │   └── trend_based_optimizer.py
    ├── sentiment_engine/          # Sentiment analysis
    │   ├── sentiment_analyzer.py
    │   └── sentiment.py
    ├── ab_testing/                # A/B testing module
    │   └── ab_coach.py
    ├── metrics_engine/            # Metrics tracking
    │   ├── metrics_hub.py
    │   ├── metrics_tracker.py
    │   └── tracker.py
    ├── ml_models/                 # ML model training
    │   ├── train_model.py
    │   └── train_model3.py
    ├── notifications/             # Slack notifications
    │   └── slack_notifier.py
    └── ab_testing/
```

## Usage

### 1. Content Generation
- Enter topic, audience, tone, and platform
- Set target word count and number of variations
- Generate raw AI-powered content variations
- Download CSV results

### 2. Trend Optimization
- Apply trend analysis to generated content
- Automatic hashtag and keyword optimization
- Platform-specific content formatting

### 3. Sentiment Analysis
- Analyze sentiment polarity of your content
- Detect toxicity and profanity
- Review sentiment distribution across variations

### 4. A/B Testing
- Set impressions per variation
- Run simulated A/B tests
- Identify winning variants
- Send results to Slack

### 5. Metrics & Reports
- View comprehensive performance dashboards
- Push metrics to Google Sheets
- Track campaign performance
- Export historical data

## API Integration

### Supported APIs
- **Groq** - Fast LLM inference
- **Google GenAI** - Alternative LLM provider
- **Slack** - Notifications and alerts
- **Google Sheets** - Data persistence
- **VADER Sentiment** - Sentiment analysis

## Configuration

### Environment Variables (.env)
```
GROQ_API_KEY=your_groq_api_key
GENAI_API_KEY=your_google_genai_key
SLACK_BOT_TOKEN=your_slack_token
SLACK_WEBHOOK_URL=your_webhook_url
GOOGLE_SHEETS_CREDS=path/to/credentials.json
```

## Development

### Running Tests
```bash
pytest app/metrics_engine/test_metrics_engine.py
```

### Code Quality
- Follows PEP 8 standards
- Type hints for better IDE support
- Comprehensive error handling
- Logging for debugging

## Performance

- **Content Generation**: ~5-15 seconds per batch
- **Sentiment Analysis**: ~2-5 seconds for 10 items
- **A/B Testing**: Instant simulation
- **Trend Analysis**: Real-time scoring

## Troubleshooting

### Common Issues

1. **API Key Not Found**
   - Ensure `.env` file exists with valid API keys
   - Check `.gitignore` to prevent credential leaks

2. **Google Sheets Integration Fails**
   - Verify credentials.json has proper permissions
   - Ensure sheet is shared with service account email

3. **Slack Notifications Not Working**
   - Validate bot token has required scopes
   - Check webhook URL is correct

## Contributing

Contributions are welcome! Please ensure:
- Code follows PEP 8 standards
- Tests are added for new features
- Documentation is updated
- Sensitive credentials are never committed

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For issues, questions, or feature requests, please open an issue in the repository.

---

**Built with ❤️ using Streamlit, Python, and AI**
