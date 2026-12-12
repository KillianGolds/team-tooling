`llmisvc/test_llm_inference_service.py::test_llm_inference_service[cluster_cpu-cluster_single_node-router-managed-scheduler-with-precise-prefix-cache-template-args-config-workload-llmd-simulator-kvcache]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 1 · **Suspected:** 0
**First seen:** 2026-12-11T16:31:27+00:00 · **Last seen:** 2026-12-11T16:31:27+00:00

### confirmed (same_base) at `bcf57f2ab821`
- **FAIL** 2026-12-10T21:07:03+00:00 · build `2131090038929231872` · branch `master` · base `d195676cd4f8` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2207/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2131090038929231872)
  - `AssertionError: Missing true conditions: {'Ready', 'WorkloadsReady'}, expected {'Ready', 'RouterReady', 'TokenizerReady', 'WorkloadsReady'}, got [{'lastTransitionTime': '2026-12-10T19:41:20Z', 'severi`
- **PASS** 2026-12-11T16:31:27+00:00 · build `2131400091796246528` · branch `master` · base `d195676cd4f8` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2207/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2131400091796246528)
