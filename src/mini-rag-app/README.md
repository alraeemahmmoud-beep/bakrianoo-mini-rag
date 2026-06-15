# Mini RAG App

## Overview
Mini RAG App is a FastAPI application designed to provide a simple API with a welcome endpoint that returns the application name and version. This project serves as a template for building more complex applications using FastAPI.

## Project Structure
```
mini-rag-app
├── src
│   ├── main.py          # Entry point of the FastAPI application
│   ├── routes
│   │   └── base.py      # Contains API routes
│   ├── helpers
│   │   └── config.py    # Configuration settings management
│   └── types
│       └── index.py     # Custom types and interfaces
├── requirements.txt      # Project dependencies
├── .env                  # Environment variables
└── README.md             # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd mini-rag-app
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory and define your environment variables, such as:
   ```
   APP_NAME=Mini RAG App
   APP_VERSION=1.0.0
   ```

5. **Run the application:**
   ```
   uvicorn src.main:app --reload
   ```

## Usage
Once the application is running, you can access the welcome endpoint at:
```
http://localhost:8000/api/v1/
```
This will return a JSON response with the application name and version.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.