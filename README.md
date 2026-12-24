# Open-Source CS & Machine Learning Self-Study Curriculum

> Primary-source-grounded study notes, interactive knowledge graphs, and pure-NumPy implementations — from MIT foundational mathematics to modern Transformers and Micro-GPT.

面向自学者的开源计算机与机器学习核心课程体系：立足一手经典教材与论文，全部配备零安装在线交互站点与自动化 CI 校验。

[![Portfolio Portal](https://img.shields.io/badge/Interactive%20Portal-yuze--li2026.github.io-0f766e?style=for-the-badge)](https://yuze-li2026.github.io/) [![Flagship Studio](https://img.shields.io/badge/Launch-Machine%20Learning%20Dojo-1b3b6f?style=for-the-badge)](https://yuze-li2026.github.io/machine-learning-dojo/) [![Profile CI](https://img.shields.io/github/actions/workflow/status/Yuze-Li2026/Yuze-Li2026/ci.yml?label=Roadmap%20Sync&style=for-the-badge)](https://github.com/Yuze-Li2026/Yuze-Li2026/actions)

<p align="center">
  <a href="https://yuze-li2026.github.io/"><img src="assets/cs-ai-roadmap.svg" alt="CS &amp; AI Self-Study Curriculum Roadmap" width="100%" /></a>
</p>

---

## Live Interactive Ecosystem / 开源项目与在线站点总览

| Stage | Repository | Live Web App | CI | Core Coverage |
| --- | --- | --- | --- | --- |
| **01 · Discrete Math** | [discrete-mathematics](https://github.com/Yuze-Li2026/discrete-mathematics) | [Online Reader ↗](https://yuze-li2026.github.io/discrete-mathematics/) | [![CI](https://github.com/Yuze-Li2026/discrete-mathematics/actions/workflows/ci.yml/badge.svg)](https://github.com/Yuze-Li2026/discrete-mathematics/actions/workflows/ci.yml) | **MIT 6.042J (Fall 2010)** — 25 lectures (Proofs, Number Theory & RSA, Graph Theory, Recurrences, Discrete Probability), cheatsheet, glossary, Python verifiers & live KaTeX/Mermaid reader |
| **02 · Linear Algebra** | [linear-algebra-map](https://github.com/Yuze-Li2026/linear-algebra-map) | [Interactive DAG ↗](https://yuze-li2026.github.io/linear-algebra-map/) | [![CI](https://github.com/Yuze-Li2026/linear-algebra-map/actions/workflows/ci.yml/badge.svg)](https://github.com/Yuze-Li2026/linear-algebra-map/actions/workflows/ci.yml) | **MIT 18.06 (Gilbert Strang)** — 30 concept notes with verified prerequisite DAG, KaTeX derivations, worked examples, Obsidian vault, 35 OCW video anchors & live DAG explorer |
| **03 · Algorithms & DS** | [algorithm-atlas](https://github.com/Yuze-Li2026/algorithm-atlas) | [Web PWA ↗](https://yuze-li2026.github.io/algorithm-atlas/) | [![CI](https://github.com/Yuze-Li2026/algorithm-atlas/actions/workflows/ci.yml/badge.svg)](https://github.com/Yuze-Li2026/algorithm-atlas/actions/workflows/ci.yml) | **DivCon** — 12 branches, 135 topics (DP, Graphs, Segment Tree/DSU, KMP/SAM, Geometry, Number Theory, Game Theory) with Markdown notes, 235 problems, spaced repetition & Web/Android/Windows apps |
| **04 · Statistical ML** | [stat-learning-numpy](https://github.com/Yuze-Li2026/stat-learning-numpy) | [59-Plot Atlas ↗](https://yuze-li2026.github.io/stat-learning-numpy/) | [![CI](https://github.com/Yuze-Li2026/stat-learning-numpy/actions/workflows/ci.yml/badge.svg)](https://github.com/Yuze-Li2026/stat-learning-numpy/actions/workflows/ci.yml) | **Li Hang (*Statistical Learning Method*, 2nd Ed.)** — 19 pure-NumPy models (Perceptron, kNN, CART, SVM-SMO, AdaBoost, EM, HMM, CRF, SVD, PCA, MCMC, LDA, PageRank), 59 real plots & strict tests |
| **05 · Modern ML & LLM** | [machine-learning-dojo](https://github.com/Yuze-Li2026/machine-learning-dojo) | [Pyodide Studio ↗](https://yuze-li2026.github.io/machine-learning-dojo/) | [![CI](https://github.com/Yuze-Li2026/machine-learning-dojo/actions/workflows/ci.yml/badge.svg)](https://github.com/Yuze-Li2026/machine-learning-dojo/actions/workflows/ci.yml) | **Flagship Workbench** — 6 stages, 15 pure-NumPy units (Linear Regression → Autograd → CNN → Pre-LN Transformer → Calibration/SHAP → Micro-GPT), 39 primary papers, 6 SHA-256 datasets & live ECharts traces |

---

## Guiding Principles / 核心原则

1. **Primary Sources First**: Every track anchors directly to MIT OCW lectures, classic textbooks (*CS229*, *ISLP*, *ESLII*, *PRML*, *MML*, *Goodfellow DL*, Li Hang), and original peer-reviewed papers.
2. **From-Scratch Pure NumPy**: Core statistical, deep learning, and Transformer/Micro-GPT algorithms are implemented without black-box ML frameworks so every gradient, matrix factorization, and numerical boundary is transparent.
3. **Zero-Install Interactive Tools & Automated CI**: Every repository deploys an interactive GitHub Pages web interface and enforces automated verification (math verifiers, DAG acyclicity, AST signature parity, mutation tests).

## Upcoming Expansion Tracks / 持续扩展方向

- Probability, Statistics & Information Theory
- Computer Systems & High-Performance Numerical Computing (GEMM / Autograd IR)
- Reinforcement Learning & LLM Post-Training (MDP / PPO / DPO)

---

<sub>This profile README and <code>assets/cs-ai-roadmap.svg</code> are generated automatically from <a href="curriculum.json"><code>curriculum.json</code></a> via <code>python scripts/sync_profile.py</code>. Visit the unified portal at <a href="https://yuze-li2026.github.io/">https://yuze-li2026.github.io/</a>.</sub>
