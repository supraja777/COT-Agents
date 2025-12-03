# 🧠 Chain-of-Thought (CoT) Agent

A minimal LangGraph implementation that enables an LLM to **think step-by-step** before answering.
This agent takes a user question, applies structured reasoning, and produces a final answer with transparent internal thought.

---

## 🚀 Overview

This agent follows a simple one-node workflow:

1. **User asks a question**
2. **LLM generates step-by-step reasoning (CoT)**
3. **LLM produces the final answer**

Chain-of-thought improves correctness and interpretability, especially for math, logic, and multi-step problems.

---

## 🔁 Flow Diagram (Mermaid)

```mermaid
flowchart TD
    A[User Input] --> B[Reason Node<br/>Generate CoT Explanation]
    B --> C[Final Answer]
```

This graph contains a single node (`reason`) that produces structured reasoning every time it’s invoked.

---

## 🧩 Pattern Description

* **State:** Stores conversation messages
* **Reason Node:**

  * Receives the user question
  * Adds a system instruction (“Think step by step”)
  * Produces **CoT reasoning + final answer**
* **Graph:**

  * A single node connected directly to `END`

This simple design makes it the foundation for more advanced agents like ReAct, Reflection, and Self-Improving agents.

---

## 🎯 When to Use

Use this CoT agent when your tasks require:

* Multi-step reasoning
* Math or logical problem-solving
* More interpretability
* Better answer accuracy



