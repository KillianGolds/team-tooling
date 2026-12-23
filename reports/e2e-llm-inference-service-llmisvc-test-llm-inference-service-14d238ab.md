`llmisvc/test_llm_inference_service.py::test_llm_inference_service[cluster_cpu-cluster_single_node-router-custom-route-timeout-scheduler-managed-workload-single-cpu-model-fb-opt-125m]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 1 · **Suspected:** 1
**First seen:** 2026-12-11T16:31:27+00:00 · **Last seen:** 2026-12-23T14:23:10+00:00

### confirmed (same_base) at `bcf57f2ab821`
- **FAIL** 2026-12-10T21:07:03+00:00 · build `2131090038929231872` · branch `master` · base `d195676cd4f8` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2207/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2131090038929231872)
  - `AssertionError: Missing true conditions: {'WorkloadsReady', 'Ready'}, expected {'WorkloadsReady', 'Ready', 'RouterReady'}, got [{'lastTransitionTime': '2026-12-10T20:03:00Z', 'severity': 'Info', 'stat`
- **PASS** 2026-12-11T16:31:27+00:00 · build `2131400091796246528` · branch `master` · base `d195676cd4f8` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2207/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2131400091796246528)

### suspected (base_moved) at `ca4c6b1197ee`
- **FAIL** 2026-12-23T14:23:10+00:00 · build `2135710926081363968` · branch `master` · base `f5b27b5403bd` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2242/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2135710926081363968)
  - `kubernetes.client.exceptions.ServiceException: (500)`
- **PASS** 2026-12-22T19:09:02+00:00 · build `2135421673178927104` · branch `master` · base `d830bcb5760e` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2242/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2135421673178927104)
