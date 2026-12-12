`llmisvc/test_llm_model_routing_only.py::test_model_based_routing_only[cluster_single_node-cluster_cpu-service]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 1 · **Suspected:** 0
**First seen:** 2026-12-12T06:38:12+00:00 · **Last seen:** 2026-12-12T06:38:12+00:00

### confirmed (same_base) at `8f3c25031e3d`
- **FAIL** 2026-12-12T06:38:12+00:00 · build `2131606769749725184` · branch `release-v0.17` · base `8ea0f3079d90` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2232/pull-ci-opendatahub-io-kserve-release-v0.17-e2e-llm-inference-service/2131606769749725184)
  - `AssertionError: ❌ Failed to call model: HTTPConnectionPool(host='a97d8efdd621c4152829e949a028dc32-1230958800.us-west-1.elb.amazonaws.com', port=80): Max retries exceeded with url: /v1/completions (Cau`
- **PASS** 2026-12-12T03:31:32+00:00 · build `2131558980525232128` · branch `release-v0.17` · base `8ea0f3079d90` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2232/pull-ci-opendatahub-io-kserve-release-v0.17-e2e-llm-inference-service/2131558980525232128)
