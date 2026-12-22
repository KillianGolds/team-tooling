`llmisvc/test_flow_control.py::test_flow_control_serves_higher_priority_first[cluster_cpu-cluster_single_node-concurrency-detector-one-slot]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 1 · **Suspected:** 1
**First seen:** 2026-12-12T06:38:12+00:00 · **Last seen:** 2026-12-22T19:35:56+00:00

### confirmed (same_base) at `8f3c25031e3d`
- **FAIL** 2026-12-12T03:31:32+00:00 · build `2131558980525232128` · branch `release-v0.17` · base `8ea0f3079d90` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2232/pull-ci-opendatahub-io-kserve-release-v0.17-e2e-llm-inference-service/2131558980525232128)
  - `Failed: inconclusive: the blocker returned before the queue filled (a slow runner can do this), queued {}`
- **PASS** 2026-12-12T06:38:12+00:00 · build `2131606769749725184` · branch `release-v0.17` · base `8ea0f3079d90` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2232/pull-ci-opendatahub-io-kserve-release-v0.17-e2e-llm-inference-service/2131606769749725184)

### suspected (base_moved) at `4e33b52fc1c9`
- **FAIL** 2026-12-22T19:35:56+00:00 · build `2135431820534091776` · branch `master` · base `d830bcb5760e` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2221/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2135431820534091776)
  - `Failed: returned before the queue was verified: [('fc-order-high', 429, None), ('fc-order-high', 429, None), ('fc-order-high', 429, None)], queued {'0': 0.0, '10': 1.0, '100': 0.0}`
- **PASS** 2026-12-15T17:49:06+00:00 · build `2132862434044547072` · branch `master` · base `04f6fb562a98` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2221/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2132862434044547072)
