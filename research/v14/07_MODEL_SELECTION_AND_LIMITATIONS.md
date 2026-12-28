# 07 · Local candidate assessment

P7-04 and P7-05. Official sources accessed 2026-12-28.

- [Qwen team release and language list](https://github.com/QwenLM/qwenlm.github.io/blob/main/content/blog/qwen3/index.md) names Greek and releases the dense 0.6B and 1.7B models under Apache 2.0. Family-level support does not demonstrate Greek payment intent performance.
- [Official project](https://github.com/QwenLM/Qwen3) and [local llama.cpp instructions](https://github.com/QwenLM/Qwen3/blob/main/docs/source/run_locally/llama.cpp.md) describe local GGUF operation. [llama.cpp](https://github.com/ggml-org/llama.cpp) describes CPU support. No hardware minimum for this exact task was verified.

**Proposed single candidate** Qwen3-0.6B in Q8_0 GGUF, CPU only. At roughly one byte per parameter, simple weight-only estimates are 0.6 GB versus 1.7 GB for Qwen3-1.7B, before quantisation overhead, cache and runtime. These are sizing estimates. Prefer the smaller footprint for a bounded first comparison. Do not run both. This machine reported a 32 GiB cgroup memory ceiling. No measured model fit or device latency is available.

The [candidate distribution](https://huggingface.co/Qwen/Qwen3-0.6B-GGUF) was inaccessible through this environment's proxy (403). Verify exact artifact availability, license notice, official immutable commit and published file digest independently before transfer. Use a single compatible GGUF file renamed candidate.bundle with no executable sidecars. Do not treat a self-computed digest alone as provenance. Pin the verified revision and digest before authoring is released. Never substitute weights after approval.

Use a trusted offline installation of llama-cpp-python 0.3.16, Linux x86-64, Python 3.11+ and libseccomp. Freeze the entire host image separately, including native dependencies. The worker uses one CPU thread, fixed prompt, no thinking request, greedy decoding, seed 7, 4096 context, eight output tokens and a three-string grammar. Other responses are invalid. No automatic URLs or remote code. A 4 GiB address-space cap, 35/36 CPU seconds and 45 wall seconds apply per fresh process. Per-case isolation sacrifices speed. The cold overhead includes loading, hashing, IPC and teardown. Inference timing covers the completion call. Peak RSS is Linux ru_maxrss in KiB. No cross-machine bit identity is promised.

Require offline smoke testing with unrelated development text on the frozen host and an independent artifact and resource review before accepting a study. The runtime import check does not exercise inference. Actual candidate preflight is inside the single conditional attempt. Failure blocks comparison. No weights or performance evidence are included.
