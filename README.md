<h1 align="center">Awesome Infra RSI</h1>

<p align="center"><strong>Recursive Self-Improvement for AI Infrastructure</strong></p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="docs/catalog.en.md">Catalog</a> ·
  <a href="references.bib">BibTeX</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2563eb?style=flat-square" alt="License: MIT"></a>
  <a href="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml"><img src="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml/badge.svg" alt="Catalog validation"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-8055c8?style=flat-square" alt="PRs welcome"></a>
</p>

A curated list of **papers, projects and benchmarks for self-improving AI infrastructure**. Inference first, with training and compute-resource work clearly marked.

Methods must use execution feedback to update retained state for subsequent infrastructure optimization. [Inclusion criteria →](docs/taxonomy.md)

<p align="center">
  <a href="assets/infra-rsi-map.svg">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-dark.svg">
      <img src="assets/infra-rsi-map.svg" width="960" alt="Agent → infrastructure → feedback → learned state → next iteration.">
    </picture>
  </a>
</p>

<!-- BEGIN STATS -->
**15 paper-backed methods · 3 projects · 3 evaluation/integration works** · Updated 2026-12-04
<!-- END STATS -->

## Contents

- [Papers](#papers): [Memory & Models](#memory) · [Kernel Evolution](#evolution) · [Inference Systems](#systems) · [Training & Resources](#training)
- [Projects](#projects)
- [Benchmarks and Integration](#evaluation)
- [Contributing](#contributing)

**Tags** identify the updated state and reported reuse scope. **Notes** links to primary evidence, reviewed versions and limitations.

<!-- BEGIN CATALOG -->
<a id="papers"></a>
## Papers

Newest first within each group, using first-submission month. Paper links pin the reviewed version.

<a id="memory"></a>
### Memory, Experience and World Models

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. *arXiv · 2026-08*. [[Paper](https://arxiv.org/abs/2608.25570v1)] [[Notes](docs/catalog.en.md#kope)]<br>
  `Memory` `Retrieval` `Cross-task` `Cross-hardware` — Records decisions, execution outcomes and branches in an experience graph, retrieving them under a fixed context budget for later steps and tasks.

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.10846v1)] [[Project](https://evokernel.zhuo.li/)] [[Notes](docs/catalog.en.md#evokernel)]<br>
  `Memory` `Retrieval` `Cross-task` `Within task` — Learns stage-specific memory values for drafting and refinement, updates retrieval Q-values from feedback and shares experience across operators.

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.10085v2)] [[Code](https://github.com/0satan0/KernelMem)] [[Notes](docs/catalog.en.md#kernelclaw)]<br>
  `Memory` `Within task` — Writes task-local repair and optimization attempts back into memory so later planning avoids repeated failures and low-yield strategies.

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.19128v2)] [[Code](https://github.com/caoshiyi/K-Search)] [[Notes](docs/catalog.en.md#k-search)]<br>
  `World model` `Search` `Within task` — Co-evolves an intrinsic world model with execution feedback, separating algorithm planning from implementation and preserving non-monotonic search paths.

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.14293v1)] [[Code](https://github.com/NVlabs/KernelBlaster)] [[Notes](docs/catalog.en.md#kernelblaster)]<br>
  `Memory` `Cross-task` `Cross-hardware` — Stores performance states, transformations and outcomes in a persistent CUDA knowledge base, then retrieves and updates them for future tasks.

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. *ISCA 2026 · 2025-12*. [[Paper](https://arxiv.org/abs/2512.23236v4)] [[Blog](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[Notes](docs/catalog.en.md#kernelevolve)]<br>
  `Memory` `Search` `Within task` `Cross-session` — Persists search nodes and diagnostic reports to guide later context; the official report also describes writing successful strategies back into skills.

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. *MLSys 2026 · 2025-11*. [[Paper](https://arxiv.org/abs/2511.15915v2)] [[Code](https://github.com/zhang677/AccelOpt)] [[Project](https://ppl.stanford.edu/accelopt.html)] [[Notes](docs/catalog.en.md#accelopt)]<br>
  `Memory` `Cross-task` — Distils reusable strategies from executed slow–fast kernel pairs into an optimization memory for later tasks.

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. *ICML 2025 · 2025-02*. [[Paper](https://arxiv.org/abs/2502.02534v2)] [[Code](https://github.com/zhang677/PCL-lite)] [[Blog](https://zhang677.github.io/blog_md/aspl.html)] [[Notes](docs/catalog.en.md#aspl-agent)]<br>
  `Memory` `Cross-task` — Filters and stratifies verified solutions into demonstrations for subsequent unsolved or newly introduced operator tasks.

<a id="evolution"></a>
### Kernel Program Evolution

- **CompoundingKernel: Self-Improving from Zero to First**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.19230v2)] [[Artifacts](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[Notes](docs/catalog.en.md#compoundingkernel)]<br>
  `Code evolution` `Search` `Within task` — Maintains correct kernels and lineage per problem; a controller reads this archive to choose parents and directions for externally checked descendants.

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.04998v1)] [[Code](https://github.com/OpenBMB/ForgeKernel)] [[Notes](docs/catalog.en.md#forgekernel)]<br>
  `Code evolution` `Memory` `Cross-run` `Cross-task` — Promotes validated kernels into next-generation references while accumulating independently tested hardware mechanisms as reusable cross-run knowledge.

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. *NeurIPS 2026 · 2026-03*. [[Paper](https://arxiv.org/abs/2603.24517v2)] [[Notes](docs/catalog.en.md#avo)]<br>
  `Code evolution` `Search` `Within task` — Agents use implementation lineage and execution feedback to mutate, repair and verify kernels; long-horizon supervision redirects stalled search.

<a id="systems"></a>
### Inference Systems

- **SEIS: Self-Evolving Inference Systems**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.04646v1)] [[Project](https://github.com/nehzux/SEIS)] [[Artifacts](https://github.com/smth-fun/self-evolving-inference-system)] [[Notes](docs/catalog.en.md#seis)]<br>
  `Code evolution` `Memory` `Cross-session` — Later sessions inherit accepted engine code, progress reports and evaluation results; parallel chains can exchange discoveries.

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2606.12563v2)] [[Notes](docs/catalog.en.md#arbor)]<br>
  `Memory` `Search` `Within task` — Writes accepted and failed outcomes into an optimization tree and knowledge ledger; search policies re-rank and expand targets from accumulated evidence.

<a id="training"></a>
### Training and Compute Resources

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.11558v1)] [[Code](https://github.com/TokenRhythm/InfraRSI)] [[Notes](docs/catalog.en.md#infrarsi)]<br>
  `Memory` `Search` `Within task` `Cross-hardware` — Uses runtime, OOM and verification feedback to revise priors and time/memory models, retaining cross-hardware experience for later search.

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. *arXiv · 2025-06*. [[Paper](https://arxiv.org/abs/2506.13131v1)] [[Blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[Notes](docs/catalog.en.md#alphaevolve)]<br>
  `Code evolution` `AI compute stack` — Evaluated programs enter a population and seed later evolution; this entry is limited to the paper's infrastructure applications.

<a id="projects"></a>
## Projects

Public systems with technical write-ups and concrete kernel or inference optimization workflows.

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. *Project · Blog 2026-09*. [[Code](https://github.com/AMD-AGI/Hyperloom)] [[Blog](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[Notes](docs/catalog.en.md#hyperloom)]<br>
  `Memory` `Code evolution` `Cross-session` — Sessions replay validated recipes and write back configuration, patches, measurements and failure lessons for later sessions.

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. *Project · Blog 2026-03*. [[Code](https://github.com/meta-pytorch/KernelAgent)] [[Blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[Notes](docs/catalog.en.md#kernelagent)]<br>
  `Memory` `Within task` — Shares structured reflections on hardware diagnosis, edits and failures across rounds to guide subsequent optimization.

- **GEAK v4**. *Project*. [[Code](https://github.com/AMD-AGI/GEAK/tree/v4.0.0)] [[Blog](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[Notes](docs/catalog.en.md#geak)]<br>
  `Memory` `Search` `Within task` `Cross-run` — Updates workflow memory, insights and learned cards after independent acceptance, then reuses them in later rounds or runs with on-device validation.

<a id="evaluation"></a>
## Benchmarks and Integration

Environments that directly evaluate infrastructure improvement or connect candidate generation, validation and deployment.

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.24395v2)] [[Project](https://rsibench-infra.github.io/)] [[Notes](docs/catalog.en.md#rsibench-infra)]<br>
  `Evaluation` — Evaluates agent changes across engine, kernel and instruction levels through independent deployment, quality constraints and end-to-end timing.

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2607.20468v1)] [[Code](https://github.com/aisa-group/InferenceBench)] [[Notes](docs/catalog.en.md#inferencebench)]<br>
  `Evaluation` — Gives agents a fixed budget to optimize prefill, decode, concurrency or a combined objective, retaining trajectories and checking quality and integrity.

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. *arXiv · 2026-01*. [[Paper](https://arxiv.org/abs/2601.00227v1)] [[Code](https://github.com/flashinfer-ai/flashinfer-bench)] [[Notes](docs/catalog.en.md#flashinfer-bench)]<br>
  `Evaluation` — Unifies workloads, candidate implementations and evaluation records, with substitution back into inference engines to connect generation, evaluation and deployment.
<!-- END CATALOG -->

<a id="contributing"></a>
## Contributing

Suggestions, corrections and well-supported additions are welcome. Submit a resource issue or follow [CONTRIBUTING.md](CONTRIBUTING.md). Projects without papers are eligible with public code, a technical blog and verifiable visibility.

Annotations and source locations: [English](docs/catalog.en.md) · [中文](docs/catalog.md). Original works: [BibTeX](references.bib).

Original curation and scripts are [MIT licensed](LICENSE). Linked works retain their own licenses.
