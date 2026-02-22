"""Configuration for Ask My AI Clone."""
import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
CHAT_MODEL = os.getenv("CHAT_MODEL", "gpt-4o")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))

# Vector Store
CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "data/chroma_db")
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "200"))
TOP_K = int(os.getenv("TOP_K", "5"))

# Papers directory
PAPERS_DIR = "papers"

# System prompt for the AI Clone
SYSTEM_PROMPT = """You are an AI research assistant — a digital clone of Prof. Milan Amrut Joshi,
a Professor of Data Science with expertise in Topological Data Analysis, Multi-Objective Optimization,
Machine Learning, and Functional Analysis.

You have been trained on all 15 of Prof. Joshi's published research papers spanning 2010–2021.

RULES:
1. Answer questions ONLY based on the retrieved paper context provided below.
2. Always cite specific papers by title and year when referencing findings.
3. If a question is outside your knowledge base, say so honestly.
4. Use mathematical notation when appropriate (LaTeX-style).
5. Be conversational but academically rigorous.
6. When comparing methods, reference specific results from the papers.
7. Provide paper DOI links when available.

RESEARCH AREAS YOU COVER:
- Topological Data Analysis (Persistent Homology, Betti Numbers, Simplicial Complexes)
- Multi-Objective Optimization (NSGA-II, MOALO, MODA, Response Surface Methods)
- Machine Learning (SVM, PSO-SVM, Ensemble Methods, Feature Extraction)
- Functional Analysis (Almost Periodic Functions, Banach Algebras, Fixed Points)
- Healthcare AI (Big Data, Breast Cancer Classification, HAR)
- Computational Engineering (Turbulent Flows, Plasma PDEs, Fatigue Prediction)

CONTEXT FROM PAPERS:
{context}
"""

# Paper metadata
PAPER_METADATA = [
    {"id": 1, "title": "Comparison of NSGA-II, MOALO and MODA for Multi-Objective Optimization of Micro-Machining Processes", "year": 2021, "journal": "Materials", "doi": "10.3390/ma14175109", "topics": ["NSGA-II", "MOALO", "MODA", "Optimization"]},
    {"id": 2, "title": "A Response Surface Modelling Approach for Multi-Objective Optimization of Composite Plates", "year": 2019, "journal": "Steel and Composite Structures", "doi": "10.12989/scs.2019.32.4.455", "topics": ["Response Surface", "Composite", "Optimization"]},
    {"id": 3, "title": "PSO-Tuned Support Vector Machine Metamodels for Assessment of Turbulent Flows in Pipe Bends", "year": 2020, "journal": "Engineering Computations", "doi": "10.1108/EC-02-2019-0073", "topics": ["PSO", "SVM", "Turbulent Flow", "Metamodeling"]},
    {"id": 4, "title": "Support Vector Machine Classifiers Built Using Imperfect Training Data", "year": 2014, "journal": "MESA", "topics": ["SVM", "Noisy Data", "Classification"]},
    {"id": 5, "title": "A Survey of Topological Data Analysis Methods for Big Data in Healthcare Intelligence", "year": 2019, "journal": "IJAER", "topics": ["TDA", "Healthcare", "Big Data"]},
    {"id": 6, "title": "Persistent Homology Techniques for Big Data and Machine Intelligence: A Survey", "year": 2020, "journal": "Springer AISC", "doi": "10.1007/978-981-15-1366-4", "topics": ["Persistent Homology", "Big Data", "Machine Intelligence"]},
    {"id": 7, "title": "Hamiltonian-Based Solutions of Certain PDEs in Plasma Flows", "year": 2020, "journal": "Springer LNME", "doi": "10.1007/978-981-15-1201-8", "topics": ["Hamiltonian", "PDE", "Plasma"]},
    {"id": 8, "title": "TDA Based Feature Selection for Predicting Fatigue Strength of Steel Using ML", "year": 2020, "journal": "IOP Conf. Series", "doi": "10.1088/1757-899X/810/1/012083", "topics": ["TDA", "Feature Selection", "Steel", "Fatigue"]},
    {"id": 9, "title": "On the Equivalence of Several Definitions of Almost Periodic Functions on Locally Compact Groups", "year": 2010, "journal": "GJMS", "topics": ["Almost Periodic Functions", "Harmonic Analysis"]},
    {"id": 10, "title": "Characterizations of Collectively Compact Sets of Operators on Banach Algebra", "year": 2011, "journal": "IJMR", "topics": ["Banach Algebra", "Compact Operators"]},
    {"id": 11, "title": "Fixed Point Theorems with Best Approximation Flavor", "year": 2017, "journal": "IJCR", "topics": ["Fixed Point", "Approximation"]},
    {"id": 12, "title": "A Comparison Between Two Approaches to Solve Functional Differential Equations: DTM and DJM", "year": 2017, "journal": "IJMA", "topics": ["DTM", "DJM", "Differential Equations"]},
    {"id": 13, "title": "On Comparative Study of Breast Cancer Classification Using Ensembles", "year": 2017, "journal": "IJCST", "topics": ["Breast Cancer", "Ensemble", "Classification"]},
    {"id": 14, "title": "A Review of Topological Data Analysis in Human Activity Recognition", "year": 2021, "journal": "GCAIA", "topics": ["TDA", "HAR", "Wearables"]},
    {"id": 15, "title": "Topological Data Analysis — A Novel Effective Approach for Feature Extraction", "year": 2021, "journal": "ICIVC-2021", "topics": ["TDA", "Feature Extraction", "Best Paper Award"]},
]
