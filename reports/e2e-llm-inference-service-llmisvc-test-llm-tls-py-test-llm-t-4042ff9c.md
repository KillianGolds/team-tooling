`llmisvc/test_llm_tls.py::test_llm_tls_resources[cluster_cpu-cluster_single_node-router-managed-workload-pd-cpu-model-fb-opt-125m]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 2 · **Suspected:** 0
**First seen:** 2026-12-21T14:27:19+00:00 · **Last seen:** 2026-12-29T00:13:19+00:00

### confirmed (same_base) at `c17bb2d6daba`
- **FAIL** 2026-12-18T20:39:46+00:00 · build `2133990547629543424` · branch `master` · base `671e867f8f39` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2226/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2133990547629543424)
  - `AssertionError: Missing true conditions: {'WorkloadsReady', 'Ready'}, expected {'WorkloadsReady', 'Ready', 'RouterReady'}, got [{'lastTransitionTime': '2026-12-18T19:52:20Z', 'message': 'the Disaggreg`
- **PASS** 2026-12-21T14:27:19+00:00 · build `2134988400539734016` · branch `master` · base `671e867f8f39` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2226/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2134988400539734016)

### confirmed (same_base) at `09a7674795c4`
- **FAIL** 2026-12-28T22:25:23+00:00 · build `2137647962598150144` · branch `master` · base `f5b27b5403bd` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2237/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2137647962598150144)
  - `RuntimeError: ❌ Exception when calling CustomObjectsApi->create_namespaced_custom_object for LLMInferenceService: (500)`
- **PASS** 2026-12-29T00:13:19+00:00 · build `2137677594206670848` · branch `master` · base `f5b27b5403bd` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2237/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2137677594206670848)
