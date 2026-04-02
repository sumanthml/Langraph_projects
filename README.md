# 🕸️ LangGraph Orchestration Suite
**Production-grade AI systems featuring stateful workflows, multi-agent coordination, and persistent memory.**

This repository serves as a portfolio of advanced Agentic AI systems built using **LangGraph**. Unlike standard linear pipelines, these projects leverage **State Machines** to handle complex, non-linear logic, human-in-the-loop interactions, and self-correcting loops.

---

## 🚀 Projects Overview

### 1. Sentinel-Agent: Review Orchestration System
An end-to-end intelligent system that processes customer feedback using a hybrid approach of classical Machine Learning and Agentic Workflows.
* **Core Brain:** Scikit-Learn Logistic Regression (TF-IDF) achieving **90% Accuracy**.
* **Orchestration:** LangGraph State Machine for conditional routing.
* **Key Feature:** High-confidence negative reviews are automatically "Escalated," while standard reviews receive automated responses.
* **Tech Stack:** Python, LangGraph, Scikit-Learn, Pickle, Docker.

### 2. Simple BMI Calculator
A foundational utility demonstrating basic Python integration and clean project structure.

---

## 🏗️ Architectural Principles

Each project in this repository follows a strict **Modular Architecture**:

* **`state.py`**: Centralized `TypedDict` acting as a single source of truth for the agent.
* **`nodes.py`**: Isolated "Worker" functions (Processors, Analyzers, Responders).
* **`edges.py`**: Conditional logic and routing paths (The "Decision Maker").
* **`graph.py`**: The compiled Workflow/DAG (Directed Acyclic Graph).



---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/sumanthml/Langraph_projects.git](https://github.com/sumanthml/Langraph_projects.git)
   cd Langraph_projects
