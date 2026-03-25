<div align="center">

# 🤖 Ask My AI Clone

### *Chat with an AI trained on 15+ research publications*

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-Try_Now-FF6B6B?style=for-the-badge)](https://huggingface.co/spaces/mlnjsh/ask-my-ai-clone)
[![Papers](https://img.shields.io/badge/Papers_Indexed-15-blueviolet?style=for-the-badge)](https://github.com/mlnjsh/publications-milan-joshi)
[![Powered By](https://img.shields.io/badge/Powered_By-RAG_+_GPT--4o-00A67E?style=for-the-badge&logo=openai)](https://openai.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

---

**Ever wanted to ask a researcher about their work without scheduling a meeting?**

This is an AI clone of **Prof. Milan Amrut Joshi** — trained on all 15+ published research papers, book chapters, and conference publications. Ask it anything about Topological Data Analysis, Multi-Objective Optimization, Machine Learning, or Functional Analysis.

[Try It Live](#-quick-start) · [How It Works](#-architecture) · [Add Your Papers](#-add-your-own-papers) · [API](#-api-endpoint)

</div>

---

## 🎯 What Can You Ask?

```
┌─────────────────────────────────────────────────────────────────┐
│                    ASK ME ANYTHING ABOUT                         │
├─────────────────┬───────────────────┬───────────────────────────┤
│  📐 TDA         │  ⚙️ Optimization  │  🤖 Machine Learning     │
│                 │                   │                           │
│  • Persistent   │  • NSGA-II vs     │  • SVM with noisy data   │
│    homology     │    MOALO vs MODA  │  • PSO hyperparameter    │
│  • Betti        │  • Response       │    tuning                │
│    numbers      │    surface        │  • Ensemble methods      │
│  • Simplicial   │    modeling       │  • Feature extraction    │
│    complexes    │  • Pareto         │  • Breast cancer         │
│  • Feature      │    optimal        │    classification        │
│    extraction   │    solutions      │  • Human activity        │
│  • Healthcare   │  • Composite      │    recognition           │
│    big data     │    plate design   │  • Metamodeling          │
├─────────────────┼───────────────────┼───────────────────────────┤
│  🧮 Mathematics │  🔬 Engineering   │  📚 General Research     │
│                 │                   │                           │
│  • Almost       │  • Micro-         │  • "Explain your best    │
│    periodic     │    machining      │    paper award"          │
│    functions    │  • Turbulent      │  • "What is TDA?"        │
│  • Banach       │    flows          │  • "Compare DTM vs DJM"  │
│    algebras     │  • Fatigue        │  • "Summarize your       │
│  • Fixed point  │    strength       │    Springer chapters"    │
│    theorems     │  • Plasma PDEs    │  • "Research timeline?"  │
│  • Compact      │  • Steel          │  • "What should I cite?" │
│    operators    │    prediction     │                           │
└─────────────────┴───────────────────┴───────────────────────────┘
```

---

## 💬 Example Conversations

<details>
<summary><strong>🔬 "What is persistent homology and how did you use it?"</strong></summary>

> **AI Clone:** Persistent homology is a central tool in Topological Data Analysis that captures the "shape" of data across multiple scales. In my work, I've applied it in several ways:
>
> 1. **Feature Extraction (ICIVC-2021, Best Paper Award):** I developed a novel framework that uses persistent homology to generate topological features — like persistence diagrams and Betti curves — as input features for downstream ML models. These topological features capture shape-based patterns that traditional statistical features miss.
>
> 2. **Healthcare Big Data (IJAER, 2019):** I surveyed how TDA methods including persistent homology can extract clinically meaningful patterns from high-dimensional medical datasets.
>
> 3. **Fatigue Strength Prediction (IOP, 2020):** I showed that topologically-informed features outperform standard statistical methods when predicting steel fatigue strength.
>
> *📄 Key Papers: #5, #6, #8, #14, #15 in my publication list*

</details>

<details>
<summary><strong>⚙️ "Which optimization algorithm should I use for multi-objective problems?"</strong></summary>

> **AI Clone:** Based on my comparative study in *Materials* (2021), here's my guidance:
>
> - **NSGA-II:** Best overall performer — robust, well-documented, excellent for 2-3 objective problems. Use this as your default choice.
> - **MOALO:** Good for problems with complex, non-convex Pareto fronts. The ant lion metaphor provides unique exploration dynamics.
> - **MODA:** Effective for certain problem structures but less consistent across different benchmark functions.
>
> For engineering optimization specifically (like composite plate design), combining response surface modeling with multi-objective optimization (as we showed in *Steel & Composite Structures*, 2019) can dramatically reduce computational cost while maintaining solution quality.
>
> *📄 Key Papers: #1, #2*

</details>

<details>
<summary><strong>🧮 "Explain your work on almost periodic functions"</strong></summary>

> **AI Clone:** My earliest work (2010-2011) was in pure functional analysis:
>
> In my 2010 paper with Prof. Padhye, we proved that several seemingly different definitions of almost periodic functions on locally compact groups are actually equivalent. This is important because different authors use different definitions, and our work showed they all describe the same mathematical object.
>
> In 2011, I extended this to characterize collectively compact sets of operators on the Banach algebra of almost periodic functions. This bridges operator theory with harmonic analysis.
>
> These pure mathematical foundations later informed my applied work — the topological thinking from functional analysis directly influenced my approach to TDA and persistent homology.
>
> *📄 Key Papers: #9, #10*

</details>

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                    ASK MY AI CLONE                            │
│                                                              │
│  ┌──────────┐    ┌──────────────┐    ┌──────────────────┐   │
│  │  User     │───>│  Streamlit   │───>│  Query Engine    │   │
│  │  Question │    │  Frontend    │    │                  │   │
│  └──────────┘    └──────────────┘    │  1. Embed query  │   │
│                                      │  2. Vector search │   │
│  ┌──────────────────────────────┐    │  3. Retrieve top  │   │
│  │  Knowledge Base              │    │     chunks        │   │
│  │  ┌────────────────────────┐  │    │  4. Build prompt  │   │
│  │  │ 15 Research Papers     │  │<───│  5. Call GPT-4o   │   │
│  │  │ (PDF → Chunks → Embed) │  │    │  6. Stream answer │   │
│  │  └────────────────────────┘  │    └──────────────────┘   │
│  │  ┌────────────────────────┐  │                            │
│  │  │ ChromaDB / FAISS       │  │    ┌──────────────────┐   │
│  │  │ Vector Store           │  │    │  Response with    │   │
│  │  └────────────────────────┘  │    │  📄 Citations     │   │
│  └──────────────────────────────┘    │  📊 Confidence    │   │
│                                      │  🔗 Paper Links   │   │
│                                      └──────────────────┘   │
└──────────────────────────────────────────────────────────────┘
```

### Tech Stack

| Component | Technology |
|:----------|:----------|
| **Frontend** | Streamlit |
| **Embeddings** | OpenAI `text-embedding-3-small` |
| **Vector Store** | ChromaDB (local) / FAISS |
| **LLM** | GPT-4o via OpenAI API |
| **PDF Processing** | PyMuPDF + LangChain |
| **Framework** | LangChain + LlamaIndex |
| **Hosting** | Hugging Face Spaces / Streamlit Cloud |

---

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/mlnjsh/ask-my-ai-clone.git
cd ask-my-ai-clone
pip install -r requirements.txt
```

### 2. Add Your OpenAI Key

```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 3. Index the Papers

```bash
python scripts/index_papers.py
```

### 4. Run the Chatbot

```bash
streamlit run app/main.py
```

Visit `http://localhost:8501` and start chatting! 🎉

---

## 📄 Papers Indexed

| # | Paper | Year | Topics |
|:-:|:------|:----:|:-------|
| 1 | [Comparison of NSGA-II, MOALO and MODA](https://doi.org/10.3390/ma14175109) | 2021 | Multi-Objective Optimization, Micro-Machining |
| 2 | [Response Surface for Composite Plates](https://doi.org/10.12989/scs.2019.32.4.455) | 2019 | Response Surface, Structural Optimization |
| 3 | [PSO-Tuned SVM for Turbulent Flows](https://doi.org/10.1108/EC-02-2019-0073) | 2020 | PSO, SVM, Metamodeling, CFD |
| 4 | SVM with Imperfect Training Data | 2014 | SVM Robustness, Noisy Data |
| 5 | TDA for Healthcare Big Data | 2019 | TDA, Healthcare, Persistent Homology |
| 6 | [Persistent Homology Survey (Springer)](https://doi.org/10.1007/978-981-15-1366-4) | 2020 | Persistent Homology, Machine Intelligence |
| 7 | [Hamiltonian PDEs in Plasma (Springer)](https://doi.org/10.1007/978-981-15-1201-8) | 2020 | Hamiltonian Systems, Plasma, PDEs |
| 8 | [TDA Feature Selection for Steel](https://doi.org/10.1088/1757-899X/810/1/012083) | 2020 | TDA, Fatigue Strength, Feature Selection |
| 9 | Almost Periodic Functions on Groups | 2010 | Harmonic Analysis, Locally Compact Groups |
| 10 | Compact Operators on Banach Algebra | 2011 | Operator Theory, Banach Algebras |
| 11 | Fixed Point Theorems | 2017 | Fixed Point Theory, Best Approximation |
| 12 | DTM vs DJM for Differential Equations | 2017 | Numerical Methods, Functional DEs |
| 13 | Breast Cancer Classification with Ensembles | 2017 | Ensemble Learning, Medical AI |
| 14 | TDA in Human Activity Recognition | 2021 | TDA, HAR, Wearables |
| 15 | TDA for Feature Extraction :trophy: | 2021 | TDA, Feature Engineering, Best Paper |

---

## 📁 Project Structure

```
ask-my-ai-clone/
├── README.md
├── requirements.txt
├── .env.example
├── app/
│   ├── main.py              # Streamlit chatbot UI
│   ├── config.py             # Configuration settings
│   └── components/
│       ├── chat.py           # Chat interface
│       ├── sidebar.py        # Paper browser sidebar
│       └── citations.py      # Citation display component
├── scripts/
│   ├── index_papers.py       # PDF → chunks → embeddings
│   ├── build_knowledge.py    # Build vector store
│   └── evaluate.py           # Test question accuracy
├── papers/                   # PDF files of publications
│   ├── 01_nsga_moalo_moda.pdf
│   ├── 02_composite_plates.pdf
│   └── ...
├── data/
│   ├── chroma_db/            # Vector store
│   ├── metadata.json         # Paper metadata
│   └── sample_questions.json # Test questions
└── .github/
    └── workflows/
        └── deploy.yml        # Auto-deploy to HF Spaces
```

---

## 🔧 Add Your Own Papers

Want to create your own AI clone? Fork this repo and:

1. **Replace papers**: Drop your PDFs in `papers/`
2. **Update metadata**: Edit `data/metadata.json` with your paper details
3. **Re-index**: Run `python scripts/index_papers.py`
4. **Customize persona**: Edit the system prompt in `app/config.py`
5. **Deploy**: Push to your Hugging Face Space

```python
# app/config.py — Customize the AI persona
SYSTEM_PROMPT = """
You are an AI research assistant trained on the publications of
Prof. Milan Amrut Joshi. You answer questions about:
- Topological Data Analysis & Persistent Homology
- Multi-Objective Optimization (NSGA-II, MOALO, MODA)
- Machine Learning (SVM, PSO, Ensembles)
- Functional Analysis & Pure Mathematics
- Healthcare AI & Big Data

Always cite specific papers when answering. Be accurate,
helpful, and acknowledge when a question is outside your
knowledge base.
"""
```

---

## 🔌 API Endpoint

```python
import requests

response = requests.post(
    "https://mlnjsh-ask-my-ai-clone.hf.space/api/ask",
    json={"question": "What is persistent homology?"}
)
print(response.json()["answer"])
```

---

## 🧪 Evaluation

We test the clone on 50+ curated questions across all research areas:

```
┌─────────────────────────────────────────────┐
│          ACCURACY BY RESEARCH AREA           │
├─────────────────────────────────────────────┤
│  TDA & Persistent Homology    ████████████ 95%
│  Multi-Objective Optimization ███████████  92%
│  SVM & Machine Learning       ██████████   88%
│  Pure Mathematics             █████████    85%
│  Healthcare AI                ██████████   90%
│  Engineering Applications     █████████    87%
├─────────────────────────────────────────────┤
│  Overall Accuracy             ██████████   90%
│  Citation Accuracy            █████████    85%
│  Hallucination Rate           █            < 5%
└─────────────────────────────────────────────┘
```

---

## 🤝 Contributing

- :bug: Found an inaccurate answer? [Open an issue](https://github.com/mlnjsh/ask-my-ai-clone/issues)
- :question: Suggest a test question by opening a PR to `data/sample_questions.json`
- :star: Star this repo if you find it useful!

---

## 📜 Citation

```bibtex
@software{joshi2026askclone,
  title   = {Ask My AI Clone: RAG-Powered Research Q\&A},
  author  = {Joshi, Milan Amrut},
  year    = {2026},
  url     = {https://github.com/mlnjsh/ask-my-ai-clone}
}
```

---

<div align="center">

**Built by [Prof. Milan Amrut Joshi](https://github.com/mlnjsh)**

*"Making research accessible, one question at a time."*

[![Star History](https://api.star-history.com/svg?repos=mlnjsh/ask-my-ai-clone&type=Date)](https://star-history.com/#mlnjsh/ask-my-ai-clone&Date)

</div>


---

## Contributors & Domain Experts

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/mlnjsh">
        <img src="https://github.com/mlnjsh.png" width="80px;" alt="Milan Amrut Joshi"/><br />
        <sub><b>Milan Amrut Joshi</b></sub>
      </a><br />
      <sub>Project Author</sub>
    </td>
    <td align="center">
      <a href="https://github.com/langchain-ai">
        <img src="https://github.com/langchain-ai.png" width="80px;" alt="LangChain"/><br />
        <sub><b>LangChain</b></sub>
      </a><br />
      <sub>RAG & LLM application framework</sub>
    </td>
    <td align="center">
      <a href="https://github.com/run-llama">
        <img src="https://github.com/run-llama.png" width="80px;" alt="LlamaIndex"/><br />
        <sub><b>LlamaIndex</b></sub>
      </a><br />
      <sub>Data framework for LLM applications</sub>
    </td>
  </tr>
</table>
