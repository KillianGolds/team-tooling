`llmisvc/test_llm_inference_service.py::test_llm_inference_service[cluster_cpu-cluster_multi_node-router-managed-workload-simulated-dp-ep-cpu-model-fb-opt-125m]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 0 · **Suspected:** 1
**First seen:** 2026-12-08T20:28:08+00:00 · **Last seen:** 2026-12-08T20:28:08+00:00

### suspected (base_moved) at `3cb349baafb0`
- **FAIL** 2026-12-08T20:28:08+00:00 · build `2130369412421652480` · branch `master` · base `b22d9f19a17a` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2219/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2130369412421652480)
  - `RuntimeError: ❌ Exception when calling CustomObjectsApi->create_namespaced_custom_object for LLMInferenceService: (500)`
- **PASS** 2026-12-08T05:26:09+00:00 · build `2130140973739544576` · branch `master` · base `aab5394e476f` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2219/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2130140973739544576)
