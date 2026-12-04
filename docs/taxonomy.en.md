# Scope and Taxonomy

[Home](../README.md) · [Catalog](catalog.en.md) · [Mechanisms](mechanisms.en.md) · [中文](taxonomy.md)

## Scope

Work must optimize actual AI compute infrastructure and provide evidence of execution feedback, retained-state updates and subsequent reuse. General methods are limited to their demonstrated Infra applications.

Papers need primary sources. Projects without papers need public code, a technical article explaining the mechanism and experiments, and verifiable industry or community use or release records. Evaluation and analysis resources must directly study or support an Infra improvement loop.

## Primary Categories

Choose the best primary category from the work's overall objective, distinctive contributions and main experiments. Cross-reference other demonstrated applications.

| Category | Target |
| --- | --- |
| Kernel Optimization | Individual kernels, fused kernels and kernel libraries |
| Compiler Optimization | Compilers, IRs, optimization passes and graph transformations |
| Inference Systems | Serving engines, runtimes, cache management and request scheduling |
| Training Systems | Training execution, parallel communication, memory management and joint configuration/code optimization |
| Resource Scheduling | Cluster job placement, scheduling and compute allocation |

A training workload, hardware platform or weight update does not determine the primary category. Examples:

| Work | Rationale |
| --- | --- |
| [ModelBlaster](catalog.en.md#modelblaster) | **Kernel Optimization**: Cross-backend kernel optimization and experience transfer, extended to subgraphs and whole-model execution |
| [GEAK v4](catalog.en.md#geak) | **Inference Systems**: Model-serving throughput is the system objective, with a nested kernel optimizer |
| [CAKE](catalog.en.md#cake-compiler) | **Compiler Optimization**: IR, compiler support and verification rules evolve with kernel requirements |
| [AReaL-TIK](catalog.en.md#areal-tik) | **Kernel Optimization**: Optimizes rollout/update kernels, using its optimization IR to retain search lineage and evidence |
| [KernelZero](catalog.en.md#kernelzero) | **Kernel Optimization**: Trains a kernel generator, with weight and curriculum updates as mechanisms |
| [AlphaEvolve](catalog.en.md#alphaevolve) | **Kernel Optimization**: Its Infra applications include GEMM tiling and attention-code optimization, with scheduling cross-referenced |

## Mechanisms and Evidence

The [mechanism index](mechanisms.en.md) covers memory, search and evolution, model guidance, harness evolution, parameter learning and evaluation feedback. World models and cost models are forms of model guidance. Parameter learning refers to training an Infra optimizer.

Distinguish task-local program evolution, experience accumulation and improvements to optimizer capability. Feedback in ordinary search does not by itself establish recursive self-improvement, and local speedups do not establish cross-task learning. Evaluation resources need not learn themselves.

The catalog retains feedback mechanisms, reuse scope, primary sources and experimental limits. Claims from papers, articles and repositories are tied to their respective versions. Performance results are author-reported unless independently reproduced. See [CONTRIBUTING.md](../CONTRIBUTING.md) for submissions and maintenance.
