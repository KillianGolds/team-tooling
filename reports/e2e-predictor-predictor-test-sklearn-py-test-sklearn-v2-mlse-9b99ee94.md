`predictor/test_sklearn.py::test_sklearn_v2_mlserver`

**Job:** e2e-predictor · **Repo:** opendatahub-io/kserve (midstream)
**Confirmed:** 1 · **Suspected:** 0
**First seen:** 2026-12-12T00:19:10+00:00 · **Last seen:** 2026-12-12T00:19:10+00:00 · **Tracking since:** 2026-12-02T23:33:52+00:00

### confirmed (same_base) at `4b182079e578`
- **FAIL** 2026-12-11T23:00:54+00:00 · build `2131493088881807360` · branch `release-v0.17` · base `8d4f7da1ca01` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2194/pull-ci-opendatahub-io-kserve-release-v0.17-e2e-predictor/2131493088881807360)
  - `RuntimeError: Timeout to start the InferenceService sklearn-v2-mlserver.                                The InferenceService is as following: {'apiVersion': 'serving.kserve.io/v1beta1', 'kind': 'Infer`
- **PASS** 2026-12-12T00:19:10+00:00 · build `2131526331303727104` · branch `release-v0.17` · base `8d4f7da1ca01` · [prow](https://prow.ci.openshift.org/view/gs/test-platform-results/pr-logs/pull/opendatahub-io_kserve/2194/pull-ci-opendatahub-io-kserve-release-v0.17-e2e-predictor/2131526331303727104)
