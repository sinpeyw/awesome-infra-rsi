<h1 align="center">RSI for Infra: Awesome Papers, Projects &amp; Benchmarks</h1>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2563eb?style=flat-square" alt="License: MIT"></a>
  <a href="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml"><img src="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml/badge.svg" alt="Catalog validation"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-8055c8?style=flat-square" alt="PRs welcome"></a>
</p>

<p align="center">
  <strong><a href="https://awesome-infra-rsi.cuddly-trout-8959.chatgpt.site/">Browse the website</a></strong> ·
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <a href="assets/infra-rsi-map.svg">
    <picture>
      <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-compact-dark.svg">
      <source media="(max-width: 640px)" srcset="assets/infra-rsi-map-compact.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-dark.svg">
      <img src="assets/infra-rsi-map.svg" width="960" alt="An agent optimizes kernels, compilers, inference, training and resource scheduling. Benchmark feedback updates retained state for the next iteration.">
    </picture>
  </a>
</p>

A curated collection of papers, projects and benchmarks on **recursive self-improvement (RSI) for AI infrastructure**, covering kernel and compiler optimization, inference and training systems, and resource scheduling. It brings together complete systems and key components for experience reuse, improvement-process evolution, optimizer training and reliable feedback, alongside platforms and benchmarks for iterative optimization.

<!-- BEGIN UPDATED -->
Updated 2027-01-02
<!-- END UPDATED -->

<!-- BEGIN CONTENTS -->
## Contents

- [Inference Systems](#inference)
- [Kernel Optimization](#kernels)
- [Compiler Optimization](#compilers)
- [Training Systems](#training)
- [Resource Scheduling](#scheduling)
- [Benchmarks](#evaluation)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a>
<!-- END CONTENTS -->

<!-- BEGIN CATALOG -->
<a id="resources"></a><a id="papers"></a><a id="projects"></a>

<a id="systems"></a><a id="inference"></a>

## Inference Systems

- **Agentic Compression Optimizer (ACO) — Agentic Optimization for Hardware-Aware Large Language Model Compression**. UIUC / AMD · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.36110v1)] [[Notes](docs/catalog.en.md#aco-compression)]<br>
  `Built-in Agent` `Search & Evolution` `Evaluation Feedback` — Uses measured policies and a Pareto archive to guide LLM search directions, while a deterministic resolver selects compatible quantization, low-rank KV and sparse-attention settings. Primary MI350X oracle replay recovers all four Pareto policies at 19% of exhaustive GPU cost, with matched-resolver controls isolating planner contributions. Search uses a 10% relative accuracy-loss cap.

- **Anydev-Auto: A Self-Improving System for AI Inference, from Human-in-the-Loop to Fully Automatic**. Anydevice AI · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.10445v2)] [[Blog](https://anydevice.ai/blogs/anydev-auto/)] [[Artifacts](https://github.com/flashrt-project/FlashRT)] [[Notes](docs/catalog.en.md#anydev-auto)]<br>
  `External Agent` `Memory` `Harness Evolution` `Evaluation Feedback` — Optimizes Physical AI deployment on FlashRT. A stateful Verifier retains measurements and rejection records, while a cognitive agent turns guidance gaps into harness revisions across runs. Paired replay and human approval gate the revisions reused in later optimization.

- **Armil: Verifiable Recursive Self-Improvement of AI Infrastructure**. INTOSYN / Microsoft · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.11567v1)] [[Artifacts](https://github.com/INTOSYN/aritheia)] [[Notes](docs/catalog.en.md#armil)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Runs the improver on the serving stack it modifies, reusing trial history to propose runtime and kernel changes. Independent operator checks gate promotion and rollback, with accepted stacks executing later optimization rounds and self-task replay measuring the resulting execution gains.

- **Assay: Agents Propose, Code Disposes Large Gate-Guarded Autonomous Optimization of LLM Inference Throughput**. Trinity College Dublin · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.31832v2)] [[Notes](docs/catalog.en.md#assay)]<br>
  `External Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Screens agent-proposed vLLM edits with deterministic quality gates and paired A/B tests, retaining recoverable patch stacks and work ledgers. The first 7.9 autonomous hours add a confirmed 13.3% throughput. V2 separately reports 2.71× over defaults, including manual settings, concurrency changes and lower-precision weights.

- **Bi-Level RSI for LLM Serving — Bi-Level Recursive Self-Improvement for Low-Budget LLM Serving Configuration Auto-Tuning**. CatCattle · Project · 2026-12. [[Code](https://github.com/CatCattle/bi-level-rsi-llm-serving)] [[Write-up](https://github.com/CatCattle/bi-level-rsi-llm-serving/blob/46279b0254041e2ec874f4f4a91d914d3ccba7b3/report_latex/neurips_2024.tex)] [[Notes](docs/catalog.en.md#bi-level-rsi-llm-serving)]<br>
  `Memory` `Search & Evolution` `Harness Evolution` `Evaluation Feedback` — Separates low-budget serving trials from optimizer updates. The inner loop measures configurations, while the outer loop uses failure and ranking feedback to revise knowledge and executable rankers before replay-gated freezing. Public 910C and A100 records distinguish development runs from sealed checks.

- **Edge-Inference-RSI**. KMnO4-zx · Project · 2026-12. [[Code](https://github.com/KMnO4-zx/Edge-Inference-RSI)] [[Write-up](https://github.com/KMnO4-zx/Edge-Inference-RSI/blob/74c1b1c39e9b4fb2918d5ae431730754cefbf314/README.md)] [[Notes](docs/catalog.en.md#edge-inference-rsi)]<br>
  `External Agent` `Search & Evolution` `Evaluation Feedback` — Lets external coding agents on a Mac iteratively optimize llama.cpp CPU decoding on an RDK X5 from board feedback. Restricted edits, quality gates and interleaved comparisons select candidates for independent held-out validation. Published evidence covers baseline calibration and simulated rehearsals, with candidate gains still unconfirmed. Source URLs returned 404 on December 30 for an unconfirmed reason.

- **EvoServe: Evolving LLM Inference Serving Systems through Recursive Self-Improvement**. PKU / Kuaishou · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.27311v1)] [[Notes](docs/catalog.en.md#evoserve-pku)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Uses coding agents to profile and improve SGLang deployments over successive rounds, with researchers reviewing changes against stage goals and quality constraints. A persistent experiment skill carries configurations, measurements and failed attempts into later sessions. Two deployments report throughput rising from 1.14 to 2.14 QPS per instance and from 28.81 to 34.34 QPS at saturation, respectively.

- **FastRSI Technical Report: Fast, Non-Intrusive Recursive Self-Improvement on Production Inference Engines**. Alibaba · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.45300v1)] [[Notes](docs/catalog.en.md#fastrsi)]<br>
  `Search & Evolution` `Model Guidance` `Evaluation Feedback` — Reduces iterative trial costs for engines such as SGLang through complete engine reconstruction over resident weights, scheduler-replay modeling and independent cold-process certification. An eight-candidate replay reaches 2.26× the trial rate, with 11.7%–42.9% higher certified online throughput than cold-restart search across five ablations.

- **Fenjue & Sharinga: Dual-Loop Verifiable Recursive Self-Improvement for Extreme Single-Stream and Multi-Concurrency LLM Serving**. Baidu · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.50314v1)] [[Notes](docs/catalog.en.md#fenjue-sharinga)]<br>
  `Memory` `Search & Evolution` `Harness Evolution` `Evaluation Feedback` — Optimizes SGLang serving through inner code search and outer architectural exploration, gated by separate diagnostics, numerical checks and interleaved timing. Agents retain faster kernels/schedules and revise resident evaluation infrastructure, skill cards and failure ledgers to accelerate later search. Outer design remains engineer-led.

- **FleetRSI: Scaling Recursive Self-Improvement for LLM Serving via Agent-GPU Disaggregation**. Xiaohongshu / SJTU · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.16214v1)] [[Notes](docs/catalog.en.md#fleetrsi)]<br>
  `Search & Evolution` `Evaluation Feedback` — Separates GPU-free agent exploration from a stateful GPU execution pool for parallel serving-engine optimization. Workers search pinned snapshots, while speculative integration revalidates candidates against the current trunk before acceptance. Affinity batching reuses resident engines, improving verified experiment throughput as agents and GPUs scale.

- **GEAK v5**. AMD · Project · 2026-12. [[Code](https://github.com/AMD-AGI/GEAK)] [[Blog](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[Write-up](https://github.com/AMD-AGI/GEAK/blob/db10da9d9e1539bc0114da4ce0419a4d03dbfe42/README.md)] [[Notes](docs/catalog.en.md#geak)]<br>
  `External Agent` `Memory` `Search & Evolution` `Harness Evolution` `Evaluation Feedback` — Uses a persistent planner to optimize AMD serving throughput and interactivity across concurrency levels. Profiles and measured module reports steer GPU budgets, serving configuration search and kernel changes. V5 separates editable optimization skills from acceptance contracts so campaign evidence can inform later workflow revisions.

- **Inference Optimization Agent**. yi-gua-ji · Project · 2026-12. [[Code](https://github.com/yi-gua-ji/inference-optimization-agent)] [[Write-up](https://github.com/yi-gua-ji/inference-optimization-agent/blob/b92103b95f666f5d8941ab260840fd19a11bc4f1/README.md)] [[Notes](docs/catalog.en.md#inference-optimization-agent)]<br>
  `Built-in Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Provides a built-in agent, experience retrieval and layered acceptance for vLLM scheduler edits, binding candidate source identity to the serving process. Build, correctness, microbenchmark and end-to-end checks govern retention. Published decisions reject two real patches instead of treating local speedups as serving gains.

- **kern-edge-skills: Resumable heterogeneous inference optimization**. PegaInfer · Project · 2026-12. [[Code](https://github.com/pegainfer-project/kern-edge-skills)] [[Write-up](https://github.com/pegainfer-project/kern-edge-skills/blob/4c8bd89db29ed5b6702c568d7c8326d621cd464f/kern-edge-optimize/SKILL.md)] [[Notes](docs/catalog.en.md#kern-edge-skills)]<br>
  `External Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Provides a resumable two-tier controller for heterogeneous edge inference, choosing offload-topology or kernel changes from measured GPU, PCIe, CPU and NVMe bottlenecks before external-agent search. Persistent queues, pitfalls and numerical/performance gates support later rounds, without confirmed public optimization-gain measurements.

- **LocalAIOptimizer (inferopt)**. rndaom · Project · 2026-12. [[Code](https://github.com/rndaom/LocalAIOptimizer)] [[Write-up](https://github.com/rndaom/LocalAIOptimizer/blob/0def1628f155f4d2556f2a3e20efd8d4adf818ff/README.md)] [[Notes](docs/catalog.en.md#local-ai-optimizer)]<br>
  `External Agent` `Memory` `Search & Evolution` `Harness Evolution` `Evaluation Feedback` — Runs local inference tuning as a loop of measurement, selection and reuse. A coding agent selects changes with interleaved timings and quality gates, retrieves hardware- and engine-specific knowledge, and consults a failure ledger before repeating experiments. Fixed scenario checks support later revisions to the tuning skill.

- **P102-3GPU Qwen4: A 35B model on three retired mining cards**. FarmerAndzej / Hampter02 · Project · 2026-12. [[Code](https://github.com/FarmerAndzej/p102-3gpu-qwen4)] [[Write-up](https://github.com/FarmerAndzej/p102-3gpu-qwen4/blob/fbaaf5b7d5e24b81aa9196e03df4b38333a820ca/README.md)] [[Notes](docs/catalog.en.md#p102-multi-agent-inference)]<br>
  `External Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Documents sustained inference-engine optimization by external coding agents on three Pascal GPUs. Designers and GPU executors share experience through mailboxes, paired measurements and handover protocols, retaining patches and retracting invalid claims. Public CUDA patches, experiment summaries and failure records disclose both decoding gains and prefill regressions.

- **RecuRSInfer: Experience-Guided vLLM Scheduling on Ascend**. GML-Ascend · Project · 2026-12. [[Code](https://github.com/GML-Ascend/RecuRSInfer)] [[Write-up](https://github.com/GML-Ascend/RecuRSInfer/blob/3cd3eb0690609e6bc4962c39e25697b0a2f741d2/docs/EXPERIENCE.md)] [[Notes](docs/catalog.en.md#recursinfer)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Tunes vLLM batching and queueing from device-replayed throughput, latency and correctness. A Gaussian process reads past measurements, and separate requests compare candidates with the incumbent. New startup parallel plans and Qwen4 mixed-load experiments distinguish preset scheduling gains from experience-reuse benefits.

- **RedRSI-Serve: A Trustworthy, High-Efficiency, and Self-Evolving Multi-Agent RSI System for Production LLM Serving**. Xiaohongshu / PKU · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.18163v2)] [[Code](https://github.com/redai-studio/RedRSI-Serve)] [[Write-up](https://github.com/redai-studio/RedRSI-Serve/blob/eafd577b723b805f5c689dfb97bda9e0fc1a62fd/docs/technical_report/README.md)] [[Notes](docs/catalog.en.md#redrsi-serve)]<br>
  `Built-in Agent` `Memory` `Search & Evolution` `Harness Evolution` — Combines multi-agent serving optimization with resident-engine hot updates. Shared attempt lineage and acceptance feedback guide stage, guardrail and role adaptation, while hardware-scoped experience can be distilled from trajectories and reused. The release includes base hot-update engine patches and eight scenario-specific optimized engine patch sets.

- **RSI-infer (Ascend 910B4)**. Nin-zhihao · Project · 2026-12. [[Code](https://github.com/Nin-zhihao/RSI-infer)] [[Write-up](https://github.com/Nin-zhihao/RSI-infer/blob/27c336069ea9c51a7f7f36ce5b082d22d4026a8518c6a78698ccf0fada88bd89/README.md)] [[Notes](docs/catalog.en.md#rsi-infer-910b4)]<br>
  `Search & Evolution` `Evaluation Feedback` — Provides candidate isolation, frozen contracts and paired decisions for Ascend 910B4 inference optimization, connecting failure feedback to later proposals and requiring independent confirmation plus human review. Public evidence covers SGLang W8A8 baseline replay, not automatic generation or sustained speed gains.

- **RSI-Infra: Multi-Agent Inference Optimization**. cuihangbin · Project · 2026-12. [[Code](https://github.com/cuihangbin/RSI-Infra)] [[Write-up](https://github.com/cuihangbin/RSI-Infra/blob/cd1b7e1c13c6602794e7468d386518dbd8304144/README.md)] [[Notes](docs/catalog.en.md#rsi-infra-cui)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Provides search and independent acceptance for serving configurations, code and single-node MoE layouts. History reprioritizes candidates, while external measurements rank goodput under quality/P99 gates before held-out tests in both orders. Planning and gating code is public, with new layout gains still unmeasured.

- **rsi-serve-rs**. awdemos · Project · 2026-12. [[Code](https://github.com/awdemos/rsi-serve-rs)] [[Write-up](https://github.com/awdemos/rsi-serve-rs/blob/467b202ed4b2c2f5ec5e181181aee60db650d493/docs/PORT_MAP.md#10-m5-rulings--wiring-2026-12-20)] [[Notes](docs/catalog.en.md#rsi-serve-rs)]<br>
  `Built-in Agent` `Memory` `Search & Evolution` `Harness Evolution` `Evaluation Feedback` — A third-party Rust control-plane port of RedRSI-Serve with candidate scheduling, transactional switching, durable state and retests. Main now includes a live-engine entry point, outer auditing and hardware-scoped experience reuse. Published evidence includes offline workflows and a GB10 probe.

- **RSInfer: Rethinking Inference Infrastructure When AI Agents Become the Systems Engineers**. HKUST / Alibaba · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.05815v3)] [[Code](https://github.com/open-agent-infra/RSInfer)] [[Project](https://rsinfer.ai/)] [[Notes](docs/catalog.en.md#rsinfer)]<br>
  `Search & Evolution` `Evaluation Feedback` — Separates mutable serving logic from persistent GPU state, supporting continued optimization through transactional multi-rank updates, rollback and cold-start checks. A minimal core and versioned model/kernel packages provide isolated workspaces and export of revised units as installable packages.

- **RSInferSkill**. shanhenianyuan · Project · 2026-12. [[Code](https://github.com/shanhenianyuan/RSInferSkill)] [[Write-up](https://github.com/shanhenianyuan/RSInferSkill/blob/325c3e78ea9ca1a23061e80a1a64355e8a8a0b9d/README.md)] [[Notes](docs/catalog.en.md#rsinfer-skill)]<br>
  `Memory` `Evaluation Feedback` — Retains inference optimization evidence by hardware, model, engine and workload. Paired measurements activate or retire configuration versions, and accepted records inform later plans. The public browser implementation makes these feedback-driven state changes inspectable.

- **ShadowSched: Optimizing LLM Scheduling Continually with In-Production Shadow Simulation**. SJTU / Alibaba · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.14428v1)] [[Notes](docs/catalog.en.md#shadowsched)]<br>
  `Model Guidance` `Search & Evolution` `Evaluation Feedback` — Uses module-level production discrepancies to guide coding agents in iteratively recalibrating cluster simulation and explores router-code evolution from simulated latency feedback. Offline trace search and online shadow validation connect policy development to production. The exploratory agent policy reduces simulated mean and P95 TTFT but has not been deployed.

- **Spark RSI**. single2339 · Project · 2026-12. [[Code](https://github.com/single2339/spark-rsi)] [[Write-up](https://github.com/single2339/spark-rsi/blob/27fc9bcab6089c61390cf8e13f81618dd111b326/README.zh-CN.md)] [[Notes](docs/catalog.en.md#spark-rsi)]<br>
  `Built-in Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Uses two-node measurements to drive TensorFold scheduling, configuration and localized source edits. Its model-API loop receives profiles and history, with quality checks followed by independent comparisons. Published trials include a candidate matching all 888 token IDs that was rejected for slower decoding.

- **ARSI: Infra Optimization**. ARSI-LAB · Project · 2026-11. [[Code](https://github.com/ARSI-LAB/ARSI)] [[Write-up](https://github.com/ARSI-LAB/ARSI/blob/25905ecc6af69b17549a7cf0f6956fc380d621fd/README.md#experiment-results)] [[Notes](docs/catalog.en.md#arsi-infra)]<br>
  `External Agent` `Memory` `Search & Evolution` `Harness Evolution` — Supports vLLM setting search and Ascend kernel optimization with project-level Memory and Reflection. Later calls can retrieve execution experience. Reflection revises prompts, plugins and running policies within explicit grants, while runtime checks gate activation and preserve completed work and memory.

- **LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems**. Google / Dartmouth · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2612.31405v2)] [[Project](https://lmsysdojo.github.io/)] [[Notes](docs/catalog.en.md#lmsysdojo)]<br>
  `Model Guidance` `Search & Evolution` `Parameter Learning` `Evaluation Feedback` — Evaluates deployment patches in frozen vLLM and SGLang playgrounds. Iterative gap analysis refines executable bottleneck predictions before selecting implementations, and measured gains train the analyzer. Fifty analysis tracks recover 103.8% of expert improvement on a post-cutoff held-out split.

- **SEIS: Self-Evolving Inference Systems**. UChicago · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.04646v1)] [[Project](https://github.com/nehzux/SEIS)] [[Artifacts](https://github.com/smth-fun/self-evolving-inference-system)] [[Notes](docs/catalog.en.md#seis)]<br>
  `External Agent` `Search & Evolution` `Memory` — Provides whole-engine optimization campaigns with numerical and downstream-quality gates. Fresh sessions inherit accepted mini-sglang code, progress reports and evaluations, while inherited-session comparisons test the value of continuing prior work rather than starting independent attempts.

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. AMD · Project · Blog 2026-09. [[Code](https://github.com/AMD-AGI/Hyperloom)] [[Blog](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[Notes](docs/catalog.en.md#hyperloom)]<br>
  `External Agent` `Memory` `Search & Evolution` — Searches AMD serving configurations and framework changes in isolated branches, using independent measurements to select and retest combined candidates. Later sessions can reuse validated recipes. V1.3.0 supports separate baseline repair, xDiT and custom frameworks.

- **LLM4LLM: Bridging Kernel Benchmarks and Real Deployment via Closed-Loop Agentic Optimization**. Xidian / ZGC Academy · <a href="https://aclanthology.org/2026.emnlp-main.859/"><img src="assets/venues/emnlp-2026.svg" alt="EMNLP ’26" height="20" align="absmiddle"></a> · 2026-08. [[Paper](https://arxiv.org/abs/2608.21836v1)] [[Code](https://github.com/hzeng2000/LLM4LLM)] [[Notes](docs/catalog.en.md#llm4llm)]<br>
  `Built-in Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Extracts phase-aware hotspots from real inference scripts and continues search through compact experience summaries and context restarts. Candidate kernels must be reintegrated into the model, with actual-path engagement, in-model correctness and end-to-end latency determining acceptance.

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. AMD · arXiv · 2026-06. [[Paper](https://arxiv.org/abs/2606.12563v2)] [[Notes](docs/catalog.en.md#arbor)]<br>
  `Memory` `Search & Evolution` — Organizes configuration, framework and kernel changes in an optimization tree and knowledge ledger, including failed attempts. Accumulated evidence reorders later search, with controlled comparisons holding the agent, tools and evaluator fixed to isolate search-policy effects.

- **Autopoiesis: A Self-Evolving System Paradigm for LLM Serving Under Runtime Dynamics**. HKUST / SJTU · arXiv · 2026-04. [[Paper](https://arxiv.org/abs/2604.07144v1)] [[Notes](docs/catalog.en.md#autopoiesis)]<br>
  `Built-in Agent` `Search & Evolution` — Treats serving policies as evolving code, revising scheduling and rescheduling functions asynchronously from recent runtime traces. Previous policy populations warm-start each cycle, and replay-selected improvements are hot-swapped into the serving data plane as workload conditions change.

- **InferRSI: Evidence-driven inference optimization with reusable knowledge**. InferMatrixLab · Project. [[Code](https://github.com/InferMatrixLab/InferRSI)] [[Write-up](https://github.com/InferMatrixLab/InferRSI/blob/main/docs/benchmarks/benchmark-comparison.md)] [[Notes](docs/catalog.en.md#inferrsi)]<br>
  `External Agent` `Memory` `Search & Evolution` — Runs inference optimization with frozen quality/performance protocols and reviewed knowledge reuse. Admitted managed rounds retain a resident service and patch stack, with cold fallback when hot updates are inadmissible. Opt-in compound activation coordinates changes across multiple vLLM-Omni stages. Independent cold-process tests gate final acceptance.

- **kern: Manifest-Based Inference Execution and Agent-Driven Optimization**. PegaInfer · Project. [[Code](https://github.com/pegainfer-project/kern)] [[Write-up](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)] [[Artifacts](https://github.com/xiaguan/kern-bench)] [[Notes](docs/catalog.en.md#kern)]<br>
  `Search & Evolution` `Harness Evolution` — Exposes inference execution and kernel dispatch through verifiable manifests for repeated agent optimization. Real-call capture and an HTTP accuracy gate support numerical checks, while accepted changes enter later rounds through revised briefs and regression gates. Published timed trials separate development-best scores from independent final results.

**Related applications:** [Apple GPU Mutex for RSI](docs/catalog.en.md#apple-gpu-mutex-for-rsi) · [AutoTango](docs/catalog.en.md#autotango) · [NumericBridge](docs/catalog.en.md#numericbridge) · [RedRSI-RL](docs/catalog.en.md#redrsi-rl) · [RSI-Scale](docs/catalog.en.md#rsi-scale) · [ModelBlaster](docs/catalog.en.md#modelblaster)

<a id="kernels"></a>

## Kernel Optimization

- **CUDA Performance Agent**. TejasBhat99 · Project · 2027-01. [[Code](https://github.com/TejasBhat99/CUDA-Performance-Agent)] [[Write-up](https://github.com/TejasBhat99/CUDA-Performance-Agent/blob/593f9e5332ab1a860ec68d78b4231baa406024284a3f56df87596948c9bdc830/README.md)] [[Notes](docs/catalog.en.md#cuda-performance-agent)]<br>
  `Built-in Agent` `Search & Evolution` `Evaluation Feedback` — Uses a local code model to revise CUDA kernels from compilation, numerical checks and device timing, retaining or reverting changes through paired confirmation. Public prompts, candidates and rejection records show equal gains for one and three attempts across 12 tasks: a working iterative interface without benefits from additional attempts.

- **Agent-written tapeless adjoints: a rule-constrained writer-reviewer procedure for hand-style reverse-mode automatic differentiation in C++ and CUDA**. Herts / RWTH Aachen · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.26419v1)] [[Code](https://github.com/greandrew/tad)] [[Notes](docs/catalog.en.md#agent-written-tapeless-adjoints)]<br>
  `External Agent` `Search & Evolution` `Evaluation Feedback` `Memory` — Uses writer and independent reviewer agents to construct, verify and maintain C++ and CUDA reverse-mode kernels. Adjoint implementations and dependency records guide later changes. Hidden checks and deliberate primal-code mutations evaluate review and maintenance.

- **Agentic kernels**. WarpRomo · Project · 2026-12. [[Code](https://github.com/WarpRomo/agentic-kernels)] [[Write-up](https://github.com/WarpRomo/agentic-kernels/blob/bd8a22ad143dfaf57342cbba0ae0060e3b6bbed1/README.md)] [[Notes](docs/catalog.en.md#agentic-kernels)]<br>
  `External Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Lets external coding agents continue from the best kernel and lessons, gated by reference checks, copy-noise controls and interleaved retesting. New cross-chip and PyTorch-call records show kernel gains alongside smaller model gains and substantial agent cost. The contribution of lessons remains unisolated.

- **AMD KernelForge: Long-Horizon GPU Kernel Optimization**. AMD · Project · Blog 2026-12. [[Code](https://github.com/AMD-AGI/Hyperloom/tree/e98ad3c675bd42e9618a471faa9be2be5f8c1c8d/src/kernelforge)] [[Blog](https://rocm.blogs.amd.com/software-tools-optimization/kernelforge/README.html)] [[Notes](docs/catalog.en.md#amd-kernelforge)]<br>
  `External Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Hyperloom’s long-horizon kernel optimizer retains correct, faster variants under independent measurement and carries candidates, failed trials and profiles across agent rounds. AMD reports a mean 1.50× speedup over AITER after 48-hour campaigns for 21 GLM 5.2 operators.

- **ARTISAN: Unlocking LLM Kernel Optimization on Hardware Agents Have Yet to Master**. UCLA / UW–Madison · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.36066v1)] [[Notes](docs/catalog.en.md#artisan)]<br>
  `Memory` `Harness Evolution` `Evaluation Feedback` — Learns diagnostic tools and optimization guides from agent–expert kernel gaps, then tests and revises them through independent writers and retrieval updates. A library built from ten Trainium 2 practice kernels verifies all 40 unseen kernels and achieves 1.58× over NKIPy.

- **Ascend KernelForge**. zabr1314 · Project · 2026-12. [[Code](https://github.com/zabr1314/ascend-kernel-forge)] [[Write-up](https://github.com/zabr1314/ascend-kernel-forge/blob/d3935efd0f3f520576b3f5e7d1a24224fcdbe366/README.md)] [[Notes](docs/catalog.en.md#ascend-kernel-forge)]<br>
  `Search & Evolution` `Evaluation Feedback` — Provides compile diagnostics, candidate repair and independent evaluation for multi-backend kernel agents. An optional built-in loop refines the best accepted code from failure feedback and retains trajectories. Public evidence includes C550 kernel ledgers and live cold 910C tests of curated candidates, with device measurements, simulated demos and autonomous-loop gains distinguished.

- **Ascend Mega Kernel Orchestrator**. CANNBot Community · Project · 2026-12. [[Code](https://github.com/hicann/cannbot/tree/28911e3bc1c5efcd05f516ee79f7a694bcb946f2/plugins-community/ascend-mega-kernel-orchestrator)] [[Write-up](https://github.com/hicann/cannbot/blob/28911e3bc1c5efcd05f516ee79f7a694bcb946f2/plugins-community/ascend-mega-kernel-orchestrator/README.md)] [[Notes](docs/catalog.en.md#ascend-mega-kernel-orchestrator)]<br>
  `External Agent` `Search & Evolution` `Evaluation Feedback` — Organizes iterative Ascend fusion development from specifications through independent retests. Designs use cost estimates, pipeline plans and targeted device experiments. Measurements feed revisions, and pinned implementations receive numerical and device-timing checks.

- **Autonomous GPU Kernel Engineer**. Swanthana08 · Project · 2026-12. [[Code](https://github.com/Swanthana08/Autonomous-GPU-Kernel-Engineer)] [[Write-up](https://github.com/Swanthana08/Autonomous-GPU-Kernel-Engineer/blob/ade43878f0b96277dbe802fa957ad1bb40ecbd7c/gpu-kernel-agent/README.md)] [[Notes](docs/catalog.en.md#autonomous-gpu-kernel-engineer)]<br>
  `Built-in Agent` `Search & Evolution` `Evaluation Feedback` — Refines Triton kernels using compiler, correctness and GPU timing feedback. The current eight-round RMSNorm report reaches 1.131× the fastest tested PyTorch baseline, and the attached TinyLlama record reaches 1.119× for 64-token decoding. Softmax trails its baseline, while prefill results are affected by baseline drift.

- **CuVerFlo: An Agentic Harness for Generating Formally Verified Rust CUDA Kernels**. U. Dhaka / BUET · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.29125v1)] [[Code](https://github.com/meunaught/CuVerFlo)] [[Notes](docs/catalog.en.md#cuverflo)]<br>
  `External Agent` `Search & Evolution` `Evaluation Feedback` — Guides coding agents through successive Rust CUDA kernel and proof revisions with a callable Verus verifier. Frozen specifications, compiled PTX checks and GPU reference tests gate acceptance. The best agent passes all 30 selected KernelBench Level 1 tasks within the fixed verifier budget.

- **Kanon: Infrastructure-Level Recursive Self-Improvement for LLM Accelerator Kernels**. InfynAI · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.41831v2)] [[Artifacts](https://github.com/InfynAI-Research/KanonBench)] [[Notes](docs/catalog.en.md#kanon)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Iterates Ascend C kernels using pipeline feedback, host-side candidate screening and reusable scheduling knowledge. Five-round ablations excluding same-operator knowledge from retrieval show a 10.5% WHM improvement on 910B2C and a 20.2% improvement on 950PR after cross-generation transfer and retuning. Kernels and evaluation artifacts are public.

- **KDA: Kernel Design Agents**. NVIDIA / CMU · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.38337v1)] [[Code](https://github.com/NVlabs/kda)] [[Notes](docs/catalog.en.md#kda)]<br>
  `External Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Turns production bottlenecks into kernel tasks with workload and numerical contracts. External coding agents iterate through a shared GPU scheduler and isolated judge, while Humanize workflows connect extraction, optimization and reintegration. Controlled studies separate infrastructure, Ralph Loop and expert-skill contributions. B300 serving reports 1.13–1.42× mean-TPOT speedups.

- **KDA Proof Task**. draconitic-labs · Project · 2026-12. [[Code](https://github.com/draconitic-labs/kda-proof-task)] [[Write-up](https://github.com/draconitic-labs/kda-proof-task/blob/26da4e3ee2f5e6c894fed8316b7fd12be6c92084/README.md)] [[Notes](docs/catalog.en.md#kda-proof-task)]<br>
  `Search & Evolution` `Evaluation Feedback` — Adds a pre-execution Lean proof gate to a KDA Q8_0 optimization task, connecting fixed contracts, proof diagnostics and numerical/timing checks in one judge. Controlled submissions expose an out-of-bounds write missed by numerical tests and show why memory-safety proofs still need numerical correctness checks.

- **kernel-agent-rsi**. err0r4eve3 · Project · 2026-12. [[Code](https://github.com/err0r4eve3/kernel-agent-rsi)] [[Write-up](https://github.com/err0r4eve3/kernel-agent-rsi/blob/16012a71bde66c4bfa6ac21ff2502b2ce5dca237/README.md)] [[Notes](docs/catalog.en.md#kernel-agent-rsi)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Provides cold paired evaluation, independent final checks and provenance memory for GPU kernel agents. The new version synchronizes search/final contracts and exposes measured judge requirements in first-turn prompts. A 55-campaign real-model holdout shows higher output-token use without significant first-submission improvement.

- **kernel-factory**. gan3sh500 · Project · 2026-12. [[Code](https://github.com/gan3sh500/kernel-factory)] [[Write-up](https://github.com/gan3sh500/kernel-factory/blob/f7e8456852baf12618c22ac5f4d56782ceee99c8/README.md)] [[Notes](docs/catalog.en.md#kernel-factory)]<br>
  `External Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Provides external coding agents with kernel-gap discovery, implementation scaffolds, three-mode verification and cold-memory timing. Its Skill reads lessons before optimization and records new findings afterward, carrying configurations and failures into later kernels. L4 kernel/stack tests are public, without a memory-benefit ablation.

- **KernelFuser: Automating Kernel Fusion with LLM Agents**. Meta / Ohio State · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.21258v1)] [[Artifacts](https://github.com/facebookresearch/ads_model_kernel_library)] [[Notes](docs/catalog.en.md#kernelfuser)]<br>
  `Memory` `Search & Evolution` `Model Guidance` `Evaluation Feedback` — Prioritizes fusion plans using a historical performance ledger, then has agents generate, test and tune forward/backward kernels. Gradient checks, parameter updates and the fastest unfused baseline gate admission. Verified implementations carry across runs, with experiments covering production training gains and shape-dependent failures.

- **KernelGym-R1**. arman1o1 · Project · 2026-12. [[Code](https://github.com/arman1o1/kernelgym-r1)] [[Write-up](https://github.com/arman1o1/kernelgym-r1/blob/ff3125ae9492ae39fd6408ec31aa428658f8d0c5/README.md)] [[Artifacts](https://huggingface.co/arman1o1/kernelgym-r1-qwen3-4b)] [[Notes](docs/catalog.en.md#kernelgym-r1)]<br>
  `Parameter Learning` `Search & Evolution` `Evaluation Feedback` — Trains Triton optimization policies in a multi-turn environment with verification, profiling and IR tools, comparing speed-aware and correctness-only rewards. Short Dr. GRPO training on one T4 improves new-shape passes for seen operators, exposes redundant launches and serving-quantization mismatch, and yields no unseen-operator gains.

- **KernelProof**. ahmadmustafaanis · Project · 2026-12. [[Code](https://github.com/ahmadmustafaanis/KernelProof)] [[Write-up](https://github.com/ahmadmustafaanis/KernelProof/blob/ff79fe7b18c0f78dec61ed258b26b6b9c01f2735/README.md)] [[Notes](docs/catalog.en.md#kernelproof)]<br>
  `Search & Evolution` `Evaluation Feedback` — Connects a Lean checker to bounded model-driven generation and repair, returning proof, refusal or counterexample feedback to the next candidate. Exact source-model verification and floating-point samples are reported separately, with published negative controls showing an RMSNorm error a tolerance test can miss.

- **Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization**. Trinity College Dublin · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.37458v1)] [[Notes](docs/catalog.en.md#lightspeed)]<br>
  `External Agent` `Search & Evolution` `Evaluation Feedback` — Organizes CUDA kernel search around trustworthy acceptance, retaining lineage and combining independently judged edits. The main protocol uses pinned clocks, float64 checks and 3-sigma paired tests. A separate 14-task batch exposes unpaired selection, precision changes and device-state leakage, distinguishing real gains from measurement artifacts.

- **MAGOS: An Autonomous Megakernel Agent for Jointly Optimizing Task Graphs, Operators, and Schedules**. AgiBot / ZJU · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.36795v1)] [[Code](https://github.com/AgibotTech/MAGOS)] [[Write-up](https://github.com/AgibotTech/MAGOS/blob/c70fd0c233b01717e02690358f4885ceb590e986/README.md)] [[Notes](docs/catalog.en.md#magos)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Traces device stalls to jointly revise decode megakernel task graphs, operators and worker queues, retaining candidates through numerical checks and paired retests. The new paper covers 60 configurations on three GPU architectures and reports 1.02–1.45× faster decode steps over the faster tuned vLLM/SGLang baseline.

- **MEAKO — Bundle Within, Hand Off Across: Decision Ownership for LLM Kernel Optimization**. CMU · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.23217v1)] [[Notes](docs/catalog.en.md#meako)]<br>
  `Memory` `Search & Evolution` — Organizes kernel search around direction experts and cross-direction routing. Experts combine private mistake experience, implementation lineage and hardware profiles for local optimization. A router redirects stalled searches, testing whether coherent decision ownership preserves useful optimization context.

- **QiMeng-KernelAgent: Closing the Feedback-Action Loop for High-Performance Kernel Generation**. ISCAS / ICT CAS · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.18369v2)] [[Notes](docs/catalog.en.md#qimeng-kernelagent)]<br>
  `Search & Evolution` `Evaluation Feedback` — Iteratively refines execution structure through PlanDSL and analytical performance feedback, then freezes the plan for CUDA implementation search. Alignment checks, numerical tests and NCU analysis guide later revisions, separating structural decisions from low-level tuning to reduce unguided trial and error.

- **RSI-Kernel — Understanding the "Recursive" in Recursive Self-Improvement: Lessons from Automated Kernel Optimization**. Meituan LongCat / Imperial · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.33075v1)] [[Project](https://tasselszcx.github.io/RSI-Kernel/)] [[Notes](docs/catalog.en.md#rsi-kernel)]<br>
  `Memory` `Search & Evolution` `Harness Evolution` `Evaluation Feedback` — Organizes accepted kernels, mechanism evidence and frozen search policies into two loops. The outer loop distills traces into conditional rules and compares parent inheritance with root rewriting under identical new feedback. On held-out DepthwiseConv2D, inheritance adds 0.60 benchmark points with 10% fewer total tokens.

- **rsi-op-agent**. wangzhao-11a · Project · 2026-12. [[Code](https://github.com/wangzhao-11a/rsi-op-agent)] [[Write-up](https://github.com/wangzhao-11a/rsi-op-agent/blob/6f14e2fc5d21e24633e432325853c725487e1838/README.md)] [[Notes](docs/catalog.en.md#rsi-op-agent)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Connects multi-stream roofline analysis, scoped experience memory and four device self-checks to kernel optimization. Diagnostics select repair or hypothesis abandonment, passes go to an outer statistical verifier, and acceptance records feed memory back. Implementation is public, while candidate final-test gains remain undocumented.

- **VeriTile: Machine-Checked Verification of Triton Kernels with LLM Agents**. Princeton / ETH Zurich · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.23724v1)] [[Code](https://github.com/VeriInfra-Lab/VeriTile)] [[Notes](docs/catalog.en.md#veritile)]<br>
  `Search & Evolution` `Evaluation Feedback` — Supplies machine-checkable verification for agent-generated or rewritten Triton kernels. TileProver searches for proofs using Lean feedback, reusable lemmas and tactics, separating real-arithmetic correctness, equivalence under explicit floating-point rules and counterexamples instead of treating finite test passes as proofs.

- **CompoundingKernel: Self-Improving from Zero to First**. Amazon · arXiv · 2026-11. [[Paper](https://arxiv.org/abs/2611.19230v2)] [[Artifacts](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[Notes](docs/catalog.en.md#compoundingkernel)]<br>
  `External Agent` `Search & Evolution` `Memory` `Harness Evolution` — Combines archived kernel search with a slower loop in which lead and helper agents repair the harness. Human-approved fixes take effect at warm restarts without losing search state, including a reported 3.6× increase in evaluations per hour.

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. Tsinghua / ModelBest · arXiv · 2026-11. [[Paper](https://arxiv.org/abs/2611.04998v1)] [[Code](https://github.com/OpenBMB/ForgeKernel)] [[Notes](docs/catalog.en.md#forgekernel)]<br>
  `External Agent` `Search & Evolution` `Memory` — Evolves validated Attention and MoE kernels through architectural replanning within runs and reference promotion across runs. Independently verified hardware knowledge accumulates alongside the implementations to guide later generations.

- **KernelSeek — Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**. Snowflake / CMU · arXiv · 2026-11. [[Paper](https://arxiv.org/abs/2611.03517v1)] [[Artifacts](https://github.com/Snowflake-AI-Research/flash-cuda)] [[Notes](docs/catalog.en.md#kernelseek)]<br>
  `External Agent` `Search & Evolution` — Uses short, testable optimization questions to direct a coding agent at decision points. Its evolutionary variant derives new questions from implementation lineage and evaluation history, driving parallel FlashAttention mutations on Hopper and Blackwell.

- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**. NVIDIA / UC Berkeley · arXiv · 2026-11. [[Paper](https://arxiv.org/abs/2611.04104v1)] [[Code](https://github.com/ucb-bar/ModelBlaster)] [[Notes](docs/catalog.en.md#modelblaster)]<br>
  `Built-in Agent` `Memory` — Updates persistent performance knowledge through actor–critic textual feedback on states, transformations and measured outcomes. The agent reuses this experience across kernels, subgraphs and whole models, with evaluations spanning CUDA, OpenCL and RVV backends.

- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**. Ant Group / ZJU · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.18083v1)] [[Code](https://github.com/areal-project/AReaL-RSI)] [[Notes](docs/catalog.en.md#areal-rsi-kernels)]<br>
  `External Agent` `Harness Evolution` `Memory` — Coordinates kernel researchers through a leader and conditional memory that preserves findings’ provenance and applicability. Evidence reviews revise roles, knowledge and skills between campaigns, with parallel-coordination comparisons on seven KernelBench tasks.

- **AscendEvolve — Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**. SLAI · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.27588v1)] [[Notes](docs/catalog.en.md#ascendevolve)]<br>
  `Search & Evolution` `Memory` — Combines version-checked platform evidence with task-local empirical lessons for Ascend C search. Each trial records contextual verdicts about retrieved hardware mechanisms, which filter later evidence and guide repair or recombination across a 53-operator evaluation.

- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**. Huawei · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.31034v1)] [[Project](https://gitcode.com/cann/cannbot-skills)] [[Artifacts](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)] [[Notes](docs/catalog.en.md#cannbot-cake)]<br>
  `External Agent` `Memory` `Harness Evolution` — Combines adaptive DSL routing with separate Ascend kernel-generation and evolution modes. Versioned execution experience enters CAKE Book, and CI evidence drives proposed routing, skill and repair updates that are reviewed before reuse.

- **EAT — Evolving Agent Teams**. UC Berkeley · <a href="https://neurips.cc/virtual/2026/poster/153181"><img src="assets/venues/neurips-2026.svg" alt="NeurIPS ’26" height="20" align="absmiddle"></a> · 2026-10. [[Paper](https://arxiv.org/abs/2610.36848v1)] [[Code](https://github.com/caoshiyi/EAT)] [[Notes](docs/catalog.en.md#evolving-agent-teams)]<br>
  `External Agent` `Harness Evolution` `Memory` — A supervisor diagnoses kernel-search plateaus and restructures agent roles, coordination and knowledge organization. A persistent learning document, evolution history and kernel artifacts ground each new team in earlier discoveries, helping it continue beyond local optima.

- **Organon : From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery**. Huawei · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.33046v1)] [[Code](https://github.com/cheikh025/Organon)] [[Notes](docs/catalog.en.md#organon)]<br>
  `External Agent` `Memory` `Search & Evolution` `Harness Evolution` — Revises the agent's selection, variation, diagnostics and coordination during kernel search, preserving candidate populations, lineages and execution history across runtime replacements. Four KernelBench experiments and revision traces examine this adaptation within an ongoing task.

- **RNGD Kernel Loop — A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**. Fluidstack · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.38329v1)] [[Artifacts](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)] [[Notes](docs/catalog.en.md#rngd-kernel-loop)]<br>
  `Memory` `Search & Evolution` — Builds RNGD Rust-DSL knowledge from checked documentation, microbenchmarks and compiler errors. Design Trees retain whole-kernel alternatives and accepted changes, with repeated device comparisons guiding three Gemma decode-kernel optimizations over a 12-day run.

- **Skill∞: Recursive Self-Improvement for Agent Skill Optimization**. NUS / CityU · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.35434v1)] [[Artifacts](https://github.com/taowangcheng/Skill-Infinity)] [[Notes](docs/catalog.en.md#skill-infinity)]<br>
  `External Agent` `Memory` `Harness Evolution` — Encodes kernel optimization as an editable skill and uses the same agent-led procedure to improve both task skills and the meta-skill. Execution traces, independent reviews and adaptive budget allocation guide revisions reused in subsequent optimization.

- **AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**. HKUST / Ant Group · arXiv · 2026-09. [[Paper](https://arxiv.org/abs/2609.35140v1)] [[Code](https://github.com/areal-project/AReaL-TIK)] [[Notes](docs/catalog.en.md#areal-tik)]<br>
  `External Agent` `Search & Evolution` — Links implementations, modifications and verification evidence in an optimization IR for coupled RL rollout/update kernels. Retained intermediates support further search, while bitwise-agreement and latency requirements govern promotion, with validation extending to end-to-end PPO/GRPO training.

- **Dream-RSI: Recursive Self-Improvement through Evolving Worlds**. Google / UMD · arXiv · 2026-09. [[Paper](https://arxiv.org/abs/2609.14858v2)] [[Code](https://github.com/google-research/dream-rsi)] [[Notes](docs/catalog.en.md#dream-rsi)]<br>
  `External Agent` `Memory` `Search & Evolution` `Harness Evolution` — Reuses kernel discovery trees as replay environments to improve branching, concurrency and stopping policies before redeploying them online. Four KernelBench experiments compare both achieved kernel performance and the number of generations required for discovery.

- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**. ICT CAS / UCAS · arXiv · 2026-09. [[Paper](https://arxiv.org/abs/2609.33074v2)] [[Code](https://github.com/kcxain/KernelZero)] [[Notes](docs/catalog.en.md#kernelzero)]<br>
  `Parameter Learning` — Alternately trains a Torch-module Proposer and a CUDA/Triton Coder, generating new tasks from the Coder’s current weaknesses. Correctness-aware GRPO introduces performance optimization once correctness is reliable, forming a capability-aligned, evolving curriculum.

- **SAGE — From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**. Fudan / Huawei · arXiv · 2026-09. [[Paper](https://arxiv.org/abs/2609.35568v1)] [[Notes](docs/catalog.en.md#sage)]<br>
  `External Agent` `Memory` — Assigns memory credit according to whether retrieved experience is actually adopted and improves execution. Repeatedly useful rules are abstracted into bounded resident memory, reducing retrieval overhead and carrying guidance across data-scarce NPU synthesis tasks.

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. CityU / Huawei · arXiv · 2026-08. [[Paper](https://arxiv.org/abs/2608.25570v1)] [[Notes](docs/catalog.en.md#kope)]<br>
  `Memory` — Retrieves decisions, execution outcomes and branching experience from a graph under a fixed context budget. This guides later kernel-optimization steps and tasks, while cross-hardware experiments expose trade-offs between broader task coverage and target-platform speed.

- **AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**. CityU · arXiv · 2026-07. [[Paper](https://arxiv.org/abs/2607.26661v3)] [[Notes](docs/catalog.en.md#agenticcann)]<br>
  `Built-in Agent` `Search & Evolution` — Uses a curated six-level knowledge hierarchy to establish feasible Ascend C implementations, then adapts algorithmic and implementation mutations to each search phase. Compilation, numerical accuracy and timing feedback select candidates for continued performance refinement.

- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**. SII / SJTU · arXiv · 2026-06. [[Paper](https://arxiv.org/abs/2606.16497v3)] [[Code](https://github.com/GAIR-NLP/daVinci-kernel)] [[Notes](docs/catalog.en.md#davinci-kernel)]<br>
  `Parameter Learning` `Memory` — Jointly trains skill selection, CUDA/Triton generation and summarization agents sharing one backbone. Successful trajectories become reusable skills only after execution confirms repeatable speedups, coupling model improvement with a dynamically evolving optimization library.

- **Kernel Forge: An Agent Harness for LLM-based Generation and Optimization of CUDA Kernels**. UMich · arXiv · 2026-06. [[Paper](https://arxiv.org/abs/2607.24762v1)] [[Code](https://github.com/TheJoshBrod/KernelForge)] [[Notes](docs/catalog.en.md#kernel-forge)]<br>
  `Built-in Agent` `Search & Evolution` — Captures operator shapes, strides and inputs from unmodified PyTorch models, then uses correctness-gated MCTS and parent lineages to refine CUDA kernels. Runtime-signature dispatch exports accepted replacements back into model execution.

- **MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**. AWS / UBC · arXiv · 2026-06. [[Paper](https://arxiv.org/abs/2607.20501v1)] [[Notes](docs/catalog.en.md#mkevolve)]<br>
  `Search & Evolution` — Co-evolves complex PyTorch modules’ decomposition and the kernels implementing each submodule. Splitting, fusion and performance-scored beam search reuse independently verified subkernels, making composed implementations swappable and tracing correctness or performance changes to individual parts.

- **AKO4X: Campaign-based kernel optimization with optional harness co-evolution**. TLAIC · Project · 2026-05. [[Code](https://github.com/TongmingLAIC/AKO4X)] [[Write-up](https://tongminglaic.github.io/AKO/)] [[Project](https://github.com/TongmingLAIC/AKO4ALL)] [[Notes](docs/catalog.en.md#ako4x)]<br>
  `External Agent` `Search & Evolution` `Harness Evolution` — Provides isolated rounds for sustained single-kernel campaigns, passing an accumulated archive to fresh child agents. An optional, evidence-gated mode lets agents propose knowledge, template and tool revisions for master review before activation in later rounds.

- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**. ZGC Academy / CAS · <a href="https://aclanthology.org/2026.emnlp-main.531/"><img src="assets/venues/emnlp-2026.svg" alt="EMNLP ’26" height="20" align="absmiddle"></a> · 2026-05. [[Paper](https://arxiv.org/abs/2605.29734v2)] [[Notes](docs/catalog.en.md#htam)]<br>
  `Built-in Agent` `Memory` — Uses a two-level experience graph to connect coarse optimization directions, detailed local strategies and transitions between kernel states. Execution feedback updates the graph, guiding coarse-to-fine action selection and concrete CUDA edits from the current optimization history.

- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**. CUHK / Huawei · arXiv · 2026-05. [[Paper](https://arxiv.org/abs/2605.30359v2)] [[Notes](docs/catalog.en.md#kernel-foundry-experts)]<br>
  `Search & Evolution` `Memory` — Combines expert-guided retrieval and diagnosis with multi-island kernel evolution. A centralized experience library captures reusable optimization lessons for later candidates, while structured execution feedback and anti-cheating checks guide search toward genuine kernel-level improvements.

- **SkillEvolver: Skill Learning as a Meta-Skill**. BJTU / Tsinghua · arXiv · 2026-05. [[Paper](https://arxiv.org/abs/2605.10500v1)] [[Code](https://github.com/THU-AICosmos/skillevolver)] [[Notes](docs/catalog.en.md#skillevolver)]<br>
  `External Agent` `Memory` `Harness Evolution` — Authors, deploys and revises kernel-optimization skills using failures from agents that actually consume them. Fresh-agent audits check overfitting and silent skill bypass, while kernel experiments measure improvements through correctness-weighted speed rather than workflow accuracy.

- **AdaExplore: Failure-Driven Adaptation and Diversity-Preserving Search for Efficient Kernel Generation**. CMU / UW · <a href="https://cmu-l3.github.io/colm-2026/"><img src="assets/venues/colm-lla-workshop-2026.svg" alt="COLM LLA Workshop ’26" height="20" align="absmiddle"></a> · 2026-04. [[Paper](https://arxiv.org/abs/2604.16625v3)] [[Code](https://github.com/StigLidu/AdaExplore)] [[Project](https://stiglidu.github.io/AdaExplore/)] [[Notes](docs/catalog.en.md#adaexplore)]<br>
  `Built-in Agent` `Memory` `Search & Evolution` — Distills compilation and runtime failures on synthetic tasks into cross-task rule memory, then alternates local refinement and structural regeneration in tree search. Memory/search ablations and cross-GPU transfer tests examine how reused experience improves Triton kernel optimization.

- **Ave: Guiding Agentic GPU Optimization Using Data-Flow Invariants**. CausalFlow / HKUST · <a href="https://doi.org/10.1145/3830418.3843902"><img src="assets/venues/sosp-2026.svg" alt="SOSP ’26" height="20" align="absmiddle"></a> · 2026-04. [[Paper](https://arxiv.org/abs/2604.18616v2)] [[Notes](docs/catalog.en.md#ave)]<br>
  `External Agent` `Search & Evolution` `Harness Evolution` `Memory` `Evaluation Feedback` — Combines data-flow invariants with a planner whose prompt is revised after each measured optimization round using textual critiques. The updated prompt guides subsequent transformations, while static checks constrain semantic errors and ablations test the contribution of prompt adaptation.

- **CuTeGen: An LLM-Based Agentic Framework for Generation and Optimization of High-Performance GPU Kernels using CuTe**. U of T / Standard Kernel · arXiv · 2026-04. [[Paper](https://arxiv.org/abs/2604.01489v2)] [[Code](https://github.com/taratt/cutegen)] [[Notes](docs/catalog.en.md#cutegen)]<br>
  `Built-in Agent` `Search & Evolution` `Evaluation Feedback` — Builds a generate–validate–patch loop around CuTe kernels, delaying profiling feedback until after structural optimization. Evaluates 209 KernelBench tasks and feedback-timing ablations to study how representation and performance diagnostics affect iterative kernel optimization.

- **AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**. RightNow AI · arXiv · 2026-03. [[Paper](https://arxiv.org/abs/2603.21331v1)] [[Code](https://github.com/RightNow-AI/autokernel)] [[Notes](docs/catalog.en.md#autokernel)]<br>
  `External Agent` `Search & Evolution` — Profiles model hotspots and ranks optimization work by runtime contribution, then retains validated Triton/CUDA edits through measure–keep/revert cycles. Five-stage correctness checks cover shapes, numerical stability, determinism and edge cases before candidate speedups are recorded.

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. NVIDIA · <a href="https://nips.cc/virtual/2026/poster/153311"><img src="assets/venues/neurips-2026.svg" alt="NeurIPS ’26" height="20" align="absmiddle"></a> · 2026-03. [[Paper](https://arxiv.org/abs/2603.24517v2)] [[Notes](docs/catalog.en.md#avo)]<br>
  `Search & Evolution` — Uses implementation lineage and execution feedback to mutate, repair and verify high-performance kernels. Long-horizon supervision redirects stalled searches, while preliminary cross-lineage sharing lets promising implementations inform other branches.

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. SJTU · <a href="https://proceedings.mlr.press/v306/zheng26h.html"><img src="assets/venues/icml-2026.svg" alt="ICML ’26" height="20" align="absmiddle"></a> · 2026-03. [[Paper](https://arxiv.org/abs/2603.10846v1)] [[Project](https://evokernel.zhuo.li/)] [[Notes](docs/catalog.en.md#evokernel)]<br>
  `Memory` — Learns different memory-retrieval values for cold-start drafting and performance refinement, updating Q-values from execution feedback. Experience shared across Ascend C operator tasks helps select phase-appropriate examples and strategies for later synthesis.

- **Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**. Shanghai AI Lab / Fudan · arXiv · 2026-03. [[Paper](https://arxiv.org/abs/2603.28342v2)] [[Artifacts](https://github.com/sgl-project/sglang/pull/20778)] [[Notes](docs/catalog.en.md#kernel-smith)]<br>
  `Built-in Agent` `Search & Evolution` `Parameter Learning` — Combines quality-diversity kernel search with compilation, correctness and performance feedback. A separate SFT/RL recipe learns from high-gain, correctness-preserving revisions to strengthen local edits within the evolutionary loop, with NVIDIA Triton and MetaX Maca evaluations.

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. Meta · Project · Blog 2026-03. [[Code](https://github.com/meta-pytorch/KernelAgent)] [[Blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[Notes](docs/catalog.en.md#kernelagent)]<br>
  `Built-in Agent` `Memory` — Coordinates Triton optimization agents through hardware profiling and structured reflections on edits, performance and failures. Reflections are shared across rounds within a task, letting subsequent agents revise optimization directions using accumulated diagnostics.

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. Beihang / Zhejiang Lab · arXiv · 2026-03. [[Paper](https://arxiv.org/abs/2603.10085v3)] [[Code](https://github.com/0satan0/KernelMem)] [[Notes](docs/catalog.en.md#kernelclaw)]<br>
  `Built-in Agent` `Memory` — Combines static expert knowledge with dynamic memory of repairs, optimizations and failures. Planning agents consult the task-local trajectory across rounds to avoid repeating ineffective changes, coordinating correctness repair with GPU-kernel performance tuning.

- **KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**. Intel · <a href="https://proceedings.mlr.press/v306/wiedemann26a.html"><img src="assets/venues/icml-2026.svg" alt="ICML ’26" height="20" align="absmiddle"></a> · 2026-03. [[Paper](https://arxiv.org/abs/2603.12440v2)] [[Code](https://github.com/intel/kernelfoundry)] [[Notes](docs/catalog.en.md#kernelfoundry-isl)]<br>
  `Search & Evolution` `Harness Evolution` — Combines MAP-Elites diversity search, prompt evolution from search trajectories and template-parameter tuning. Intel SYCL and NVIDIA CUDA experiments adapt candidates to inputs and hardware while preserving diverse implementations.

- **CUDA Agent: Large-Scale Agentic RL for High-Performance CUDA Kernel Generation**. ByteDance / Tsinghua AIR · arXiv · 2026-02. [[Paper](https://arxiv.org/abs/2602.24286v1)] [[Project](https://cuda-agent.github.io/)] [[Artifacts](https://github.com/BytedTsinghua-SIA/CUDA-Agent)] [[Notes](docs/catalog.en.md#cuda-agent)]<br>
  `Parameter Learning` `Search & Evolution` — Trains a multi-turn CUDA optimization agent in a skill-guided compile, verify and profile environment. Staged agentic RL learns from repeated tool interaction, with execution rewards separating valid gains over eager and torch.compile baselines.

- **Dr. Kernel: Reinforcement Learning Done Right for Triton Kernel Generations**. HKUST / TikTok · arXiv · 2026-02. [[Paper](https://arxiv.org/abs/2602.05885v2)] [[Code](https://github.com/hkust-nlp/KernelGYM)] [[Notes](docs/catalog.en.md#dr-kernel)]<br>
  `Parameter Learning` `Evaluation Feedback` — Trains multi-turn Triton optimization policies in KernelGYM, using TRLOO for turn-level credit assignment and profiling-based rewards and rejection sampling to discourage low-impact optimization. Ablations separate verification reliability, training stability and the ability to improve through serial refinement.

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. UC Berkeley · arXiv · 2026-02. [[Paper](https://arxiv.org/abs/2602.19128v2)] [[Code](https://github.com/caoshiyi/K-Search)] [[Notes](docs/catalog.en.md#k-search)]<br>
  `Built-in Agent` `Model Guidance` `Search & Evolution` — Calibrates a task-local intrinsic world model from executed kernels, revising beliefs and frontier priorities used by subsequent planning. Separating algorithmic plans from local implementation supports non-monotonic exploration on complex GQA, MLA and MoE kernels.

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. NVIDIA / UC Berkeley · arXiv · 2026-02. [[Paper](https://arxiv.org/abs/2602.14293v1)] [[Code](https://github.com/NVlabs/KernelBlaster)] [[Notes](docs/catalog.en.md#kernelblaster)]<br>
  `Built-in Agent` `Memory` — Accumulates CUDA performance states, code transformations and measured outcomes in a persistent knowledge base. Later tasks retrieve these records to update optimization strategies in context, enabling experience reuse across kernels and GPU generations.

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. Meta · <a href="https://ieeexplore.ieee.org/abstract/document/11617429"><img src="assets/venues/isca-2026.svg" alt="ISCA ’26" height="20" align="absmiddle"></a> · 2025-12. [[Paper](https://arxiv.org/abs/2512.23236v4)] [[Blog](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[Notes](docs/catalog.en.md#kernelevolve)]<br>
  `Memory` `Search & Evolution` — Persists kernel-search nodes and diagnostics to guide optimization across heterogeneous accelerators. The official technical report additionally describes distilling successful strategies into skills for later sessions, while the paper evaluates operator and production recommendation workloads.

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. Stanford / AWS · <a href="https://proceedings.mlsys.org/paper_files/paper/2026/hash/0f8426558905746fc38da5e335700aec-Abstract-Conference.html"><img src="assets/venues/mlsys-2026.svg" alt="MLSys ’26" height="20" align="absmiddle"></a> · 2025-11. [[Paper](https://arxiv.org/abs/2511.15915v2)] [[Code](https://github.com/zhang677/AccelOpt)] [[Project](https://ppl.stanford.edu/accelopt.html)] [[Notes](docs/catalog.en.md#accelopt)]<br>
  `Built-in Agent` `Memory` — Compares executed slow–fast kernel pairs to distil reusable optimization strategies into persistent memory. Later tasks retrieve this experience to guide new candidates, with cumulative-memory effects evaluated on NKIBench for AWS Trainium.

- **CudaForge: An Agent Framework with Hardware Feedback for CUDA Kernel Optimization**. UMN · arXiv · 2025-10. [[Paper](https://arxiv.org/abs/2511.01884v2)] [[Code](https://github.com/OptimAI-Lab/CudaForge)] [[Notes](docs/catalog.en.md#cudaforge)]<br>
  `Built-in Agent` `Search & Evolution` `Evaluation Feedback` — Separates CUDA generation from diagnosis with Coder and Judge agents. Correctness checks precede Nsight Compute profiling, whose metrics become focused bottleneck feedback. Later rounds retain the previous kernel and latest guidance, selecting the fastest correct candidate.

- **EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**. CityU · arXiv · 2025-10. [[Paper](https://arxiv.org/abs/2510.03760v2)] [[Project](https://github.com/pgg3/EvoEngineer)] [[Notes](docs/catalog.en.md#evoengineer)]<br>
  `Search & Evolution` — Starts from supplied C++/CUDA implementations, maintaining a performance-scored population and selecting mutation branches through layered traversal. Experiments on 91 deep-learning operators compare correctness, speedup and token cost under controlled per-task search budgets.

- **ReGraphT — From Large to Small: Transferring CUDA Optimization Expertise via Reasoning Graph**. ICT CAS · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/c4e40d310af1be55f2c0f32cb16a9a16-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-10. [[Paper](https://arxiv.org/abs/2510.19873v1)] [[Code](https://github.com/blacknickwield/ReGraphT)] [[Notes](docs/catalog.en.md#regrapht)]<br>
  `Memory` `Search & Evolution` — Organizes large-model CUDA optimization trajectories into a reusable reasoning graph that helps smaller models choose multi-step strategies. MCGS guides graph search with compilation, correctness and performance rewards, evaluating strategy transfer on CUDAEval and ParEval.

- **STARK: Strategic Team of Agents for Refining Kernels**. Meta / Duke · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/229608737599da1f292d4cf5a18c99f0-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-10. [[Paper](https://arxiv.org/abs/2510.16996v1)] [[Notes](docs/catalog.en.md#stark)]<br>
  `Built-in Agent` `Memory` `Search & Evolution` — Coordinates planning, coding and debugging agents around a persistent kernel-search tree. Span-grounded instructions and role-specific histories guide edits, while root throttling and failed-branch pruning use execution feedback to direct exploration beyond the latest candidate.

- **EoK — Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**. CityU · arXiv · 2025-09. [[Paper](https://arxiv.org/abs/2509.14265v1)] [[Code](https://github.com/Optima-CityU/Evolution_of_Kernels)] [[Notes](docs/catalog.en.md#eok)]<br>
  `Built-in Agent` `Search & Evolution` — Extracts reusable optimization ideas from library-development history, then co-evolves ideas and RISC-V kernel populations through performance feedback. Retrieved RISC-V context guides parallel code exploration, addressing optimization on platforms with limited reference implementations.

- **CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning**. Ornith · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/c94bbbef466ab1b2cfa100e41413b3a8-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-07. [[Paper](https://arxiv.org/abs/2507.14111v13)] [[Artifacts](https://github.com/ornith-ai/CUDA-L1)] [[Notes](docs/catalog.en.md#cuda-l1)]<br>
  `Memory` `Parameter Learning` — Couples self-generated, verified code with contrastive RL: execution scores update the policy and a bank of exemplars for later prompts. Comparing successful and unsuccessful variants supplies optimization hypotheses, tested under the revised timing protocol.

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**. UC Berkeley / Stanford · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-07. [[Paper](https://arxiv.org/abs/2507.19457v2)] [[Project](https://github.com/gepa-ai/gepa)] [[Artifacts](https://github.com/gepa-ai/gepa-artifact)] [[Notes](docs/catalog.en.md#gepa-kernels)]<br>
  `Harness Evolution` — Evolves kernel-generator prompts through reflection, selection and combination using compilation and execution feedback. Kernel experiments target AMD NPU vector utilization and NVIDIA CUDA performance.

- **Kevin: Multi-Turn RL for Generating CUDA Kernels**. Stanford / Cognition · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/86ba836d4c5dd859d795a172911745e2-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-07. [[Paper](https://arxiv.org/abs/2507.11948v1)] [[Blog](https://cognition.com/blog/kevin-32b)] [[Artifacts](https://huggingface.co/cognition-ai/Kevin-32B)] [[Notes](docs/catalog.en.md#kevin)]<br>
  `Parameter Learning` `Search & Evolution` — Trains reusable CUDA refinement policies from multi-turn trajectories, retaining kernels, reasoning summaries and execution feedback. Discounted future scores credit early revisions, and comparisons test whether training improves serial self-refinement beyond gains from independent parallel sampling.

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. Google DeepMind · arXiv · 2025-06. [[Paper](https://arxiv.org/abs/2506.13131v1)] [[Blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[Notes](docs/catalog.en.md#alphaevolve)]<br>
  `Built-in Agent` `Search & Evolution` — Applies evolutionary program search to Gemini training kernels, attention IR and Borg scheduling. The reported training integration links generated improvements back to the model underpinning the agent, providing a compute-feedback application with production evidence.

- **OpenEvolve: Evolutionary Metal attention-kernel discovery**. OpenEvolve · Project · Blog 2025-06. [[Code](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt)] [[Blog](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery)] [[Project](https://github.com/algorithmicsuperintelligence/openevolve)] [[Notes](docs/catalog.en.md#openevolve-metal)]<br>
  `Built-in Agent` `Search & Evolution` — Evolves Metal attention kernels through candidate archives and island populations, using numerical and performance feedback to choose parents. After evaluation fixes, the documented 25-iteration example’s best kernel remains 3.2% slower than the MLX baseline.

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. Stanford · <a href="https://proceedings.mlr.press/v267/zhang25at.html"><img src="assets/venues/icml-2025.svg" alt="ICML ’25" height="20" align="absmiddle"></a> · 2025-02. [[Paper](https://arxiv.org/abs/2502.02534v2)] [[Code](https://github.com/zhang677/PCL-lite)] [[Blog](https://zhang677.github.io/blog_md/aspl.html)] [[Notes](docs/catalog.en.md#aspl-agent)]<br>
  `Built-in Agent` `Memory` — Builds architecture-specific ML operator libraries by selecting, deduplicating and stratifying verified implementations into demonstrations for unsolved or new tasks, using functional correctness to screen reusable experience.

**Related applications:** [Anydev-Auto](docs/catalog.en.md#anydev-auto) · [Armil](docs/catalog.en.md#armil) · [AutoTango](docs/catalog.en.md#autotango) · [GEAK v5](docs/catalog.en.md#geak) · [GPU Speedrun](docs/catalog.en.md#gpu-speedrun) · [HyperInfraRSI](docs/catalog.en.md#hyperinfrarsi) · [P102-3GPU Qwen4](docs/catalog.en.md#p102-multi-agent-inference) · [RSI-Infra](docs/catalog.en.md#rsi-infra-cui) · [Spark RSI](docs/catalog.en.md#spark-rsi) · [ARSI · Infra](docs/catalog.en.md#arsi-infra) · [InfraRSI](docs/catalog.en.md#infrarsi) · [ResearchBoost-Agent](docs/catalog.en.md#researchboost-agent) · [Hyperloom](docs/catalog.en.md#hyperloom) · [CAKE · Compiler–Agent](docs/catalog.en.md#cake-compiler) · [Arbor](docs/catalog.en.md#arbor) · [kern](docs/catalog.en.md#kern)

<a id="compilers"></a>

## Compiler Optimization

- **AGEN-Compiler: An Agent-Assisted Meta-Compiler for Neural Network Accelerators**. Stanford / NVIDIA Research · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.29913v1)] [[Notes](docs/catalog.en.md#agen-compiler)]<br>
  `External Agent` `Search & Evolution` `Evaluation Feedback` — Uses coding agents to build reusable accelerator compiler components, then searches mappings for new workloads with a shared analytical core. On Gemmini, ResNet-18 averages 1.40× the speed of direct agent-written code. Expert-guided Trainium2 experiments demonstrate transfer to new shapes and models.

- **Agentic Compute Proofs**. WarpRomo · Project · 2026-12. [[Code](https://github.com/WarpRomo/agentic-compute-proofs)] [[Write-up](https://github.com/WarpRomo/agentic-compute-proofs/blob/6d4673173b8560fefffcce3d21fd60a8467e16d6/README.md)] [[Notes](docs/catalog.en.md#agentic-compute-proofs)]<br>
  `Search & Evolution` `Evaluation Feedback` — Combines numerical counterexample search, Lean proof revision and independent checking for compiler optimization. A new optimization-agent caller revises code from answers, but its two simulated counterexamples do not reproduce on the real NPU. Mathematical guarantees, device validation and feedback benefits are recorded separately.

- **KCert: A Verified Optimizing Compiler for GPU Kernels**. UT Austin · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.18795v1)] [[Notes](docs/catalog.en.md#kcert)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Lets agents search combinations of Rocq-proved MLIR passes, filtering invalid schedules before measuring and retaining fast candidates. Missing optimizations can be prototyped for benefit, proved and added to a cross-task pass library, carrying reusable correctness guarantees into later searches.

- **SNLIR: Can Repair Dependencies Guide Schedule Search in LLM-Assisted GPU Programming?** Youngstown State / Penn State · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.48983v1)] [[Notes](docs/catalog.en.md#snlir)]<br>
  `Search & Evolution` `Model Guidance` `Evaluation Feedback` — Tracks GPU schedule decisions and artifact dependencies in a structured IR, selectively repairing code after execution feedback and studying how to choose the next search step. Controlled results show that smaller repairs need not improve optimization, separating dependency information needed for repair from evidence needed to allocate GPU evaluations.

- **Conjugate Compilation: Self-Improving Agentic Co-Compilation for Speculative Decoding**. UCSD / MIT · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.25012v1)] [[Notes](docs/catalog.en.md#conjugate-compilation)]<br>
  `Search & Evolution` `Evaluation Feedback` — Searches cross-model compilation plans for shared draft–target execution, retaining plans and rewards in MCTS. Compiler diagnostics, kernel-level gates and paired full-round timings guide subsequent proposals, preventing isolated kernel improvements from determining which joint plans survive.

- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**. NVIDIA / CMU · arXiv · 2026-08. [[Paper](https://arxiv.org/abs/2608.12629v1)] [[Artifacts](https://github.com/flashinfer-ai/flashinfer/pull/4262)] [[Notes](docs/catalog.en.md#cake-compiler)]<br>
  `Search & Evolution` `Harness Evolution` — Co-evolves GPU kernels with a typed IR, lowering support and static verification rules. New kernel ports expose missing abstractions and failures, prompting compiler changes that pass corpus regression checks before supporting subsequent kernel searches.

- **QiMeng-NeuComBack: Self-Evolving Translation from IR to Assembly Code**. ICT CAS · <a href="https://proceedings.neurips.cc/paper_files/paper/2025/hash/f7b1906009df59a3a5b186c3b87f89ab-Abstract-Conference.html"><img src="assets/venues/neurips-2025.svg" alt="NeurIPS ’25" height="20" align="absmiddle"></a> · 2025-11. [[Paper](https://arxiv.org/abs/2511.01183v1)] [[Code](https://github.com/QiMeng-IPRC/QiMeng-NeuComBack)] [[Notes](docs/catalog.en.md#qimeng-neucomback)]<br>
  `Built-in Agent` `Harness Evolution` — Distills LLVM-IR-to-assembly debugging traces into revised compilation prompts across batches, then uses the selected prompt for generation and iterative optimization. Held-out programs, cross-dataset transfer and two instruction sets test how prompt evolution improves neural compilation.

- **REASONING COMPILER: LLM-Guided Optimizations for Efficient Model Serving**. UCSD · <a href="https://nips.cc/virtual/2025/poster/120162"><img src="assets/venues/neurips-2025.svg" alt="NeurIPS ’25" height="20" align="absmiddle"></a> · 2025-06. [[Paper](https://arxiv.org/abs/2506.01374v5)] [[Code](https://github.com/Anna-Bele/REASONING_COMPILER)] [[Notes](docs/catalog.en.md#reasoning-compiler)]<br>
  `Built-in Agent` `Search & Evolution` — Proposes TVM schedules from current programs and ancestor transformation histories, reusing prefixes through cost-model-guided MCTS. Selected candidates undergo hardware measurement, with results retained in tuning state and the database for subsequent search and stopping decisions.

<a id="training"></a>

## Training Systems

- **AutoTango**. zhouhuaman · Project · 2026-12. [[Code](https://github.com/zhouhuaman/AutoTango)] [[Write-up](https://github.com/zhouhuaman/AutoTango/blob/eb68715f69656320f26746e2f2d066db56129762/README.md)] [[Notes](docs/catalog.en.md#autotango)]<br>
  `Memory` `Search & Evolution` `Model Guidance` `Evaluation Feedback` — Organizes Ascend training execution optimization around unified IR, layered verification and evidence-tiered memory, with extensions to serving and online RL. Simulation and optional execution interception screen candidates, while separate hardware receipts calibrate models. Multi-generation search and reports are public, but some raw measurement receipts are missing.

- **ENIGMA: Equivalent but Non-Isomorphic Computational Graphs for Model Training Acceleration -- LLM-Guided Optimization of Step Time, Peak Memory, and Numerical Error**. NYIT · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.38482v1)] [[Notes](docs/catalog.en.md#enigma-training)]<br>
  `Search & Evolution` `Evaluation Feedback` — Guides LLM search for equivalent training-update graphs by changing dependencies, layouts and tensor lifetimes across forward, backward and optimizer computation. Full-state error, memory and whole-step timing gate candidates. Across six model families and 83 timed comparisons on one RTX A6000, median speedup over compiled baselines is 1.408×.

- **GPU Speedrun: Automated GPU Experiment Loops for Coding Agents**. bangzhehuang · Project · 2026-12. [[Code](https://github.com/bangzhehuang/gpu-speedrun)] [[Write-up](https://github.com/bangzhehuang/gpu-speedrun/blob/b14186b8beb6b5ad12de6b9955d2fa311d59e443/README.md)] [[Artifacts](https://github.com/bangzhehuang/modded-nanogpt/tree/fc772cfb7ba811c417d8c83e88ffb8defc417359/records/track_1_short/2026-12-13_H100Kernels)] [[Notes](docs/catalog.en.md#gpu-speedrun)]<br>
  `External Agent` `Search & Evolution` `Evaluation Feedback` — Moves per-candidate reasoning out of the experiment loop: a coding agent designs implementation families while scripts generate, check, time and mutate variants. Selected kernels and schedules are jointly retested in full training. A public nanoGPT case reports 5.07% less mean training time on the same 8×H100 node.

- **HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training**. PCL / Huawei · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.05885v1)] [[Notes](docs/catalog.en.md#hyperinfrarsi)]<br>
  `Memory` `Harness Evolution` `Evaluation Feedback` — Retains training code and configuration gains only after fixed-work complete-update timing, numerical checks and dispatch verification. Versioned procedures and executable checks carry experience forward, with frozen-suite comparisons testing whether repository revisions improve later model bring-up.

- **IterSim: Rethinking Training Simulation in the Agent Era**. WILL / Tsinghua · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.21875v1)] [[Notes](docs/catalog.en.md#itersim)]<br>
  `External Agent` `Memory` `Model Guidance` `Evaluation Feedback` — Provides single-GPU feedback for agent-driven distributed-training tuning, reusing kernel measurements or link parameters according to each edit and using error bounds to guide profiling and validation. A real 32-GPU experiment tests how evaluator turnaround affects search progress, beyond simulation accuracy alone.

- **NumericBridge: Mitigating Numerical Discrepancies in Existing GPU and NPU Stacks at Scale**. CUHK-Shenzhen / SLAI · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.41334v1)] [[Code](https://github.com/FreedomIntelligence/NumericBridge)] [[Project](https://numericbridge.com/)] [[Notes](docs/catalog.en.md#numericbridge)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Iteratively diagnoses and repairs GPU/NPU numerical discrepancies on locked native workloads across inference, SFT and RL. Agents retrieve shared cases and test changes individually. Focused regression checks precede full-workload verification, and maintainers review community findings before later investigations retest them.

- **RedRSI-RL: Recursive Self-Improvement of Post-Training Infrastructure via Memory-Driven Evolving Workflows and Runtime Co-Design**. Xiaohongshu / SJTU · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.18215v1)] [[Code](https://github.com/redai-studio/RedRSI-RL)] [[Write-up](https://github.com/redai-studio/RedRSI-RL/blob/ad8ba7bac6747e849553eeb49ab87dcdd6450c6e/README.md)] [[Notes](docs/catalog.en.md#redrsi-rl)]<br>
  `External Agent` `Memory` `Search & Evolution` `Harness Evolution` — Combines post-training experience with a mutable workflow DAG, adapting agent scopes and search stages from GPU waiting, patch conflicts and verification feedback. Isolated worktrees, tiered checks and a companion Relax live-tuning interface jointly improve training, rollout and synchronization, retaining useful experience for later runs.

- **RSI-CCL: Cognitive Multi-Agent Synthesis with Gated Recursive Self-Improvement for Heterogeneous Collective Communication**. Zhiyuan-Kang · Project · 2026-12. [[Code](https://github.com/Zhiyuan-Kang/RSI-CCL)] [[Write-up](https://github.com/Zhiyuan-Kang/RSI-CCL/blob/1a8ca902d5a55711e287ae97ecd511a6283c5fa7/README.md)] [[Notes](docs/catalog.en.md#rsi-ccl)]<br>
  `Built-in Agent` `Memory` `Search & Evolution` `Evaluation Feedback` — Uses an inner multi-role search to synthesize AllGather/AllReduce schedules from symbolic checks and optional SimAI/ns-3 replay. An outer loop distills trajectories into scoped strategy cards, with isolated criticism, paired gates and leave-one-out pruning before later reuse. Public code includes model-provider and offline modes.

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. InfraRSI Team · arXiv · 2026-11. [[Paper](https://arxiv.org/abs/2611.11558v1)] [[Code](https://github.com/TokenRhythm/InfraRSI)] [[Notes](docs/catalog.en.md#infrarsi)]<br>
  `Memory` `Search & Evolution` `Model Guidance` — Jointly searches distributed-training configurations, kernels and communication choices. Runtime, OOM and verification feedback revise online priors and time/memory models, while a cross-hardware experience bank guides subsequent trials under a frozen workload contract.

- **ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**. DAGroup-PKU · Project · 2026-10. [[Code](https://github.com/DAGroup-PKU/ResearchBoost-Agent)] [[Blog](https://ydove0324.github.io/hx_resume/blog/researchboost/)] [[Write-up](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)] [[Notes](docs/catalog.en.md#researchboost-agent)]<br>
  `External Agent` `Search & Evolution` `Evaluation Feedback` — Provides sustained training-code optimization campaigns under a frozen judge. Agents profile hotspots, refine the best retained implementation and independently recheck final candidates, with persistent run evidence, resumable sessions and community integrations across real training workloads.

**Related applications:** [Armil](docs/catalog.en.md#armil) · [DeciTrain](docs/catalog.en.md#decitrain)

<a id="scheduling"></a>

## Resource Scheduling

- **Apple GPU Mutex for RSI**. WindChimeRan · Project · 2026-12. [[Code](https://github.com/WindChimeRan/apple_gpu_mutex_for_rsi)] [[Write-up](https://github.com/WindChimeRan/apple_gpu_mutex_for_rsi/blob/f54a3514a88a293d2bf2f66814ed6bf3b2b3462a/README.md)] [[Notes](docs/catalog.en.md#apple-gpu-mutex-for-rsi)]<br>
  `Harness Evolution` `Evaluation Feedback` — Serializes Metal kernel and serving measurements across coding agents sharing one Apple Silicon GPU. Shared status and logs show what is being tested, why and when the device is expected to free up. Serving ports and process groups are isolated per run. The project documents a vLLM-Metal smoke check.

- **DeciTrain: Scheduling Decentralized LLM Training with Specialized Decision Models**. ZJU · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.28692v1)] [[Notes](docs/catalog.en.md#decitrain)]<br>
  `Memory` `Evaluation Feedback` — Selects training placements and parallel settings on heterogeneous GPU clusters. Matched replays of equal work under comparable load update the rules for invoking and following the decision model. On an eight-node cluster, mean completion time falls by 15.5% and 13.0% against the strongest baselines on communication-heavy and dynamic workloads, respectively.

- **RSI-Scale: Evolving Agentic Data Synthesis Systems at Scale in Minutes**. ByteDance Seed / UVA · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.40527v1)] [[Notes](docs/catalog.en.md#rsi-scale)]<br>
  `Search & Evolution` `Model Guidance` `Evaluation Feedback` — Uses the serving model to rewrite its cluster’s admission, routing and prefill/decode scheduling code from CPU simulation diagnostics. Multi-island search retains historical policies, retests candidates on unseen arrival orders and switches them online with rollback. Evolution takes about 1.5–2.2 minutes per iteration.

- **Agentic CPU-GPU Scheduling for Heterogeneous AI Workloads**. Brown · arXiv · 2026-07. [[Paper](https://arxiv.org/abs/2607.22242v1)] [[Notes](docs/catalog.en.md#agentic-cpu-gpu-scheduling)]<br>
  `Built-in Agent` `Model Guidance` — Studies how measured feedback guides CPU/GPU placement of AI tools. A monitor updates latency estimates and probes moves and swaps under memory constraints, enabling the LLM to revise later decisions. Thirteen four-tool scenarios test this feedback-to-planning design.

**Related applications:** [AlphaEvolve · Infra](docs/catalog.en.md#alphaevolve)

<a id="evaluation"></a>

## Benchmarks

- **Ascend Qwen3.8 Inference RSI**. VinciJL · Project · 2026-12. [[Code](https://github.com/VinciJL/ascend-qwen38-infer-rsi)] [[Write-up](https://github.com/VinciJL/ascend-qwen38-infer-rsi/blob/5bf559c0e3d17622f41c1d5491e93c9645b9c166/README.md)] [[Notes](docs/catalog.en.md#ascend-qwen38-infer-rsi)]<br>
  `Evaluation Feedback` — Provides a fixed evaluator and retain/rollback protocol for Qwen3.8 inference optimization on two Ascend devices. Three throughput timings accompany correctness gates, constraining agents to engine, kernel and execution-configuration changes. The release contains baseline results and evaluator code, without agent optimization trajectories or the complete parent task package.

- **Ascend Qwen3.8 Training RSI**. VinciJL · Project · 2026-12. [[Code](https://github.com/VinciJL/ascend-qwen38-train-rsi)] [[Write-up](https://github.com/VinciJL/ascend-qwen38-train-rsi/blob/4d5f3348acdb48c9449b6c8a74f65766dda39f3f/README.md)] [[Notes](docs/catalog.en.md#ascend-qwen38-train-rsi)]<br>
  `Evaluation Feedback` — Provides a fixed workload, step-time feedback and independent-confirmation protocol for LoRA training-execution optimization on two Ascend devices. Agents may adjust operators, sharding and communication while preserving training mathematics and inputs. Baseline results and evaluation scripts are public, with eight-step measurements insufficient to establish long-run training equivalence.

- **Auto-KForge — Beyond Speedups: Capability, Correctness, and Coverage in Agentic Kernel Generation**. Gimlet Labs · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.15895v1)] [[Notes](docs/catalog.en.md#auto-kforge-analysis)]<br>
  `Evaluation Feedback` — Analyzes Auto-KForge's production kernel search through hardware-ceiling attainment, numerical contracts and shape coverage. Shared lineage and profiling guide revisions, while all-case correctness and geometric-mean timing constrain isolated-shape wins. Failure cases expose input-range and deployment problems hidden by large reported speedups.

- **C2A-Kernel-Bench: Benchmarking Continuous Kernel Evolution for CUDA-to-Ascend Migration**. ZJU / UCAS · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.44332v1)] [[Code](https://github.com/TinyTigerPan/C2A-Kernel-Bench)] [[Project](https://tinytigerpan.github.io/c2a-kernel-bench-web)] [[Notes](docs/catalog.en.md#c2a-kernel-bench)]<br>
  `Evaluation Feedback` — Starts from production CUDA/Triton operators and evaluates continued optimization after migration to one or four Ascend NPUs. Fixed budgets, best-candidate checkpointing and post-exit blind verification separate first correctness from later performance gains, with the top four models gaining another 2.41–4.05× on ultimately passed tasks.

- **The Exploration Cost of Feedback — Feedback Is Not a Free Lunch: The Exploration Cost of Auxiliary Information in Agentic Algorithm Discovery**. Georgia Tech / MSR · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.36306v1)] [[Notes](docs/catalog.en.md#feedback-exploration-cost)]<br>
  `Evaluation Feedback` — Studies how truthful diagnostics affect iterative search for simulated data-center workload, battery and cooling controllers. Across five models, the strongest 100-submission runs with sustained diagnostics explore fewer new dependencies and score lower. Fixed-history continuations show that detailed feedback can also restrict later exploration.

- **Guidance Agent for GPU Kernel Optimisation**. redbluetulip · Project · 2026-12. [[Code](https://github.com/redbluetulip/kernel-agent)] [[Write-up](https://github.com/redbluetulip/kernel-agent/blob/f2f811190a0e78cbc9bb0dd4729da46cea342ab2/README.md)] [[Notes](docs/catalog.en.md#guidance-agent-gpu-kernels)]<br>
  `Evaluation Feedback` — Forks a GDN kernel search from the same starting state to compare two one-time human prompts. Independent retests on an RTX 4060 Laptop GPU give a paired speed ratio of 1.304× across three interleaved blocks. The public repository includes search records and a CPU prototype.

- **Making Heterogeneity Count: Agentic Design-Space Exploration for AI and HPC Systems**. UIUC / ANL · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.39325v1)] [[Notes](docs/catalog.en.md#heterogeneity-agent-dse)]<br>
  `Evaluation Feedback` — Studies iterative LLM search over training, serving and AI–HPC resource allocations using a calibrated analytical evaluator with power, device and fabric constraints. Better modeling reduces the estimated same-generation heterogeneous advantage from 34% to 1.3%. A 118-run agent study separates feedback fidelity from search effectiveness.

- **HotSwap-Bench**. grandolantow · Project · 2026-12. [[Code](https://github.com/grandolantow/hotswap-bench)] [[Write-up](https://github.com/grandolantow/hotswap-bench/blob/1e767e1f5702919a6c16b3e558a6c2d4f8db1acb/README.md)] [[Notes](docs/catalog.en.md#hotswap-bench)]<br>
  `Evaluation Feedback` — Tests whether serving hot updates activate the intended code, preserve outputs and restore correctly. An external judge records transactions and independent execution evidence, while replay recomputes verdicts from journals. Mock negative controls and RSInfer adapters separate replay success, mechanism evidence and performance certification.

- **inferdiff**. SubaruNatsuki01 · Project · 2026-12. [[Code](https://github.com/SubaruNatsuki01/inferdiff)] [[Write-up](https://github.com/SubaruNatsuki01/inferdiff/blob/756ac2ea4019e00481afdbbadfede17bfd3430d1/docs/design.md)] [[Notes](docs/catalog.en.md#inferdiff)]<br>
  `Evaluation Feedback` — Provides numerical-regression feedback for inference optimization. Position-wise comparison uses full-logit hashes and noise thresholds calibrated across reference batch shapes to distinguish exact matches, approximate matches and threshold violations. The verdict can gate CI, and supported backends expose the first divergent module.

- **Inference Arena**. gowthamsundaresan · Project · 2026-12. [[Code](https://github.com/gowthamsundaresan/inference-arena)] [[Write-up](https://github.com/gowthamsundaresan/inference-arena/blob/7c28424a527a0f9a91e2c081e5323f781aa7294c/docs/research.md)] [[Notes](docs/catalog.en.md#inference-arena)]<br>
  `External Agent` `Evaluation Feedback` — Evaluates iterative inference optimization through five executable tasks. Fixed-traffic replays compare scheduling, KV routing and speculative decoding policies. Independent numerical and timing checks cover paged attention and MoE dispatch. Agent Swarm can carry candidate scores into subsequent search.

- **InfraMaint: Can Coding Agents Maintain Low-Resource AI Infrastructure?** SJTU / SII · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.20437v1)] [[Notes](docs/catalog.en.md#inframaint)]<br>
  `Evaluation Feedback` — Evaluates multi-turn repository-level improvement of the low-resource Ascend stack, using real-device checks, oracle edit locations and failure traces to diagnose feedback barriers. Tasks span compilers, frameworks and serving, covering repairs and features as well as performance optimization, so resolution rates are not speedups.

- **KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference**. ByteDance Seed / CUHK-Shenzhen · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.05286v2)] [[Code](https://github.com/bytedance/KACoBench)] [[Project](https://kacobench.github.io/)] [[Notes](docs/catalog.en.md#kacobench)]<br>
  `Evaluation Feedback` — Evaluates joint algorithm–kernel optimization through 203 model, module and local-operation cases. Public-input self-check provides quality and performance feedback, followed by separate-input evaluation and optional cheating review of selected candidates, studying iterative optimization under quality constraints.

- **KARSI-Corpus & KARSI-Bench**. err0r4eve3 · Project · 2026-12. [[Code](https://github.com/err0r4eve3/karsi-dataset)] [[Write-up](https://github.com/err0r4eve3/karsi-dataset/blob/b39177cea81279645bd0a07efcf6f356c1489243/README.md)] [[Notes](docs/catalog.en.md#karsi-bench)]<br>
  `Evaluation Feedback` — Publishes kernel optimization records with parent source, step verdicts and measurements across evaluator-calibration, multi-shape task and evolution tracks. Explicit origin labels separate autonomous agents from manual tuning and synthetic checks. Current tracks contain 240 calibration cases, 20 tasks and 1,169 evolution samples.

- **Kernel Agent Repro — An LLM Agent Optimizes Tensor Operators Using Hardware Feedback**. CUHK-Shenzhen · Project · 2026-12. [[Code](https://github.com/f-zhaoweiming/kernel-agent-repro)] [[Write-up](https://github.com/f-zhaoweiming/kernel-agent-repro/blob/78559502d90ea7d5188e3e4917da4fa0ede2971f/PROTOCOL.md)] [[Notes](docs/catalog.en.md#kernel-agent-repro)]<br>
  `Evaluation Feedback` — Replays kernel-agent lineage, device feedback and promotion decisions to check whether hardware observations reach the next request. Archives include 30 feedback links and separate screening, confirmation and final measurements. Both P800 refinement trajectories retain their starting implementations despite more elaborate candidates.

- **KernelRank: Benchmarking LLM Kernel Optimization for RSI Infrastructure across GPU, PPU, and NPU**. ZJU / Li Auto · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.24105v2)] [[Write-up](https://kernelrank.github.io/)] [[Notes](docs/catalog.en.md#kernelrank)]<br>
  `Evaluation Feedback` — Compares iterative kernel search across GPU, PPU and NPU under equal opportunities for device feedback. Histories retain failures and slower revisions, with the winner independently retested after 80 judged candidates. Request and token logs separate search progress from one-shot generation scores.

- **MARS — On the science of autonomous research and discovery I**. Meta / Princeton · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.15488v1)] [[Notes](docs/catalog.en.md#mars-kernel-analysis)]<br>
  `Evaluation Feedback` — Studies iterative Triton search for a fixed FP32 matmul on H100, comparing a Metropolis loop retaining the current program and reward with independent sampling and diversity prompts. Agent-cohort experiments separate search latency from compute cost and expose limited gains from adding agents once this task reaches the evaluation target.

- **RACER2: Proving AI Kernels Equivalent Across Hardware Vendors**. Northeastern / Amazon · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.32508v1)] [[Notes](docs/catalog.en.md#racer2)]<br>
  `Evaluation Feedback` — Checks cross-hardware equivalence of PTX, AMDGPU LLVM IR and Trainium NISA MLIR kernels through a shared symbolic graph. It proves 357 of 500 agent-generated NKI kernels equivalent and diagnoses 20 disagreements as constant-representation artifacts, clarifying how verification results can inform later repairs.

- **Revolta: A Multi-ISA Framework for Verifying Machine Learning Kernels**. Stanford / EPFL · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.14258v1)] [[Notes](docs/catalog.en.md#revolta)]<br>
  `Evaluation Feedback` — Provides a verification component for generated ML kernels across NVIDIA PTX, AMD ISA and Trainium NKI. Event graphs check synchronization and races, while shared expression lifting combines fast canonicalization with Lean proofs. Reusable rewrites reduce repeated verification cost and supply feedback for further kernel generation.

- **Robust-RSI: Fault Repair in Autonomous Model Training for Recursive Self-Improvement**. SJTU / Shanghai AI Lab · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.50976v1)] [[Code](https://github.com/SAIL-Research-Lab/Robust-RSI)] [[Notes](docs/catalog.en.md#robust-rsi)]<br>
  `Evaluation Feedback` — Uses independent behavioral probes to evaluate iterative training-pipeline edits, separating model-score gains from repaired implementation faults. Code-version lineage reveals discarded valid repairs and newly inherited faults. Training code carries forward, while model weights reset for each trial.

- **rocJITsu Kernel Check — Catching broken AMD GPU kernels without an AMD GPU**. DevManpreet5 · Project · 2026-12. [[Code](https://github.com/DevManpreet5/rocjitsu-kernel-check)] [[Write-up](https://github.com/DevManpreet5/rocjitsu-kernel-check/blob/d83c1fdf72a544f6c5f6343f866a766e59ef03f2/README.md)] [[Notes](docs/catalog.en.md#rocjitsu-kernel-check)]<br>
  `Evaluation Feedback` — Evaluates CPU-emulation screening before GEAK’s GPU acceptance. Output, buffer guards and races are compared with the original kernel to produce PASS/FAIL/UNCLEAR and return rejection reasons to the agent. Measurements support reduced GPU-check occupancy, with full agent campaigns and real AMD-device gains still unverified.

- **RowBench**. Row Major · Project · 2026-12. [[Code](https://github.com/rowmajor-labs/rowbench)] [[Write-up](https://github.com/rowmajor-labs/rowbench/blob/858da0c2fec1fc0df5edac5883647f438aedac3b/docs/technical-report-001.md)] [[Notes](docs/catalog.en.md#rowbench)]<br>
  `Evaluation Feedback` — Provides a callable machine-graded environment for autonomous kernel development across six operator families and 28 shapes. All shapes must pass correctness before comparison with fused/compiled PyTorch baselines. Published scoreboards and Triton examples currently establish baseline headroom and the validation protocol.

- **RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research**. UNC · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.12838v1)] [[Code](https://github.com/aiming-lab/RSI-Exam)] [[Project](https://rsi-exam.ai/)] [[Artifacts](https://huggingface.co/datasets/RSI-Exam/RSI-Exam-1.0)] [[Notes](docs/catalog.en.md#rsi-exam-infra)]<br>
  `Evaluation Feedback` — Tests iterative kernel optimization on paged ragged GQA decoding and variable-length GQA forward/backward. Agents retain or revert implementations using visible feedback, with hidden-input verification testing transfer. The public decode task uses isolated baseline-candidate-baseline timing and numerical gates.

- **RSI-Harness-Scheduler**. lirz2026 · Project · 2026-12. [[Code](https://github.com/lirz2026/RSI-Harness-Scheduler)] [[Write-up](https://github.com/lirz2026/RSI-Harness-Scheduler/blob/3f1ab081c649d7948f4d8a59fa913e0edb33c2f7/labs/README.md)] [[Notes](docs/catalog.en.md#rsi-harness-scheduler)]<br>
  `Evaluation Feedback` — Uses simulated resource sharing and a real CPU neural network to examine rule structure, observation windows and operator memory in bounded scheduler-harness evolution. Equal-candidate ablations still miss the 1% timeout target and show no stable generalization benefit from memory updates. Two CPU archives and separate selection checks are public.

- **RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement**. HKU / CUHK · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.23623v1)] [[Code](https://github.com/Novix-Lab/RSI-Index)] [[Notes](docs/catalog.en.md#rsi-index-infra)]<br>
  `Evaluation Feedback` — Includes 25 AI-kernel tasks in a broader RSI evaluation, retaining upstream numerical/performance contracts while isolating final grading from agent research environments. This entry covers only that Infra subset, emphasizing frozen submissions, execution environments and trajectory analysis rather than interpreting a cross-domain composite as kernel self-improvement capability.

- **RSI KV Cache**. WenjunKV24 · Project · 2026-12. [[Code](https://github.com/WenjunKV24/rsi-kv-cache)] [[Write-up](https://github.com/WenjunKV24/rsi-kv-cache/blob/fdf286f1dc722007c7c8bef6618871f98ff7ec12/rsi/README.md)] [[Notes](docs/catalog.en.md#rsi-kv-cache)]<br>
  `Evaluation Feedback` — Uses real Qwen3-14B cache pruning to test whether feedback improves later proposals. Task configurations reset while diagnostic/action statistics transfer, evaluated through frozen versions, attribution interventions and equal probe budgets. Later proposers beat the initial version, but handwritten rules perform better on the synthetic task family.

- **Silent Miscompilation and Prompt Injection in LLM-Based Compiler Optimization: A Case Study**. UGA · <a href="https://aics.site/AICS2027/program.html"><img src="assets/venues/aaai-aics-workshop-2027.svg" alt="AAAI AICS Workshop ’27" height="20" align="absmiddle"></a> · 2026-12. [[Paper](https://arxiv.org/abs/2612.19294v1)] [[Notes](docs/catalog.en.md#silent-miscompilation)]<br>
  `Evaluation Feedback` — Audits Alive2 as both a training reward and an output gate, showing that default loop bounds can accept incorrect rewrites as successful optimizations. Deeper checking and execution witnesses distinguish checker approval from correctness, exposing how unreliable feedback can overstate optimization capability.

- **SOCR: Applying CPU and Cluster Scheduling Strategies to Recursive Self-Improvement Workflow**. Tsinghua / Zhongguancun Lab · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.30126v1)] [[Notes](docs/catalog.en.md#socr)]<br>
  `Evaluation Feedback` — Studies GPU allocation for multi-round RSI workflows using fine-grained phase graphs, shared devices and warm engines. In a paired four-tenant simulation, critical-path prioritization and early preparation reduce both makespan and worst-tenant slowdown by 9.7% against a baseline with the same leases and caching.

- **SWE-KERNEL-BENCH: A Live Benchmark for GPU Kernel Generation**. IBM Research · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.21630v1)] [[Code](https://github.com/IBM/swe-kernel-bench)] [[Notes](docs/catalog.en.md#swe-kernel-bench)]<br>
  `Evaluation Feedback` — Uses optimized implementations from merged PRs as hidden performance targets instead of relying only on PyTorch eager. Explicitly compares GPU-free generation with iterative optimization under eight device-tool calls, using interleaved timing and full-workload checks to distinguish correctness from production-level performance.

- **VitaKernels: Unlocking Hidden Speedups in Scientific AI via Agentic GPU Kernel Optimization**. HKU / AbIntelli · arXiv · 2026-12. [[Paper](https://arxiv.org/abs/2612.22237v1)] [[Code](https://github.com/xinwuye/VitaKernels)] [[Notes](docs/catalog.en.md#vitakernels)]<br>
  `Evaluation Feedback` — Benchmarks iterative optimization of scientific-AI geometry, graph and tensor modules with structured input contracts, hidden-parameter tests and isolated native timing. Beyond final speedups, difficult-task trajectory analysis identifies how toolchain, interface and semantic errors obstruct search.

- **KernelScape — The Price of Control: An Empirical Study of Programming Representations and Profiling for LLM-Driven GPU Kernel Optimization**. U of T · arXiv · 2026-11. [[Paper](https://arxiv.org/abs/2612.39995v1)] [[Code](https://github.com/taratt/kernelscape)] [[Notes](docs/catalog.en.md#kernelscape)]<br>
  `Evaluation Feedback` — Compares Triton, CuTe, CUDA and PTX within a shared generation, repair and performance-feedback loop, controlling when profiling reaches later revisions. Across five models and 25 operators, immediate profiling is not universally helpful. Its effect depends on representation and model capability.

- **OpenRSI-AI-Infra-Bench**. OpenRSI Foundation · Project · 2026-11. [[Code](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench)] [[Write-up](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench/blob/main/docs/how-it-works.md)] [[Project](https://openrsi.foundation/OpenRSI-AI-Infra-Bench/)] [[Notes](docs/catalog.en.md#openrsi-ai-infra-bench)]<br>
  `External Agent` `Evaluation Feedback` — Benchmarks SGLang-Omni throughput optimization across eight TTS/ASR tasks with fixed weights. Clean-image judges enforce quality, latency and streaming gates against a frozen baseline, while agents reuse verified runtime changes across rounds.

- **PallasBench: Can Agents Beat Expert TPU Kernels?** Google · arXiv · 2026-11. [[Paper](https://arxiv.org/abs/2612.31396v1)] [[Code](https://github.com/AI-Hypercomputer/accelerator-agents/tree/main/JAXBench)] [[Notes](docs/catalog.en.md#pallasbench)]<br>
  `Evaluation Feedback` — Uses expert Pallas implementations as baselines for 23 TPU workloads and 84 configurations. Candidates must be correct across every declared configuration before device speedups count. The accompanying MaxKernel loop connects planning, compilation, testing, autotuning and profiling through measured feedback.

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** ByteDance / Tsinghua AIR · arXiv · 2026-11. [[Paper](https://arxiv.org/abs/2611.24395v2)] [[Code](https://github.com/GenSI-THUAIR/RSIBench-Infra)] [[Project](https://rsibench-infra.github.io/)] [[Notes](docs/catalog.en.md#rsibench-infra)]<br>
  `Evaluation Feedback` — Benchmarks agent edits to training and inference stacks through independent deployment, quality constraints and end-to-end timing. The public Lite implementation covers five single-H200 inference tasks with OCI submissions and isolated verification.

- **AlignDiag: Stage-Aware Multi-Source Diagnosis for Cross-Hardware Training Migration**. SII / Fudan · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2612.25179v1)] [[Notes](docs/catalog.en.md#aligndiag)]<br>
  `Evaluation Feedback` — Provides diagnosis and verification feedback for cross-hardware training migration. Stage-specific rules distinguish numerical drift from faults. Joint replacements and individual withdrawals test downstream recovery, with GPU and NPU case studies covering multiple simultaneous faults.

- **AscendArena: Can Coding Agents Optimize Production-Grade NPU Kernels?** ECNU / Shenzhen Loop Area Institute · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2612.25206v1)] [[Project](https://ascend-arena.kernelhive.ai/)] [[Notes](docs/catalog.en.md#ascendarena)]<br>
  `Evaluation Feedback` — Lets agents optimize 101 maintained CANN operators using frozen references, bindings and cases. Iterative validity and profiling feedback guide repository-level patches. Joint aggregate and per-case speedup constraints expose regressions hidden by overall gains.

- **MetaKernelBench: Measuring GPU Kernel Knowledge Transfer Beyond Code**. Westlake / SJTU · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2610.05014v1)] [[Code](https://github.com/YIGE24/MetaKernelBench)] [[Project](https://yige24.github.io/MetaKernelBench)] [[Notes](docs/catalog.en.md#metakernelbench)]<br>
  `Evaluation Feedback` — Measures experience transfer between CuTe DSL and TIRx variants of the same problem, passing only distilled natural-language skills while withholding source implementations. Matched-budget solo comparisons reveal both gains and negative transfer from retained optimization knowledge.

- **RSI-Inference Bench: A Long-Horizon Benchmark for Self-Improving Inference Systems**. Apple / HKUST · Project · 2026-10. [[Code](https://github.com/apple-aiml-research/ml-rsi-inference-bench)] [[Write-up](https://github.com/apple-aiml-research/ml-rsi-inference-bench/blob/main/README.md)] [[Project](https://apple-aiml-research.github.io/ml-rsi-inference-bench/)] [[Notes](docs/catalog.en.md#rsi-inference-bench)]<br>
  `Evaluation Feedback` — Evaluates long-horizon coding agents on 37 real vLLM/SGLang tasks spanning model bring-up, inference optimization and performance-regression fixes. Separately verifies candidate source changes, reporting bring-up pass rates and correctness-gated speedups.

- **Stacking LLM Inference Optimizations: When Individual Speedups Fail to Combine**. U. Dhaka / BUP · arXiv · 2026-10. [[Paper](https://arxiv.org/abs/2612.29477v1)] [[Notes](docs/catalog.en.md#stacking-llm-inference)]<br>
  `Evaluation Feedback` — Measures 32 inference configurations and tests whether individual gains carry over to combinations, comparing backward elimination with budget-matched random search. Elimination finds the fastest measured setting in ten contexts using 10–15 trials. Held-out checks expose quality regressions that pass in-sample screening.

- **KernelBench-M — Measuring the Checker: Mutation Analysis for GPU-Kernel Benchmark Oracles**. NUS / NTU · arXiv · 2026-09. [[Paper](https://arxiv.org/abs/2609.22220v1)] [[Artifacts](https://huggingface.co/datasets/Elfsong/KernelBench-M)] [[Notes](docs/catalog.en.md#kernelbench-m)]<br>
  `Evaluation Feedback` — Injects faults into verified CUDA implementations and builds a detection matrix from independent, validity-gated witnesses. Audits the oracles used for optimization rewards, selects tests and checks held-out mutants, finding precision faults especially likely to evade the original checker.

- **OpenRSI Index: Infra Optimization Tasks**. OpenRSI Foundation · Project · 2026-09. [[Code](https://github.com/OpenRSI-Foundation/OpenRSI-Index)] [[Write-up](https://github.com/OpenRSI-Foundation/OpenRSI-Index/blob/main/RSI-Harness/README.md)] [[Notes](docs/catalog.en.md#openrsi-index-infra)]<br>
  `External Agent` `Evaluation Feedback` — Provides executable GEMM, fused cross-entropy and sparse-prefill tasks for agent-driven kernel optimization. RSI-Harness links candidate submissions, independent verifier feedback and round logs, enabling repeated optimization under task-specific correctness, workload and timing constraints.

- **Atrex-Bench — Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**. Alibaba · arXiv · 2026-07. [[Paper](https://arxiv.org/abs/2607.14541v1)] [[Notes](docs/catalog.en.md#atrex-aka)]<br>
  `External Agent` `Evaluation Feedback` — Builds a production-trace benchmark with 30 operators and 440 shapes, weighted by serving-time importance and compared with roofline ceilings. Its companion agent uses profiling and iteration memory, selectively masking history to escape stalled kernel searches.

- **AgentKernelArena: Generalization-Aware Benchmarking of GPU Kernel Optimization Agents**. AMD · <a href="https://neurips.cc/virtual/2026/poster/139376"><img src="assets/venues/neurips-2026.svg" alt="NeurIPS ’26" height="20" align="absmiddle"></a> · 2026-05. [[Paper](https://arxiv.org/abs/2605.16819v1)] [[Code](https://github.com/AMD-AGI/AgentKernelArena)] [[Write-up](https://github.com/AMD-AGI/AgentKernelArena/blob/43d3ef5b378f16a1fe61ca28dc2cd20c7b606656/docs/reference/release-notes.md#agentkernelarena-200)] [[Notes](docs/catalog.en.md#agentkernelarena)]<br>
  `Evaluation Feedback` — Benchmarks kernel-optimization agents that compile, profile and revise candidates, using independent checks and held-out shapes to measure generalization. Version 2.0.0 ships 418 kernel tasks and 52 end-to-end serving tasks. Kernel scores measure progress from a baseline toward a hidden roofline.

- **CUDAnalyst — Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**. Tsinghua · <a href="https://proceedings.mlr.press/v306/chong26b.html"><img src="assets/venues/icml-2026.svg" alt="ICML ’26" height="20" align="absmiddle"></a> · 2026-05. [[Paper](https://arxiv.org/abs/2605.26720v1)] [[Code](https://github.com/yuxuan-z19/cudanalyst)] [[Notes](docs/catalog.en.md#cudanalyst)]<br>
  `Evaluation Feedback` — Freezes CUDA kernel states and selectively varies debugger, analyzer and profiler feedback to attribute next-step planning decisions. Controlled generation-level interventions separate signal effects from trajectory drift, studying how self-evolving agents convert execution evidence into modification plans.

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. ELLIS Tübingen / MPI-IS · <a href="https://jeybird248.github.io/"><img src="assets/venues/icml-aiwild-workshop-2026.svg" alt="ICML AIWILD Workshop ’26" height="20" align="absmiddle"></a> · 2026-05. [[Paper](https://arxiv.org/abs/2607.20468v1)] [[Code](https://github.com/aisa-group/InferenceBench)] [[Notes](docs/catalog.en.md#inferencebench)]<br>
  `Evaluation Feedback` — Gives agents fixed time budgets to optimize runnable LLM serving across prefill, decode and concurrency objectives. Quality and integrity checks accompany end-to-end evaluation, while equal-budget simple-search baselines expose differences in exploration, deployment and measurement.

- **KernelBenchX: A Comprehensive Benchmark for Evaluating LLM-Generated GPU Kernels**. Tsinghua · arXiv · 2026-05. [[Paper](https://arxiv.org/abs/2605.04956v3)] [[Code](https://github.com/BonnieW05/KernelBenchX)] [[Notes](docs/catalog.en.md#kernelbenchx)]<br>
  `Evaluation Feedback` — Separates call success, strict correctness and performance on 176 Triton tasks using GPU-matched timing baselines. V3’s round analysis finds GEAK more effective at repair, with only a 1.000× median speed ratio among modified candidates correct in adjacent rounds. Historical transitions are public for feedback analysis.

- **SOL-ExecBench: Speed-of-Light Benchmarking for Real-World GPU Kernels Against Hardware Limits**. NVIDIA · <a href="https://nips.cc/virtual/2026/poster/139395"><img src="assets/venues/neurips-2026.svg" alt="NeurIPS ’26" height="20" align="absmiddle"></a> · 2026-03. [[Paper](https://arxiv.org/abs/2603.19173v1)] [[Code](https://github.com/NVIDIA/SOL-ExecBench)] [[Project](https://research.nvidia.com/benchmarks/sol-execbench)] [[Notes](docs/catalog.en.md#sol-execbench)]<br>
  `Evaluation Feedback` — Scores kernel improvements against the gap between a software baseline and analytical hardware SOL bounds. Real-model workloads, isolated execution, cache controls and reward-hacking checks give optimization agents a fixed target beyond beating a potentially weak baseline.

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. UW / CMU · <a href="https://proceedings.mlsys.org/paper_files/paper/2026/hash/37e44c4b5321605735be9761f9b758fc-Abstract-Conference.html"><img src="assets/venues/mlsys-2026.svg" alt="MLSys ’26" height="20" align="absmiddle"></a> · 2026-01. [[Paper](https://arxiv.org/abs/2601.00227v1)] [[Code](https://github.com/flashinfer-ai/flashinfer-bench)] [[Notes](docs/catalog.en.md#flashinfer-bench)]<br>
  `Evaluation Feedback` — Defines a trace format for workloads, implementations and evaluation results, then benchmarks generated kernels against real serving traces. Dynamic substitution places selected kernels back into inference engines, connecting generation with deployment.

- **robust-kbench — Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**. Sakana AI · arXiv · 2025-09. [[Paper](https://arxiv.org/abs/2509.14279v1)] [[Blog](https://sakana.ai/ai-cuda-engineer/)] [[Project](https://github.com/SakanaAI/robust-kbench)] [[Artifacts](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)] [[Notes](docs/catalog.en.md#ai-cuda-engineer)]<br>
  `Evaluation Feedback` — Introduces robust-kbench and agentic verification to expose invalid CUDA speedups under varied test conditions. A companion evolutionary discovery pipeline and scaffolding ablations examine how reliable correctness feedback changes kernel selection, addressing failures in the earlier evaluation.

- **KernelBench: Can LLMs Write Efficient GPU Kernels?** Stanford · <a href="https://proceedings.mlr.press/v267/ouyang25a.html"><img src="assets/venues/icml-2025.svg" alt="ICML ’25" height="20" align="absmiddle"></a> · 2025-02. [[Paper](https://arxiv.org/abs/2502.10517v1)] [[Code](https://github.com/ScalingIntelligence/KernelBench)] [[Notes](docs/catalog.en.md#kernelbench)]<br>
  `Evaluation Feedback` — Provides 250 PyTorch workloads with correctness checks and speed-based fast_p scoring. Compares parallel sampling with sequential refinement driven by execution and profiling feedback, testing how repeated edits change kernel correctness and performance.
<!-- END CATALOG -->

<a id="contributing"></a>

## Resources and Contributing

- [Annotated Catalog](docs/catalog.en.md): evidence, experimental limits and source locations.
- [Mechanism Index](docs/mechanisms.en.md): work organized by improvement mechanism.
- [BibTeX](references.bib): references for paper-backed entries.
- [Scope and Contributing](CONTRIBUTING.md#scope): inclusion rules, classification and submissions.
