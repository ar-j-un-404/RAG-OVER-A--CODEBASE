# RAG Over a Codebase

## Overview

RAG Over a Codebase is a Retrieval-Augmented Generation (RAG) tool that allows users to ask questions about a Python codebase using natural language.

The application scans Python files from a `project` folder, divides the code into smaller chunks, generates semantic embeddings, retrieves the most relevant chunks using cosine similarity, and sends the retrieved context to a local Ollama LLM to generate an answer.

This project demonstrates how RAG can be applied to source code instead of traditional documents.

## Features

- Recursively discovers Python files inside the `project` folder
- Splits Python source code into chunks
- Generates semantic embeddings using Sentence Transformers
- Generates embeddings for user queries
- Performs semantic retrieval using cosine similarity
- Retrieves the most relevant code chunks
- Builds context from retrieved chunks
- Generates answers using an Ollama LLM
- Maintains conversation history during the session
- Provides an interactive command-line interface

## How It Works

The application follows this RAG pipeline:

```text
Codebase
   |
   v
Code Chunks
   |
   v
Embeddings
   |
   v
User Query
   |
   v
Query Embedding
   |
   v
Similarity Search
   |
   v
Retrieved Chunks
   |
   v
Context
   |
   v
Ollama LLM
   |
   v
Answer
```

### 1. Codebase Loading

The application looks inside the `project` folder and recursively searches for Python files.

### 2. Code Chunking

Each Python file is read and divided into smaller chunks.

Chunking prevents the entire codebase from being sent to the LLM at once and allows the retrieval system to find only the relevant sections.

### 3. Embedding Generation

Each code chunk is converted into a numerical vector using the Sentence Transformer model:

```text
all-MiniLM-L6-v2
```

The same model is used to convert the user's question into an embedding.

### 4. Similarity Search

The system calculates cosine similarity between the user's query embedding and the embeddings of the code chunks.

Chunks with higher similarity scores are considered more relevant to the question.

The current implementation retrieves the top three chunks.

### 5. Context Creation

The retrieved chunks are combined into a context that is provided to the LLM.

### 6. LLM Generation

The context, user's question, and conversation history are passed to the Ollama LLM.

The LLM generates an answer based on the retrieved source code.

## Project Structure

```text
rag over a codebase/
|
├── app.py
├── chunking.py
├── embedding.py
├── similarity.py
├── context.py
├── llm.py
├── requirements.txt
├── README.md
|
└── project/
    ├── example.py
    ├── another_file.py
    └── ...
```

The `project` folder is required because it contains the Python codebase that the RAG system analyzes.

Users should place their own `.py` files inside the `project` folder.

## Requirements

- Python
- Ollama
- An Ollama model
- Required Python packages
- Internet access when the Sentence Transformer model needs to be downloaded for the first time

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Sentence Transformers | Generate embeddings |
| all-MiniLM-L6-v2 | Semantic embedding model |
| Cosine Similarity | Compare embeddings |
| Ollama | Run the local LLM |
| LangChain / langchain-ollama | LLM integration |
| pathlib | Discover Python files |

## Installation

The following instructions are intended for Windows Command Prompt.

### 1. Clone the Repository

```cmd
git clone <https://github.com/ar-j-un-404/RAG-OVER-A--CODEBASE.git>
```

### 2. Enter the Project Directory

```cmd
cd "rag over a codebase"
```

### 3. Create a Virtual Environment

```cmd
python -m venv .venv
```

### 4. Activate the Virtual Environment

```cmd
.venv\Scripts\activate
```

### 5. Install Dependencies

```cmd
pip install -r requirements.txt
```

### 6. Install the Ollama Model

Make sure Ollama is installed and available from the command line.

Then pull the model configured in `llm.py`.

For example:

```cmd
ollama pull qwen3:4b
```

If a different model is configured in `llm.py`, pull that model instead.

## Usage

### 1. Create or Keep the `project` Folder

The repository should contain a folder named:

```text
project
```

### 2. Add Python Files

Place the Python files you want to analyze inside the `project` folder.

For example:

```text
project/
├── main.py
├── authentication.py
├── database.py
└── utils.py
```

### 3. Activate the Virtual Environment

```cmd
.venv\Scripts\activate
```

### 4. Make Sure Ollama Is Running

Make sure Ollama is installed and the required model is available.

### 5. Run the Application

```cmd
python app.py
```

### 6. Ask Questions

Example questions:

```text
Explain this code
What model is used?
What does this function do?
How are embeddings created?
How does similarity search work?
```

### 7. Exit the Application

Type:

```text
bye
```

to exit the application.

## Example

A typical interaction looks like:

```text
Ask about the code: what model is used?

AI: The project uses the Sentence Transformer model
all-MiniLM-L6-v2 for generating embeddings.
```

The exact response depends on the code retrieved from the `project` folder and the configured Ollama model.

## Configuration

### Ollama Model

The Ollama model is configured in `llm.py`.

For example:

```python
ChatOllama(
    model="qwen3:4b"
)
```

The model name can be changed if another Ollama model is preferred.

### Project Folder

The project folder is configured in `app.py`:

```python
project_path = Path("project")
```

### Retrieved Chunks

The current similarity implementation retrieves the top three relevant chunks.

This setting can be changed in `similarity.py` if required.

## Technical Explanation

### Code Chunking

Code chunking divides source code into smaller sections so the retrieval system can work with manageable pieces of code.

### Embeddings

An embedding is a numerical representation of text. Code chunks and user queries are converted into vectors using the same embedding model.

### Sentence Transformers

The project uses `all-MiniLM-L6-v2` from Sentence Transformers to generate semantic embeddings.

### Cosine Similarity

Cosine similarity measures how similar two vectors are. The user's query embedding is compared with the embeddings of the code chunks.

### Retrieval

Retrieval finds the most relevant code chunks for the user's question.

### Context

The retrieved chunks are combined into context and provided to the LLM.

### LLM Generation

The Ollama model receives the retrieved context, user's question, and conversation history and generates the final answer.

### Conversation History

Previous questions and answers are stored during the current session and provided to the LLM for subsequent questions.

## Disclaimer

This project is an educational and project-level implementation of Retrieval-Augmented Generation over source code.

The generated answers may be incorrect, incomplete, or misleading.

The quality of the answer depends heavily on the code chunks retrieved by the similarity search system.

If the relevant code is not retrieved, the LLM may not have enough information to provide an accurate answer.

The tool should not be considered a replacement for manually reviewing the source code.

The current implementation is primarily focused on Python codebases.

## Limitations

- Primarily supports Python files
- Retrieval quality depends on the chunking strategy
- Retrieval quality depends on the embedding model
- The current implementation is better suited to small or medium-sized codebases
- Embeddings are recreated when the application starts
- No persistent vector database is currently used
- The application currently provides a command-line interface
- Requires Ollama to be available locally
- Requires an Ollama model to be installed locally
- The quality of generated answers depends on the retrieved context and LLM

## Future Improvements

The following are planned improvements and are not currently implemented:

- Persistent vector database using Chroma or FAISS
- Support for additional programming languages
- AST-based code chunking
- Improved retrieval and reranking
- Metadata filtering
- File-level, function-level, and class-level retrieval
- Web-based user interface
- Code syntax highlighting
- Streaming LLM responses
- Improved conversation memory
- Automatic repository indexing
- GitHub repository integration
- Larger and more capable embedding models
- Configurable top-k retrieval
- Code-aware retrieval
- Improved error handling and logging
- Docker support
- Deployment support

## Learning Goals

This project demonstrates:

- RAG architecture
- Code chunking
- Text embeddings
- Sentence Transformers
- Semantic search
- Cosine similarity
- Vector-based retrieval
- Context construction
- LLM integration
- Local LLMs with Ollama
- Conversation history
- Building an AI tool around an existing codebase

## License

No license has been selected for this project yet.

If the project is intended to be distributed or reused publicly, an appropriate open-source license should be selected and a corresponding `LICENSE` file should be added to the repository.

## Author

Arjun
