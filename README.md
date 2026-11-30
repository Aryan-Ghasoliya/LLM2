# Generative AI

A collection of beginner-friendly Generative AI practice projects built with Python and LangChain. This repository includes examples for chat models, prompt templates, structured output parsing, embeddings, Hugging Face models, and Streamlit web interfaces.

## Features

- Groq-powered chat completion examples
- Personality-based AI chatbot
- Streamlit chatbot interface
- Structured movie information extraction with Pydantic
- Google Gemini model integration
- Hugging Face language and embedding model examples
- Environment variable-based API key management

## Project Structure

```text
Practice Gen AI/
|-- chatmodel/
|   |-- chatmodel.py          # Basic Groq chat model example
|   |-- chatbot.py            # Terminal personality chatbot
|   |-- UIchatbot.py          # Streamlit personality chatbot
|   |-- gemanichatmodel.py    # Google Gemini chat model example
|   `-- huggingface.py        # Local Hugging Face pipeline example
|-- embeddings/
|   `-- embeddingmodels.py    # Hugging Face embedding example
|-- sage.py                   # Movie data extraction in the terminal
|-- UIsage.py                 # Streamlit movie data extractor
|-- test.py                   # LangChain installation check
|-- requirement.txt           # Python dependencies
|-- .env                      # API keys (must not be committed)
`-- .gitignore
```

## Technologies Used

- Python
- LangChain
- Groq
- Google Gemini
- Hugging Face Transformers
- Streamlit
- Pydantic
- ChromaDB
- FAISS
- python-dotenv

## Prerequisites

- Python 3.10 or later
- A Groq API key for Groq examples
- A Google API key for the Gemini example
- Internet access for hosted models and Hugging Face downloads

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY-NAME.git
cd YOUR-REPOSITORY-NAME
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux or macOS:

```bash
source .venv/bin/activate
```

3. Install the dependencies:

```bash
pip install -r requirement.txt
```

4. Create a `.env` file in the project root and add the required API keys:

```env
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
HUGGINGFACEHUB_API_TOKEN=your_hugging_face_token
```

Replace the example values with your own API keys. Never upload the `.env` file or expose API keys in source code.

## Running the Projects

### Streamlit Applications

Run the movie information extractor:

```bash
streamlit run UIsage.py
```

Run the personality chatbot:

```bash
streamlit run chatmodel/UIchatbot.py
```

### Terminal Chatbot

```bash
python chatmodel/chatbot.py
```

Enter `1` for funny mode, `2` for angry mode, or `3` for sad mode. Enter `0` to exit.

### Groq Chat Example

```bash
python chatmodel/chatmodel.py
```

### Movie Information Extraction

```bash
python sage.py
```

Enter a paragraph describing a movie. The application converts the text into structured movie fields.

### Google Gemini Example

```bash
python chatmodel/gemanichatmodel.py
```

### Hugging Face Examples

Run a local text-generation pipeline:

```bash
python chatmodel/huggingface.py
```

Generate embeddings:

```bash
python embeddings/embeddingmodels.py
```

### Check LangChain Installation

```bash
python test.py
```

## Example Environment Variables

| Variable | Used By |
|---|---|
| `GROQ_API_KEY` | Groq/LangChain chat examples |
| `GOOGLE_API_KEY` | Google Gemini example |
| `HUGGINGFACEHUB_API_TOKEN` | Private or restricted Hugging Face resources |

API key variable names may vary depending on the provider SDK or LangChain integration. Use the variable names expected by your installed package.

## Learning Topics Covered

- Chat model initialization
- LangChain system and human messages
- Prompt templates
- Structured output parsing
- Pydantic models
- Environment variable configuration
- Streamlit state management
- Hugging Face pipelines
- Text embeddings

## Security

- Keep `.env` private.
- Do not commit API keys or credentials.
- Confirm `.env`, `.venv`, and `.vscode` are ignored by Git before your first push.
- Rotate any API key that is accidentally exposed.

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new branch:

```bash
git checkout -b feature/your-feature-name
```

3. Make your changes and commit them:

```bash
git add .
git commit -m "Add your feature"
```

4. Push the branch and open a pull request.

## License

No license has been specified yet. Add a `LICENSE` file if you want to allow others to use or distribute this project.
