`llmisvc/test_flow_control.py::test_flow_control_smoke[cluster_cpu-cluster_single_node-flow-control-legacy-saturation-detector]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 1 · **Suspected:** 0
**First seen:** 2026-12-12T06:38:12+00:00 · **Last seen:** 2026-12-12T06:38:12+00:00

### confirmed (same_base) at `8f3c25031e3d`
- **FAIL** 2026-12-12T03:31:32+00:00 · build `2131558980525232128` · branch `release-v0.17` · base `8ea0f3079d90` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2232/pull-ci-opendatahub-io-kserve-release-v0.17-e2e-llm-inference-service/2131558980525232128)
  - `AssertionError: {'x-llm-d-inference-fairness-id': 'tenant-a'}: EPP counted fairness_id [], want tenant-a`
- **PASS** 2026-12-12T06:38:12+00:00 · build `2131606769749725184` · branch `release-v0.17` · base `8ea0f3079d90` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2232/pull-ci-opendatahub-io-kserve-release-v0.17-e2e-llm-inference-service/2131606769749725184)
