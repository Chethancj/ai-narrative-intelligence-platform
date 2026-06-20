# 🧠 AI Narrative Intelligence Platform

A multi-agent AI system that investigates topics, gathers evidence from external sources, evaluates source credibility, analyzes competing narratives, and generates executive intelligence reports.

Built using **LangGraph**, **Groq**, **Tavily**, **Streamlit**, and **Plotly**.

---

## Overview

The AI Narrative Intelligence Platform is designed to emulate an intelligence-analysis workflow.

Given a topic or claim, the system:

1. Retrieves evidence from multiple sources
2. Summarizes supporting and opposing viewpoints
3. Scores source credibility
4. Identifies dominant and counter narratives
5. Generates an executive intelligence briefing
6. Visualizes credibility analysis through an interactive dashboard

Example query:

```text
Will AI replace software engineers?
```

Output:

* Executive Summary
* Key Findings
* Source Credibility Analysis
* Narrative Assessment
* Risks and Uncertainties
* Confidence Score

---

## Architecture

```text
User Query
    ↓
Research Agent
    ↓
Evidence Agent
    ↓
Credibility Agent
    ↓
Narrative Agent
    ↓
Report Agent
    ↓
Executive Intelligence Report
```

### Agent Responsibilities

#### Research Agent

* Searches external sources using Tavily
* Retrieves relevant articles and information

#### Evidence Agent

* Extracts key supporting arguments
* Extracts opposing arguments
* Identifies facts and uncertainties

#### Credibility Agent

* Evaluates source reliability
* Assigns credibility scores

#### Narrative Agent

* Identifies dominant narratives
* Detects counter narratives
* Analyzes public sentiment and themes

#### Report Agent

* Generates executive intelligence briefings
* Produces confidence assessments

---

## Features

* Multi-agent architecture using LangGraph
* External evidence retrieval with Tavily
* Narrative intelligence analysis
* Source credibility scoring
* Executive report generation
* Interactive Streamlit dashboard
* Plotly visualizations
* Downloadable intelligence reports

---

## Technology Stack

### AI & Agent Frameworks

* LangGraph
* LangChain
* Groq (Llama 3.3 70B)

### Data Retrieval

* Tavily Search API

### Frontend

* Streamlit

### Visualization

* Plotly
* Pandas

### Language

* Python

---

## Project Structure

```text
ai-narrative-intelligence/

├── agents/
│   ├── researcher.py
│   ├── evidence.py
│   ├── credibility.py
│   ├── narrative.py
│   └── report.py
│
├── services/
│   ├── search.py
│   ├── scorer.py
│   └── llm.py
│
├── dashboard/
│   └── charts.py
│
├── outputs/
│
├── graph.py
├── state.py
├── streamlit_app.py
└── requirements.txt
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-narrative-intelligence-platform.git

cd ai-narrative-intelligence-platform
```

### Create Virtual Environment

```bash
python -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here
```

### Run Application

```bash
streamlit run streamlit_app.py
```

---

## Sample Use Cases

### Technology Analysis

```text
Will AI replace software engineers?
```

### Market Intelligence

```text
Future of electric vehicles
```

### Economic Research

```text
Will interest rates decrease in 2026?
```

### Emerging Trends

```text
Impact of AI on healthcare
```

---

## Future Improvements

* Sentiment analysis scoring
* Source categorization
* Confidence calibration
* PDF export
* Historical narrative tracking
* Knowledge graph visualization
* Multi-topic comparison
* Human-in-the-loop review workflows

---

## Resume Highlights

* Built a multi-agent AI system using LangGraph
* Implemented evidence retrieval and credibility scoring pipelines
* Designed narrative analysis workflows using LLMs
* Developed an interactive intelligence dashboard with Streamlit and Plotly
* Integrated external search and retrieval services for real-time analysis

---

## Disclaimer

This project is intended for research and educational purposes. Credibility scores and narrative assessments are generated algorithmically and should not be treated as definitive judgments.

## Screenshots

### Dashboard

![Dashboard](docs/dashboard.png)

### Source Credibility Analysis

![Credibility](docs/credibility-chart.png)

### Executive Intelligence Report

![Report](docs/intelligence-report.png)
