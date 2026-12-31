# A practical path to machine learning systems

A source-first, independent study guide connecting mathematical foundations, software systems, machine learning and AI engineering. The five linked learning repositories are **supplementary resources**, not replacements for established textbooks or university coursework. This guide is not an accredited curriculum, a qualification, or evidence that its maintainer has completed the work.

**中文说明：** 以权威教材、课程原始资料与官方实验为主线，学习仓库只提供辅助材料与迁移练习。先学原理，再独立推导、实现、测试和解释。路线中的任务是建议的验收目标，并不代表仓库已覆盖全部内容或学习者已经完成。现有知识笔记和站点仍需逐项验证。

## How to use the guide

For each stage, identify the prerequisites, read the specified primary material, then complete the official learning activities and an independent transfer task. Verify ordinary cases, boundaries and failure modes; explain assumptions, complexity and trade-offs without a worked solution. Keep mistakes and their corrections in a private learning log. Advance on evidence rather than time spent.

Two tracks converge: **mathematics → algorithms and statistical learning**; **programming → computer systems**. Learn both before deep-learning internals. If you already know a topic, use its exit gate as a diagnostic rather than repeating the entire course.

### Core tracks

| Stage | Read and practice at the source | Independent exit gate |
| --- | --- | --- |
| **0 · Programming and tooling** | [Harvard CS50P](https://cs50.harvard.edu/python/) (Python, exceptions, testing and files); [D2L Ch. 1](https://d2l.ai/chapter_preliminaries/index.html) (tensors and data). | Build a small data-reading CLI with repeatable tests and malformed-input handling. Explain data representation, and reproduce it in a clean environment. |
| **1a · Discrete mathematics** | [MIT 6.042J, Fall 2010](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) (logic, proofs, counting and graphs), the edition followed by the optional [repository](https://github.com/Yuze-Li2026/discrete-mathematics). [Spring 2015](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) offers an alternative official edition. | Write an induction proof and a graph argument; construct a counterexample when an assumption is removed. |
| **1b · Linear algebra** | [MIT 18.06](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) (vector spaces, projections, eigenvalues, SVD). Optional [repository](https://github.com/Yuze-Li2026/linear-algebra-map). | Solve rank-deficient least squares; compare residuals and coefficients, check an SVD reconstruction, and explain sensitivity to input perturbation. |
| **1c · Calculus and probability** | [MIT 18.02](https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/) (multivariate derivatives); [MIT 6.041](https://ocw.mit.edu/courses/6-041-probabilistic-systems-analysis-and-applied-probability-fall-2010/), [MIT 18.05](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/) (conditional probability, likelihood and inference); [D2L mathematics](https://d2l.ai/chapter_mathematics-for-deep-learning/index.html). | Derive a simple stated maximum-likelihood estimator, explain sampling uncertainty, and compare an analytic derivative with finite differences. |
| **2 · Algorithms** (0, 1a) | [MIT 6.006, Spring 2020](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) (data structures, graph search, dynamic programming). Optional [repository](https://github.com/Yuze-Li2026/algorithm-atlas). | Implement graph search, a heap and a dynamic program. State invariants and complexity under explicit assumptions; test against brute-force references and edge cases. |
| **3 · Statistical learning** (0, 1b, 1c) | [Stanford CS229](https://cs229.stanford.edu/) (regression, classification, unsupervised learning); [scikit-learn pitfalls](https://scikit-learn.org/stable/common_pitfalls) (evaluation leakage, preprocessing). Optional [repository](https://github.com/Yuze-Li2026/stat-learning-numpy). | Implement stable regression/classification and compare with a trusted reference; keep test data inaccessible during model selection; analyze error modes, regularization and uncertainty. |
| **4 · Computer systems** (0, 2; parallel to 3) | [CMU 15-213 course site](https://www.cs.cmu.edu/~213/) (C, machine code, memory, caches, concurrency; see also the [department course description](https://csd.cmu.edu/course/15213/m25)); selected [MIT 6.1810](https://ocw.mit.edu/courses/6-1810-operating-system-engineering-fall-2023/) (processes, OS internals and synchronization). | Demonstrate a locality effect with a small C experiment; build and check a synchronization example. Explain the memory layout, race condition and measurement limitations. |
| **5 · Deep learning practice** (3) | [D2L Basics](https://d2l.ai/chapter_basics/index.html) (Ch. 1–8, focus on MLPs and training); selected [Advanced](https://d2l.ai/chapter_advanced/index.html) (Ch. 9–11, optimization, attention and Transformers); [PyTorch tutorials](https://docs.pytorch.org/tutorials/). Optional [Dojo](https://github.com/Yuze-Li2026/machine-learning-dojo). | Train a small model with a justified baseline and held-out evaluation. Explain gradients and stability; reproduce the experiment from a clean environment. |

### ML systems tracks

| Stage | Read and practice at the source | Independent exit gate |
| --- | --- | --- |
| **6 · Framework internals** (3–5) | [MLSys Book, Vol. I](https://mlsysbook.ai/vol1/) Parts I–II (life cycle, data, neural computation, frameworks and training). Choose [TinyTorch](https://mlsysbook.ai/tinytorch/) modules 1–13, or [CMU 10-414/714](https://dlsyscourse.org/) Needle [assignments](https://dlsyscourse.org/assignments/) HW0–4 for a more systems-programming-intensive path. | Test an independently specified tensor/autodiff implementation against analytic and finite-difference gradients and a PyTorch reference; cover broadcasting, accumulation, shapes and numerical stability. Explain how it runs a training step. |
| **7 · Efficient ML and parallel computing** (2, 4, 6) | MLSys Book Vol. I Part III (compression, acceleration and benchmarking); TinyTorch modules 14–20 if following that route; [Stanford CS149, Fall 2025](https://gfxcourses.stanford.edu/cs149/fall25/) and [PyTorch benchmarking](https://docs.pytorch.org/tutorials/recipes/recipes/benchmark.html). | Compare an optimized reduction or matrix operation against a correct baseline; report numerical error, observed latency, throughput, memory and hardware. GPU results require an actual GPU; label CPU-only evidence separately. |
| **8 · Distributed ML** (4, 6, 7) | [MIT 6.5840](https://pdos.csail.mit.edu/6.5840/) (selected communication, consistency and reliability labs), [PyTorch distributed tutorials](https://docs.pytorch.org/tutorials/distributed.html), and [MLSys Book Vol. II](https://mlsysbook.ai/vol2/) Parts I–II (infrastructure, distributed computation and fault tolerance; preview). | Compare single-process and multi-process gradient synchronization at equal effective batch size; test checkpoint recovery and report observed communication overhead. Explain consistency, scaling and failure limitations. |
| **9 · Language model systems** (5–8) | [Stanford CS336, Spring 2025](https://cs336.stanford.edu/spring2025/) (official assignments on language modeling, optimization, data and evaluation; do not publish solutions). | Design and train a small Transformer on a licensed dataset with a stated budget. Report data provenance, held-out perplexity, memory and compute. Explain tokenization, causal masking and training bottlenecks. |
| **10 · Serving and operational ML** (7–9) | MLSys Book Vol. I Part IV (serving, operations and responsible engineering); optional Vol. II Parts III–IV (scale and governance, preview); original papers [FlashAttention](https://arxiv.org/abs/2205.14135) and [PagedAttention](https://arxiv.org/abs/2309.06180). | Measure a bounded baseline and one optimization under a reproducible workload; report correctness, throughput, latency percentiles, memory, queueing and failure cases. Explain the difference between results from a simulator, a local device and a production fleet. |

Scale the size of independent experiments to available compute. No particular commercial GPU is required to begin. Do not treat an educational workload or simulation as production-scale evidence.

## Source versions and scope

The following official source status was reviewed on **2026-12-31**. Links provide the upstream material; they do not imply that all upstream content or the supplementary local repositories have received independent technical review.

| Source | Selection and status |
| --- | --- |
| [Introduction to Machine Learning Systems](https://mlsysbook.ai/vol1/) | Vijay Janapa Reddi, MIT Press (2026), Vol. I v0.8.3 (2026-11-24). The single-machine systems spine covers data, model development, optimization and operational engineering. |
| [Scaling Machine Learning Systems](https://mlsysbook.ai/vol2/) | Vol. II v0.3.3, preview (2026-11-24). Optional advanced supplement, not a completed replacement for distributed-systems coursework. Other volumes remain in preparation. |
| [TinyTorch](https://mlsysbook.ai/tinytorch/) | A self-paced 20-module educational framework, currently in preview for a planned spring 2027 classroom release. Use its upstream workflow and tests; record the actual installed release rather than assuming a stable interface. |
| [Dive into Deep Learning](https://d2l.ai/) | The second edition homepage identifies version 2026.12.02. Basics, Advanced and mathematics are the selected learning material; Language Models and Image Models are in transition. Use CS336 for the primary language-model systems coursework. |
| [CMU Deep Learning Systems](https://dlsyscourse.org/) | Fall 2026 syllabus: systems programming, linear algebra, calculus/probability/proofs, Python and C++ and prior ML. HW0 checks prerequisites; use Needle as an alternative rather than rebuilding the same framework twice. |
| MIT, Stanford and Harvard courses | The editions named in the track tables identify course material. Follow the original course's rules and assignments privately where required. |

The [ML Systems Taxonomy](https://mlsysbook.ai/taxonomy/) can help locate specialized topics; its editors disclose incomplete independent human validation. It is an optional index, not a replacement for reading and technical verification.

## Independent transfer tasks

These suggested tasks connect theory with new situations. They are specifications and self-checks, not implemented labs supplied by this guide or personal projects claimed by the maintainer.

- **Data leakage:** create a synthetic balanced binary classification dataset and compare a valid baseline with a deliberately forbidden target proxy. Explain why an inflated score from leaked labels is invalid. Verify train/test disjointness, repeated splits, and a test that rejects leaked features.
- **Ill-conditioning:** solve a nearly rank-deficient linear system, perturb its right-hand side, and measure residual and coefficient error separately. Compare a numerically stable solver with a reference, and test degenerate inputs.
- **Broadcasted gradients:** derive the scalar gradient for a sum-of-squares loss with broadcasted bias, compare against finite differences over a stated step and tolerance, then extend to multiple axes and invalid shapes.
- **Request batching:** build a bounded, deterministic queue simulation with a stated service-cost model and synthetic arrivals. Compare per-request and batched policies; check no request is lost or counted twice, and report both service time and waiting latency. Label the result as simulated, not actual accelerator performance.

Do the implementation independently; retain your answer privately until any third-party assessment restrictions have been checked. Progress is demonstrated by verified work and an ability to explain it, not by the existence of these task descriptions.

## Reproducibility and editorial policy

Every experimental claim should be backed by a question, baseline, metric, exact environment and dependency versions, setup/test commands, data source/license/version/split, seeds, hardware/software configuration, raw measurements and limitations. Numerical tests support correctness but do not prove general mathematical claims. Benchmarks with different workloads or hardware are not directly comparable without qualification. See [PyTorch reproducibility guidance](https://docs.pytorch.org/docs/2.16/notes/randomness.html).

Prefer links rather than republishing course material. Before distributing any adaptation, verify its specific version, copyright and license.
- [MIT OCW terms](https://ocw.mit.edu/pages/privacy-and-terms-of-use/) describe use restrictions and attribution; third-party exceptions may apply.
- D2L identifies its text as CC BY-SA 4.0 and sample/reference code under a modified MIT license on [its homepage](https://d2l.ai/). Consult the individual files.
- [MLSys Book upstream repository](https://github.com/harvard-edge/cs249r_book) documents component-specific licenses; check the authoritative per-directory LICENSE rather than assuming one license covers the entire ecosystem.
- Respect [CS50P academic honesty](https://cs50.harvard.edu/python/honesty/), [MIT OS lab policy](https://pdos.csail.mit.edu/6.1810/2025/general.html), [Stanford CS336 policy](https://cs336.stanford.edu/spring2025/), and [CMU DLSys policy](https://dlsyscourse.org/). Do not publish prohibited solutions or pass AI-written answers off as independent coursework.

AI tools have assisted in organizing, drafting and reviewing these learning materials. The guide links source material instead of attempting to rewrite established textbooks. A passing automated check or AI review does not replace subject-matter review. Report any issue with a precise source, test, or counterexample. See the upstream [MLSys Book author’s AI assistance note](https://mlsysbook.ai/vol1/frontmatter/ai_use.html) for a thoughtful example of disclosure.

Educational resources and personal works are distinct. Personal projects, publications, research contributions and other achievements should be listed separately only after the maintainer has verifiable results and can accurately identify their own contribution.
