# Ecommerce AI Agent Backend

A FastAPI-based backend service that provides an AI-powered chat interface using OpenAI's GPT models and LangGraph.

## Features

- FastAPI REST API
- OpenAI GPT integration
- LangGraph workflow management
- Chat-based interaction

## Setup

### 1. Install Dependencies

```bash
uv sync
```

### 2. Environment Configuration

You need to set up your OpenAI API key. Create a `.env` file in the root directory:

```bash
# Copy the template
cp env_template.txt .env

# Edit the .env file and add your actual OpenAI API key
OPENAI_API_KEY=your_actual_openai_api_key_here
```

**Important**: Never commit your `.env` file to version control!

### 3. Get OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign in or create an account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key and paste it in your `.env` file

## Running the Application

### Development Mode

```bash
uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### POST /chat

Send a chat message and get an AI-generated response.

**Request Body:**
```json
{
  "message": "Your message here"
}
```

**Response:**
```json
{
  "reply": "AI generated response"
}
```

## Project Structure

- `main.py` - Main FastAPI application with LangGraph setup
- `pyproject.toml` - Project dependencies and configuration
- `env_template.txt` - Environment variables template
- `.env` - Environment variables (create this file)

## Dependencies

- FastAPI - Web framework
- LangChain - LLM framework
- LangGraph - Workflow orchestration
- OpenAI - AI model integration
- Python-dotenv - Environment variable management

## Troubleshooting

### "OPENAI_API_KEY environment variable is not set"

1. Make sure you have a `.env` file in the root directory
2. Verify the `.env` file contains `OPENAI_API_KEY=your_key_here`
3. Restart your application after creating/modifying the `.env` file

### API Key Issues

- Ensure your OpenAI API key is valid and has sufficient credits
- Check if your OpenAI account is active
- Verify the API key format (should start with `sk-`)

