# Day 6 – Workflows, Planning and LangGraph

## Routine_Rescue AI

### Overview
Day 6 focused on building workflow-based AI applications using routing, state management, nodes, conditional edges and LangGraph.

In this workshop task, I adapted the concepts into **Routine_Rescue AI**, a student productivity assistant that routes user requests into task planning, study assistance or general conversation.

### Objective
To implement a structured AI workflow that identifies a student's intent and routes the request to the appropriate processing node.

### Concepts Implemented
- Workflow design
- Intent classification
- Routing
- State management
- Nodes
- Conditional edges
- LangGraph StateGraph
- Graph compilation
- Graph execution
- Interactive chatbot

### Workflow Architecture

1. **User Input** – Receives the student's message.
2. **Classification Node** – Identifies the message category.
3. **Router** – Determines which path to follow.
4. **Task Node** – Helps organize tasks and create plans.
5. **Study Node** – Helps explain academic and technical topics.
6. **Other Node** – Handles greetings and general messages.
7. **Output** – Returns the response to the student.

### Workflow

User Input → Classification → Routing

- Task → Task Planning Node → Output
- Study → Study Node → Output
- Other → Other Node → Output

### Technologies Used
- Python
- LangChain
- LangGraph
- Groq LLM
- Wikipedia Tool
- Google Colab

### Implementation
The workflow was implemented using LangGraph's `StateGraph`.

A custom state was defined to store the user message, detected intent and generated reply.

An LLM-based classification function categorizes messages into:
- `task`
- `study`
- `other`

Conditional edges route the workflow to the appropriate node based on the detected intent.

The graph was compiled and tested using `graph.invoke()`. An interactive loop was also implemented to allow continuous conversations and exit commands such as `bye`, `thanks` and `exit`.

### Testing
The workflow was tested with:

- **Task Planning:** Planning assignments and DSA tasks.
- **Study Assistance:** Explaining Machine Learning concepts.
- **General Conversation:** Greetings such as "Hi".
- **Exit Handling:** Ending the interaction using exit phrases.

### Learning Outcome
Through Day 6, I learned how to build structured AI workflows, classify user inputs, route requests using conditional edges, manage workflow state and execute graph-based applications using LangGraph.

### Project
**Routine_Rescue AI** – An AI-powered student productivity assistant.

---
*Agentic AI Workshop – Day 6*
