`predictor/test_canary_raw_deployment.py::test_canary_rollback`

**Job:** e2e-raw · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 0 · **Suspected:** 1
**First seen:** 2026-12-08T18:31:31+00:00 · **Last seen:** 2026-12-08T18:31:31+00:00

### suspected (base_moved) at `f904e3dcae9c`
- **FAIL** 2026-12-08T18:31:31+00:00 · build `2130343103649812480` · branch `master` · base `aab5394e476f` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2207/pull-ci-opendatahub-io-kserve-master-e2e-raw/2130343103649812480)
  - `RuntimeError: Timeout to start the InferenceService isvc-canary-rollback for expected generation 2.                                The InferenceService is as following: {'apiVersion': 'serving.kserve.`
- **PASS** 2026-12-07T17:13:54+00:00 · build `2129971455725670400` · branch `master` · base `2b03e46a6e0d` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2207/pull-ci-opendatahub-io-kserve-master-e2e-raw/2129971455725670400)
