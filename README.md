# Routine_Rescue AI
### An AI-Powered Student Productivity Assistant

Routine_Rescue AI is an AI-powered student productivity assistant developed as part of an Agentic AI Workshop. It helps students organize their tasks, plan their work, understand academic concepts and interact with an AI assistant through structured workflows.

This project was developed by adapting the concepts learned across workshop Days 1–6 into a student-focused AI application.

---

## Project Objective

Students often struggle with managing assignments, balancing DSA practice, organizing study schedules and understanding technical topics.

Routine_Rescue AI aims to assist students by providing:

- Task planning and prioritization.
- AI-powered study assistance.
- Task time estimation.
- Task tracking using Google Sheets.
- PDF-based question answering.
- Intent-based routing and workflow execution.

---

## Features

### 1. AI Task Planning
- Helps students organize assignments and study tasks.
- Provides structured productivity suggestions.
- Helps prioritize tasks based on the user's request.

### 2. Study Assistant
- Explains academic and technical concepts.
- Provides student-friendly explanations.
- Supports knowledge-based queries.

### 3. Task Tracking
- Integrates Google Sheets for task storage.
- Records task details such as task name, subject, priority, deadline, estimated duration and status.
- Allows task viewing and management through implemented tools.

### 4. PDF-Based Study Assistance
- Extracts content from uploaded PDF documents.
- Splits content into chunks.
- Generates embeddings.
- Uses FAISS for similarity search.
- Retrieves relevant information to answer questions grounded in the PDF.

### 5. Intelligent Routing
- Classifies user messages.
- Routes requests to appropriate workflow nodes.
- Separates task planning, study assistance and general conversation.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM interaction and chains |
| LangGraph | Workflow and graph-based routing |
| Groq | LLM inference |
| Google Colab | Development and execution |
| Google Sheets | Task storage |
| FAISS | Vector similarity search |
| Sentence Transformers | Embedding generation |
| PyMuPDF | PDF text extraction |
| Wikipedia | Knowledge tool integration |

---

## Workshop Implementation

### Day 1 – Introduction to LLMs and Prompt Engineering
- LLM integration using Groq.
- Prompt engineering.
- System prompts.
- AI task planning.
- Prompt Guard introduction.

### Day 2 – Structured AI Interaction
- Classification.
- Few-shot prompting.
- Structured outputs.
- Task prioritization.
- Function design.
- Logging and decorators.
- Conversation history.
- Error handling.

### Day 3 – Building Conversational AI Chains
- LangChain prompt templates.
- ChatPromptTemplate.
- MessagesPlaceholder.
- Output parsers.
- LCEL chains.
- Conversation history.
- Chain testing.

### Day 4 – AI Agents and Tools
- LLM-powered agent interaction.
- Tool integration.
- Task time estimation.
- Google Sheets integration.
- Task creation.
- Task viewing.
- Task validation and confirmation.

### Day 5 – Retrieval-Augmented Generation (RAG)
- PDF document processing.
- Text extraction.
- OCR fallback.
- Chunking.
- Embedding generation.
- FAISS vector indexing.
- Similarity search.
- Context-grounded question answering.

### Day 6 – Workflows, Planning and LangGraph
- Workflow architecture.
- Intent classification.
- Router.
- State management.
- Nodes.
- Conditional edges.
- Graph compilation.
- Graph execution.
- Interactive workflow.

---

## Workflow Architecture

```mermaid
flowchart TD
    A[Student Input] --> B[AI Processing]
    B --> C{Request Type}

    C --> D[Task Planning]
    C --> E[Study Assistance]
    C --> F[General Conversation]

    D --> G[Task Tools and Google Sheets]
    E --> H[Knowledge and Study Support]
    F --> I[General Response]

    G --> J[AI Response]
    H --> J
    I --> J
```

---

## RAG Architecture

```mermaid
flowchart TD
    A[Upload PDF] --> B[Extract Text]
    B --> C[Chunk Documents]
    C --> D[Generate Embeddings]
    D --> E[FAISS Vector Store]

    F[Student Question] --> G[Query Embedding]
    G --> H[Similarity Search]
    H --> E

    E --> I[Retrieve Relevant Context]
    I --> J[Groq LLM]
    J --> K[Grounded Answer]
```

---

## LangGraph Workflow

```mermaid
flowchart TD
    A[START] --> B[Classify Intent]
    B --> C{Router}

    C -->|task| D[Task Node]
    C -->|study| E[Study Node]
    C -->|other| F[Other Node]

    D --> G[END]
    E --> G
    F --> G
```

---

## Testing

The project was tested through multiple interactions:

- Task planning requests.
- Assignment and DSA organization.
- Academic concept explanations.
- PDF-based information retrieval.
- Task storage using Google Sheets.
- Intent classification.
- Workflow routing.
- Interactive chat and exit handling.

---

## Learning Outcomes

Through this project, I explored:

- Prompt engineering and LLM integration.
- Conversational AI.
- Structured AI responses.
- LangChain chains.
- AI agents and tools.
- Google Sheets integration.
- Retrieval-Augmented Generation.
- Embeddings and vector search.
- FAISS.
- Workflow-based AI development.
- LangGraph and conditional routing.

---

## Future Enhancements

- Automated timetable generation.
- Dynamic task scheduling based on available time.
- Deadline-aware task prioritization.
- Persistent conversation memory.
- Multi-agent collaboration.
- Better PDF understanding.
- Web-based user interface.
- Personalized productivity analytics.

---

## Project Details

**Project Name:** Routine_Rescue AI  
**Domain:** Agentic AI / Student Productivity  
**Development Platform:** Google Colab  
**Workshop:** Agentic AI Workshop  

---

Built while learning and experimenting with Agentic AI concepts, one workshop day at a time.
