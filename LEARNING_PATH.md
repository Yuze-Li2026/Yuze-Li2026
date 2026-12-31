# A practical path to machine learning systems

An open, independent study guide for students combining computer systems, numerical computing and machine learning. It integrates five AI-assisted learning repositories with authoritative public coursework. It is not a university curriculum, a certification, or evidence of the maintainer's completion. No affiliation, endorsement, admission or employment outcome is implied.

**中文说明：** 本指南以课程原始资料为主线，将五个学习仓库作为辅助材料。不以笔记数量、代码数量或观看时长衡量水平；每个阶段必须完成独立任务、测试、解释与错误复盘。现有仓库覆盖有限，操作系统、并行计算、分布式系统等缺口优先使用权威课程，不用未经验证的内容填满知识图谱。

## How to use this guide

For each topic, follow the same sequence:

1. **Source:** read or watch the named source; record the edition, topic and stable URL.
2. **Understand:** state the definitions, assumptions, theorem or invariant in your own words. Derive the key result where appropriate.
3. **Practice:** attempt a fresh exercise or implementation independently, without revealing solutions or having AI write the answer.
4. **Verify:** test ordinary cases, boundary cases and at least one failure case. Compare with a trusted reference where appropriate.
5. **Reflect:** record the original error, correction and a new test. Explain the method, assumptions and trade-off aloud without notes.

Proceed when you can satisfy the exit gate without relying on a worked solution. These suggested gates are original study checks, not claims about the linked university courses' assessment requirements.

## Curriculum and exit gates

The sequence allows parallel foundations. Programming and mathematics precede core machine learning; algorithms and systems can be developed in parallel, then combined with deep learning.

| Stage | Primary resources and repository | Independent task and exit gate |
| --- | --- | --- |
| 0 · Programming | [Harvard CS50P](https://cs50.harvard.edu/python/); external-first | Write a small Python CLI that reads structured data, handles malformed input and has repeatable unit tests. Explain data representation and failure handling. |
| 1a · Discrete mathematics | [MIT 6.042J, Fall 2010](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) · [repository](https://github.com/Yuze-Li2026/discrete-mathematics) | Write an original induction proof and a graph argument. Explain why each assumption is needed; construct a small counterexample when one is removed. |
| 1b · Linear algebra | [MIT 18.06, Spring 2010](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) · [repository](https://github.com/Yuze-Li2026/linear-algebra-map) | Solve a rank-deficient least-squares problem; use SVD to check reconstruction and residuals; articulate the distinction between a unique fitted vector and potentially nonunique coefficients. |
| 1c · Calculus and probability | [MIT 18.02](https://ocw.mit.edu/courses/18-02-multivariable-calculus-fall-2007/), [MIT 6.041](https://ocw.mit.edu/courses/6-041-probabilistic-systems-analysis-and-applied-probability-fall-2010/), [MIT 18.05](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/); external-first | Derive a maximum-likelihood estimator for a simple stated model, state its assumptions, and numerically check a multivariate derivative using finite differences. Explain when this check is unreliable. |
| 2 · Algorithms | [MIT 6.006, Spring 2020](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) · [repository](https://github.com/Yuze-Li2026/algorithm-atlas) | Implement graph search, a heap and a dynamic program. State the invariant and complexity of each, including assumptions. Test against small brute-force references and randomly generated edge cases. |
| 3 · Statistical learning | [Stanford CS229](https://cs229.stanford.edu/) · [repository](https://github.com/Yuze-Li2026/stat-learning-numpy); requires 1a–1c | Implement stable regression and binary classification; check gradients and numerical stability, compare with a trusted implementation and evaluate on untouched data. Explain regularization and data leakage. |
| 4 · Computer systems | [CMU 15-213](https://csd.cmu.edu/course/15213/m25), [MIT 6.1810](https://live.ocw.mit.edu/courses/6-1810-operating-system-engineering-fall-2023/pages/syllabus/); external-first, requires 0, 2 | Write a small C memory/locality experiment and a thread synchronization exercise. Measure cache-sensitive behavior, validate correctness, and explain races, memory layout and relevant performance limits. |
| 5 · Practical ML | [PyTorch tutorials](https://docs.pytorch.org/tutorials/) · [repository](https://github.com/Yuze-Li2026/machine-learning-dojo); requires 3 | Train a small model with a reproducible baseline and held-out evaluation. Recreate the result from a clean environment; explain why the metric and data split are appropriate. |
| 6 · Deep learning internals | [CMU 10-414/714 assignments](https://dlsyscourse.org/assignments/); external-first, requires 3–5 | Implement a small reverse-mode autodiff system. Compare forward values and gradients with numerical checks and a PyTorch reference; test broadcasting and accumulation. Explain the computation graph and limits. |
| 7 · Parallel and GPU computing | [Stanford CS149, Fall 2025](https://gfxcourses.stanford.edu/cs149/fall25/); external-first, requires 2, 4, 6 | Implement and benchmark reduction or matrix multiplication, compare a correct baseline with an optimized version, and report actual hardware, timings, speedup and numerical error. CPU-only study is useful but does not satisfy the GPU evidence gate. |
| 8 · Distributed ML | [MIT 6.5840](https://pdos.csail.mit.edu/6.5840/), [PyTorch distributed tutorials](https://docs.pytorch.org/tutorials/distributed.html); external-first, requires 4–7 | Compare single-process and multi-process gradient synchronization, record communication overhead, and test checkpoint recovery. Explain consistency, failure handling and scaling limits. |
| 9 · Language model systems | [Stanford CS336, Spring 2025](https://cs336.stanford.edu/spring2025/); external-first, requires 5–8 | Build and train an independently implemented small Transformer. Report held-out perplexity, data provenance and license, peak memory, compute budget and reproducibility. Explain tokenization, attention and training bottlenecks. |
| 10 · Inference systems | [FlashAttention](https://arxiv.org/abs/2205.14135) · [PagedAttention](https://arxiv.org/abs/2309.06180); external-first, requires 7–9 | Reproduce a bounded baseline and one optimization experiment. Compare correctness/numerical error, throughput, p95 latency and memory under a stated workload. Explain what differs from the published results and why. |

These gates define an evidence-oriented study path, not a universal timeline. Advanced projects require appropriate computing resources; scale down workloads without pretending that small-scale measurements establish large-scale claims.

## Experiment record

For any experimental claim, keep a versioned record with:

- question, hypothesis, baseline and intended metric;
- exact environment, dependency versions, setup and test commands;
- dataset source, license, version, split, preprocessing and seeds;
- hardware, operating system, software versions and relevant resource limits;
- raw measurements, uncertainty or repetitions where possible, and failure cases;
- reproduction commands, expected outputs, known limitations and the owner's actual contribution.

A passing unit test is not proof of a general mathematical statement. A benchmark is not comparable across different hardware or workloads without stating those differences. A successful training run is not proof of generalization.

## Source and AI policy

Use upstream course pages and publications as references, following each resource's own license and academic integrity policy. Link rather than republish restricted course solutions, copyrighted material or proprietary datasets. Clearly distinguish sources, original exercises, reproduced results and AI-assisted explanations or code. AI systems have assisted with the organization, implementation and review of these learning materials; they are not independent guarantors of correctness. A citation or passing automated check does not establish semantic verification of all content. Report mistakes with a reproducible test, counterexample or specific source reference.

The repositories are educational resources. Personal projects, publications, research contributions and achievements are listed separately only when the owner has verifiable results and can accurately identify their own contribution.
