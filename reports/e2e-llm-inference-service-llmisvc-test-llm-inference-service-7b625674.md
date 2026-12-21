`llmisvc/test_llm_inference_service.py::test_llm_inference_service[cluster_cpu-cluster_single_node-router-managed-scheduler-with-precise-prefix-cache-inline-config-scheduler-prometheus-scrape-workload-llmd-simulator-kvcache]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 1 · **Suspected:** 0
**First seen:** 2026-12-21T14:27:19+00:00 · **Last seen:** 2026-12-21T14:27:19+00:00

### confirmed (same_base) at `c17bb2d6daba`
- **FAIL** 2026-12-18T20:39:46+00:00 · build `2133990547629543424` · branch `master` · base `671e867f8f39` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2226/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2133990547629543424)
  - `AssertionError: Missing true conditions: {'Ready', 'WorkloadsReady'}, expected {'TokenizerReady', 'Ready', 'RouterReady', 'WorkloadsReady'}, got [{'lastTransitionTime': '2026-12-18T19:12:27Z', 'severi`
- **PASS** 2026-12-21T14:27:19+00:00 · build `2134988400539734016` · branch `master` · base `671e867f8f39` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2226/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2134988400539734016)
