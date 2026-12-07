`llmisvc/test_llm_model_routing_only.py::test_model_based_routing_only[cluster_single_node-cluster_cpu-gateway]`

**Job:** e2e-llm-inference-service · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 2 · **Suspected:** 0
**First seen:** 2026-11-26T09:51:34+00:00 · **Last seen:** 2026-12-02T20:53:38+00:00 · **Tracking since:** 2026-10-13T14:19:46+00:00

### confirmed (same_base) at `30d43077b3c5`
- **FAIL** 2026-11-25T17:54:21+00:00 · build `2125618474280554496` · branch `master` · base `ddb1c88a6828` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2206/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2125618474280554496)
  - `requests.exceptions.ConnectionError: HTTPConnectionPool(host='a26b2134192e64ebcac4bf5a12bc8b7b-1179282413.us-west-2.elb.amazonaws.com', port=80): Max retries exceeded with url: /e2e-test-model-based-r`
- **PASS** 2026-11-26T09:51:34+00:00 · build `2125861157829873664` · branch `master` · base `ddb1c88a6828` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2206/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2125861157829873664)

### confirmed (same_base) at `39b9d0bd9662`
- **FAIL** 2026-12-02T18:09:08+00:00 · build `2128155942842273792` · branch `master` · base `ddb1c88a6828` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2206/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2128155942842273792)
  - `requests.exceptions.ConnectionError: HTTPConnectionPool(host='afe4e5672cff4439e8c0a9ca2eb21dc5-1992518282.us-east-2.elb.amazonaws.com', port=80): Max retries exceeded with url: /e2e-test-model-based-r`
- **PASS** 2026-12-02T20:53:38+00:00 · build `2128203952741683200` · branch `master` · base `ddb1c88a6828` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2206/pull-ci-opendatahub-io-kserve-master-e2e-llm-inference-service/2128203952741683200)
