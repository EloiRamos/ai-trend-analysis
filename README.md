# 🚀 AI Trend Analysis with CrewAI

> **Powerful AI-powered research assistant that generates comprehensive trend analysis reports using multi-agent orchestration**

<div align="center">
  <img src="./banner.png" alt="AI Trend Analysis with Nebius AI" width="100%"/>

  **Powered by Nebius AI**
</div>

---

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![CrewAI](https://img.shields.io/badge/CrewAI-Latest-orange.svg)](https://github.com/joaomdmoura/crewAI)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

<p align="center">
  <img src="https://img.shields.io/badge/AI-Powered-success" alt="AI Powered">
  <img src="https://img.shields.io/badge/Status-Production%20Ready-brightgreen" alt="Production Ready">
  <img src="https://img.shields.io/badge/Reports-Markdown-blue" alt="Markdown Reports">
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Demo](#-demo)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Output Format](#-output-format)
- [Architecture](#-architecture)
- [Examples](#-examples)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

**AI Trend Analysis** is an intelligent research automation tool built on CrewAI’s multi-agent framework. It autonomously generates comprehensive, academically-sourced analysis reports on any AI-related topic.

Powered by the Nebius AI model, it delivers deep insights into emerging technology trends with minimal input.
Simply provide a query — and let the AI researcher handle the heavy lifting.

### What It Does

- 🔍 **Researches** academic sources, papers, and industry reports
- 📊 **Analyzes** current trends and technological foundations
- 🔬 **Identifies** R&D focus areas and integration opportunities
- 📈 **Predicts** market trends and adoption timelines
- 📄 **Generates** professional markdown reports with citations

### Perfect For

- **Researchers** exploring emerging AI technologies
- **Product Managers** tracking market trends
- **Engineers** identifying new technical directions
- **Executives** making strategic technology decisions
- **Students** conducting literature reviews

---

## ✨ Features

### 🤖 **Intelligent AI Agent**
- Powered by advanced LLM (Qwen3-235B-A22B-Thinking-2507)
- Context-aware research with academic rigor
- Structured output with consistent formatting

### 📚 **Comprehensive Analysis**
- **8-12 Academic Sources** - arXiv papers, DOIs, research journals
- **5-Paragraph Essay** - Introduction, trends, technologies, challenges, conclusion
- **R&D Recommendations** - 5 research domains + 4 integration opportunities
- **Market Predictions** - 3-phase timeline with impact assessments

### 💻 **Developer-Friendly**
- ✅ Terminal input (interactive or CLI arguments)
- ✅ Customizable output directories
- ✅ Verbose logging with error handling
- ✅ Production-ready code structure
- ✅ Environment-based configuration

### 📊 **Professional Output**
- Clean markdown reports with emojis
- Properly categorized sources
- Markdown tables for predictions
- Timestamped filenames

---

## 🎬 Demo

### Interactive Mode
```bash
$ python main.py

============================================================
   🚀 AI TREND ANALYSIS POWERED BY CREWAI
============================================================

🔍 Enter your research query: multimodal AI applications

📝 Your query: 'multimodal AI applications'
   Proceed with this query? (y/n) [y]: y

============================================================
🤖 AI RESEARCHER IS WORKING...
============================================================
Query: multimodal AI applications
Tasks: 4 sequential tasks
Output Directory: reports/
============================================================

✅ ANALYSIS COMPLETE!
📄 Report saved to: reports/ai_analysis_20250119_143022.md
```

### Command Line Mode
```bash
$ python main.py "edge AI deployment strategies" -v

📝 Using command-line query: 'edge AI deployment strategies'
🤖 AI RESEARCHER IS WORKING...
✅ ANALYSIS COMPLETE!
📄 Report saved to: reports/ai_analysis_20250119_143127.md
```

---

## 🛠️ Installation

### Prerequisites

- **Python 3.8+** ([Download](https://www.python.org/downloads/))
- **pip** package manager
- **API Key** for Nebius/Qwen model

### Step 1: Clone Repository

```bash
git clone https://github.com/EloiRamos/ai-trend-analysis.git
cd ai-trend-analysis
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Or install manually:**
```bash
pip install crewai python-dotenv
```

### Step 4: Configure Environment

Create a `.env` file in the project root:

```bash
# .env
NEBIUS_API_KEY=your_api_key_here
```

**Get your API key:**
- Visit [Nebius AI Platform](https://nebius.ai) (or your LLM provider)
- Create an account and generate an API key
- Copy the key to your `.env` file

---

## 🚀 Quick Start

### Run in Interactive Mode

```bash
python main.py
```

You'll be prompted to enter your research query interactively.

### Run with Direct Query

```bash
python main.py "impact of quantum computing on machine learning"
```

### View All Options

```bash
python main.py --help
```

---

## 📖 Usage

### Command Line Arguments

```bash
python main.py [QUERY] [OPTIONS]
```

| Argument           | Description                  | Default      | Example                     |
| ------------------ | ---------------------------- | ------------ | --------------------------- |
| `QUERY`            | Research query (optional)    | Prompts user | `"AI agents in healthcare"` |
| `-o, --output-dir` | Output directory for reports | `reports`    | `-o custom_reports`         |
| `-v, --verbose`    | Enable verbose output        | `False`      | `-v`                        |
| `-h, --help`       | Show help message            | -            | `-h`                        |

### Usage Examples

#### Example 1: Basic Query
```bash
python main.py "next major trend in artificial intelligence"
```

#### Example 2: Custom Output Directory
```bash
python main.py "AI agents in healthcare" -o research/healthcare
```

#### Example 3: Verbose Mode
```bash
python main.py "edge AI deployment" -v
```

#### Example 4: Interactive with Tips
```bash
python main.py
# Then follow the prompts with examples provided
```

#### Example 5: Multiple Analyses
```bash
# Run batch analysis
python main.py "quantum ML" -o reports/quantum
python main.py "federated learning" -o reports/federated
python main.py "neuromorphic computing" -o reports/neuromorphic
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following:

```bash
# Required
NEBIUS_API_KEY=your_api_key_here

# Optional (for future customization)
AI_MODEL=nebius/Qwen/Qwen3-235B-A22B-Thinking-2507
OUTPUT_DIR=reports
LOG_LEVEL=INFO
```

### Code Configuration

Modify these variables in `main.py` if needed:

```python
# LLM Configuration
model="nebius/Qwen/Qwen3-235B-A22B-Thinking-2507"
temperature=0.2  # Lower = more consistent

# Task Configuration
source_count="8-12"  # Number of academic sources
paragraph_count=5    # Essay structure
rd_domains=5         # R&D focus areas
tech_integrations=4  # Integration opportunities
prediction_phases=3  # Market timeline phases
```

---

## 📄 Output Format

### Report Structure

Generated reports follow this structure:

```
reports/
└── ai_analysis_20250119_143022.md  # Timestamped filename
```

### Report Contents

Each report includes:

#### 1. **Executive Summary**
- Query
- Analysis date
- Research agent details
- Status

#### 2. **Current AI Landscape Assessment**
- Introduction to current state
- Trend identification with justification
- Key enabling technologies
- Challenges and ethical considerations
- Future outlook and conclusion

#### 3. **Research & Development Focus Areas**
- **Priority Research Domains** (5 areas)
  - Specific, actionable research directions
- **Technology Integration Opportunities** (4 areas)
  - Practical integration strategies

#### 4. **Sources & References**
- **Academic Research & Technical Papers** (4-5 sources)
- **Industry Frameworks & Tools** (2-3 sources)
- **Model Architecture Research** (2-3 sources)
- **Real-World Applications & Case Studies** (2-3 sources)

Each source includes:
- Title and year
- URL (arXiv, DOI, or journal link)
- Relevance description

#### 5. **Market Predictions & Timeline**

| Timeline  | Prediction                  | Impact Level          |
| --------- | --------------------------- | --------------------- |
| 2025-2026 | Specific measurable outcome | High/Transformational |
| 2027-2028 | Specific measurable outcome | Transformational      |
| 2029-2030 | Specific measurable outcome | Paradigm-shifting     |

---

## 🏗️ Architecture

### System Overview

```
┌─────────────────────────────────────────────────┐
│           User Input (Terminal)                 │
│  Interactive Prompt / CLI Arguments             │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│         Query Validation & Processing           │
│  • Length check  • Format validation            │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│           CrewAI Orchestration                  │
│                                                 │
│  ┌───────────────────────────────────────┐     │
│  │   Senior Researcher Agent             │     │
│  │   (Qwen3-235B with specialized role)  │     │
│  └───────────────────────────────────────┘     │
│                    │                            │
│         Sequential Task Execution               │
│                    │                            │
│  ┌─────────────────▼──────────────────┐        │
│  │ Task 1: Source Research            │        │
│  │ → Find 8-12 academic sources       │        │
│  └─────────────────┬──────────────────┘        │
│                    │                            │
│  ┌─────────────────▼──────────────────┐        │
│  │ Task 2: Trend Analysis             │        │
│  │ → 5-paragraph comprehensive essay  │        │
│  └─────────────────┬──────────────────┘        │
│                    │                            │
│  ┌─────────────────▼──────────────────┐        │
│  │ Task 3: R&D Focus Areas            │        │
│  │ → 5 domains + 4 integrations       │        │
│  └─────────────────┬──────────────────┘        │
│                    │                            │
│  ┌─────────────────▼──────────────────┐        │
│  │ Task 4: Market Predictions         │        │
│  │ → 3-phase timeline with impacts    │        │
│  └─────────────────┬──────────────────┘        │
└────────────────────┼────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────┐
│         Result Extraction & Formatting          │
│  • Extract .raw from TaskOutput                 │
│  • Apply markdown template                      │
│  • Add metadata and timestamps                  │
└─────────────────┬───────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────┐
│         File System Output                      │
│  reports/ai_analysis_TIMESTAMP.md               │
│  ai_analysis.log (logging)                      │
└─────────────────────────────────────────────────┘
```

### Technology Stack

| Component         | Technology      | Purpose                           |
| ----------------- | --------------- | --------------------------------- |
| **Orchestration** | CrewAI          | Multi-agent workflow coordination |
| **LLM**           | Qwen3-235B-A22B | Advanced reasoning and research   |
| **Language**      | Python 3.8+     | Core application logic            |
| **Config**        | python-dotenv   | Environment variable management   |
| **Logging**       | Python logging  | Error tracking and debugging      |
| **Output**        | Markdown        | Human-readable reports            |

---

## 💡 Examples

### Example Queries

#### 1. Emerging Technologies
```bash
python main.py "neuromorphic computing future applications"
python main.py "quantum machine learning breakthroughs"
python main.py "edge AI optimization techniques"
```

#### 2. Industry-Specific
```bash
python main.py "AI agents in healthcare diagnostics 2025"
python main.py "financial AI risk management systems"
python main.py "autonomous systems in manufacturing"
```

#### 3. Technical Deep Dives
```bash
python main.py "transformer architecture evolution"
python main.py "federated learning privacy preservation"
python main.py "multi-modal AI model architectures"
```

#### 4. Market & Strategy
```bash
python main.py "enterprise AI adoption challenges"
python main.py "AI infrastructure scaling strategies"
python main.py "open source LLM ecosystem trends"
```

### Sample Output Preview

```markdown
# 🚀 AI Trend Analysis Report

## Executive Summary

**Query**: edge AI deployment strategies
**Analysis Date**: 2025-01-19
**Research Agent**: Senior Researcher (CrewAI)
**Status**: ✅ Successfully Completed

---

## 📊 Current AI Landscape Assessment

### Introduction
The deployment of artificial intelligence at the network edge 
represents a paradigm shift in how computational intelligence is 
delivered and consumed...

### Identified Trend
Edge AI deployment has emerged as a critical trend driven by three 
converging forces: the proliferation of IoT devices, advances in 
efficient model architectures, and growing data sovereignty concerns...

[... continued with 3 more sections ...]

---

## 🔬 Research & Development Focus Areas

**Priority Research Domains:**
- **On-Device Learning Optimization**: Developing techniques for 
  continuous model improvement on resource-constrained devices...
  
[... 4 more domains ...]

**Technology Integration Opportunities:**
- **Edge-Cloud Hybrid Architectures**: Seamless workload distribution
  between edge and cloud infrastructure...

[... 3 more opportunities ...]

---

## 📚 Sources & References

### Academic Research & Technical Papers
- **TinyML: Machine Learning with TensorFlow Lite on Arduino** (2023): 
  [https://arxiv.org/abs/2303.xxxxx] - Comprehensive guide to deploying
  ML models on microcontrollers...

[... 7-11 more sources ...]

---

## 📈 Market Predictions & Timeline

| Timeline  | Prediction                                                  | Impact Level      |
| --------- | ----------------------------------------------------------- | ----------------- |
| 2025-2026 | 40% of edge devices will have built-in AI accelerators      | High              |
| 2027-2028 | Edge AI market reaches $15B with 35% CAGR                   | Transformational  |
| 2029-2030 | Fully autonomous edge AI systems in critical infrastructure | Paradigm-shifting |

---

*Report generated: 2025-01-19 14:30:22*
```

---

## 🐛 Troubleshooting

### Common Issues

#### ❌ Error: "NEBIUS_API_KEY not found"

**Solution:**
```bash
# Create .env file
echo "NEBIUS_API_KEY=your_actual_key" > .env

# Verify it's loaded
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('NEBIUS_API_KEY'))"
```

#### ❌ Error: "No module named 'crewai'"

**Solution:**
```bash
# Install dependencies
pip install crewai python-dotenv

# Or use requirements.txt
pip install -r requirements.txt
```

#### ❌ Error: "Cannot import 'LLM' from 'crewai'"

**Solution:**
```bash
# Upgrade CrewAI to latest version
pip install --upgrade crewai

# Check version
pip show crewai
```

#### ❌ Error: Output format is inconsistent

**Solution:**
- Lower the `temperature` parameter (e.g., 0.1 instead of 0.2)
- Make queries more specific
- Check that API key has sufficient credits
- Review `ai_analysis.log` for LLM errors

#### ❌ Error: "Rate limit exceeded"

**Solution:**
```bash
# Wait and retry (exponential backoff is built-in)
# Or upgrade your API plan for higher rate limits
```

### Debug Mode

Enable verbose logging:

```bash
# Command line
python main.py "your query" -v

# Or modify logging level in code
logging.basicConfig(level=logging.DEBUG)
```

Check log file:
```bash
tail -f ai_analysis.log
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Bugs

1. Check existing [issues](https://github.com/EloiRamos/ai-trend-analysis/issues)
2. Create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (OS, Python version, etc.)

### Suggesting Features

1. Open an issue with tag `enhancement`
2. Describe the feature and use case
3. Provide examples if possible

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines
- Add docstrings to functions
- Include type hints where applicable
- Write descriptive commit messages

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2025 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🙏 Acknowledgments

- **[CrewAI](https://github.com/joaomdmoura/crewAI)** - Multi-agent orchestration framework
- **[Nebius AI](https://nebius.ai)** - LLM infrastructure
- **Qwen Team** - Advanced reasoning model
- **Open Source Community** - Inspiration and support

---

## 📞 Support

- 📧 Email: your.email@example.com
- 💬 Discord: [Join our community](https://discord.gg/yourserver)
- 🐦 Twitter: [@yourhandle](https://twitter.com/yourhandle)
- 📖 Documentation: [Read the docs](https://your-docs-site.com)

---

## 🗺️ Roadmap

### Version 2.0 (Planned)
- [ ] Support for multiple LLM providers (OpenAI, Anthropic, local models)
- [ ] Web interface with Flask/FastAPI
- [ ] PDF export with charts and visualizations
- [ ] Batch processing for multiple queries
- [ ] Source credibility scoring
- [ ] Integration with citation managers (Zotero, Mendeley)

### Version 2.1 (Future)
- [ ] Real-time collaborative reports
- [ ] Custom agent roles and personas
- [ ] API endpoint for programmatic access
- [ ] Docker containerization
- [ ] Multi-language support

---

## 📊 Project Stats

![GitHub stars](https://img.shields.io/github/stars/yourusername/ai-trend-analysis?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/ai-trend-analysis?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/yourusername/ai-trend-analysis?style=social)

---

<p align="center">
  Made with ❤️ by developers, for developers
</p>

<p align="center">
  <strong>Star ⭐ this repo if you find it helpful!</strong>
</p>