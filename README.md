# KIA Metadata Assistant

<img width="50%" alt="Meta Data Chat" src="https://github.com/user-attachments/assets/93a56367-d2c5-4240-9cd0-53a3d10a18c9" />


A FastAPI-based service that uses OpenAI's GPT-4o-mini to answer questions about JSON data. This assistant processes user queries and provides answers based on the provided JSON metadata.

<img width="50%" alt="KIA Metadata Assistant Arch" src="https://github.com/user-attachments/assets/9df78811-87a1-4b40-bba9-ddd0056511dd" />

## Features

- RESTful API endpoint for querying JSON data
- OpenAI GPT-4o-mini integration for intelligent responses
- CORS-enabled for cross-origin requests
- Docker support for easy deployment
- Error handling for invalid JSON and API errors

## Prerequisites

- Python 3.9+
- OpenAI API key
- Docker (optional, for containerized deployment)

## Installation

### Local Setup

1. Clone the repository:
```bash
git clone https://gitlab.kit.edu/kit/win/h-lab/research/kia-metadata-assistant.git
cd kia_assistant
```

2. Create and activate a conda environment:
```bash
conda create -n kia-data-assistant python=3.9
conda activate kia-data-assistant
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set your OpenAI API key as an environment variable:
```bash
export OPENAI_API_KEY='your-api-key-here'
```

### Docker Setup

1. Build the Docker image:
```bash
docker build -t kia-assistant .
```

2. Run the container:
```bash
docker run -d -p 80:80 -e OPENAI_API_KEY='your-api-key-here' kia-assistant
```

## Usage

### Running the Service

Start the FastAPI server:
```bash
fastapi run main.py --port 80
```

Or for development with auto-reload:
```bash
fastapi dev main.py
```

### API Endpoint

**POST /**

Query the assistant with JSON data.

**Request Body:**
```json
{
  "user_input": "Your question here",
  "json_data": "{\"key\": \"value\"}"
}
```

**Response:**
```json
{
  "response": "Answer based on the JSON data"
}
```

### Example

```bash
curl -X POST "http://localhost:80/" \
  -H "Content-Type: application/json" \
  -d '{
    "user_input": "What is the name?",
    "json_data": "{\"name\": \"Example\", \"type\": \"Demo\"}"
  }'
```

## Project Structure

```
kia_assistant/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── Dockerfile          # Docker configuration
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Dependencies

- **FastAPI**: Modern web framework for building APIs
- **OpenAI**: OpenAI API client for GPT-4o-mini integration
- **Pydantic**: Data validation using Python type hints

## Configuration

The application uses the following environment variable:

- `OPENAI_API_KEY`: Your OpenAI API key (required)

