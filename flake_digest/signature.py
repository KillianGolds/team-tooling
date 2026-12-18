"""Failure-message fingerprinting: signature(message) -> str.

Standalone on purpose. This file imports nothing outside the standard
library and nothing from the rest of flake_digest, so another tool can
vendor or import it as a single file and get the exact signatures this
tracker renders (the James seam from the grouping plan).

The job: collapse messages that differ only in volatile detail (a
generated resource name, an IP, a timestamp, a count) into one stable
string, while keeping everything that distinguishes causes. The rules
come from a corpus of real kserve e2e failure messages, not from
theory; each one earns its place by a cluster in that corpus. A false
merge misleads harder than a false split, so when in doubt a token
stays.

Kept on purpose:
- the exception type, verbatim, up front;
- HTTP status codes (a 404 is a different story from a 503), which is
  why integers 100-599 survive while other integers become <n>;
- condition and reason names (RouterReady, RefsInvalid);
- the sentence structure itself, including step labels like
  "stable phase: baseline", which tell one canary sub-check from
  another.

Replaced: ISO timestamps, UUIDs, IPs, durations, percentages, floats,
generated name suffixes (isvc-a1b2c, pod template hashes), and hex ids.
Python set reprs get their elements sorted first, because set ordering
changes between runs while meaning "the same set". Structured dumps (a
resource dict, an HTTPHeaderDict) are cut off entirely: everything in
them is either volatile or already said by the message head.
"""
import re

# a signature is a label, not a document. The cap is a backstop; the
# structural cuts below are what keep real signal inside it, and the
# corpus check asserts the cap never decides what merges.
MAX_LEN = 220

_WS = re.compile(r"\s+")
# {'a', 'b'} with only quoted scalars inside: a set repr whose order is
# run-dependent noise. Dict reprs have a ':' after the quote and do not
# match.
_SET_REPR = re.compile(r"\{('[^'{}:]*'(?:, )?)+\}")
# where a structured dump starts: a quoted-key mapping, a list of them,
# or kubernetes' header dict. Nothing stable lives past these.
_DUMP = re.compile(r"HTTPHeaderDict\(|\[?\{'")
# urllib3 wraps the real cause: keep its exception type, drop its
# payload. Without this cut the trailing payload pushes the MAX_LEN cap
# into deciding what two messages share, which is nobody's idea of a
# grouping rule.
_CAUSED_BY = re.compile(r"\(Caused by ([A-Za-z_.]+)\(.*$")
# a URL's hostname names the test's own service or an ELB instance,
# never the cause; the path is where stable identity like
# /v1/models/<name>:predict lives, so it stays and takes the generic
# token rules
_URL_HOST = re.compile(r"(?<=://)[^/'\" ]+")
# ELB hostnames also show up outside URLs, as host='...' kwargs; the
# whole name including the AWS region is per-cluster noise
_ELB_HOST = re.compile(r"\b[\w.-]+\.elb\.amazonaws\.com\b")
_TS = re.compile(r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?\b")
_UUID = re.compile(
    r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
_IP = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
_DUR = re.compile(r"\b\d+(?:\.\d+)?s\b")
_PCT = re.compile(r"\b\d+(?:\.\d+)?%")
_FLOAT = re.compile(r"\b\d+\.\d+\b")
# a generated suffix on a hyphenated name: -36d89, -8f65f5d69-bt4nq.
# Applied before the generic rules so the same field normalizes the
# same way whether its random suffix happens to contain letters or not.
_NAME_SUFFIX = re.compile(r"-(?:[0-9a-f]{5,}|[0-9a-f]{8,10}-[a-z0-9]{5})\b")
_HEX = re.compile(r"\b[0-9a-f]*[a-f][0-9a-f]{4,}\b|\b[0-9a-f]{5,}[a-f][0-9a-f]*\b")
_INT = re.compile(r"\b\d+\b")
# the canary test helper prints a metrics block between the step label
# and the status codes; every token in it normalizes to a placeholder,
# and at its length it pushed the status codes (the one distinguishing
# part, 404 vs 500) past the cap. Same for the latency tail.
_CANARY_SLICE = re.compile(r" Slice: .*? Status codes:")
_LATENCY_TAIL = re.compile(r" Latency p50:.*$")


def _int_token(m: re.Match) -> str:
    n = int(m.group())
    return m.group() if 100 <= n <= 599 else "<n>"


def _sorted_set(m: re.Match) -> str:
    # strip the quotes BEFORE sorting; a leading apostrophe sorts ahead
    # of every letter and quietly defeats the whole canonicalization
    items = sorted(s.strip().strip("'") for s in m.group()[1:-1].split(","))
    return "[" + "|".join(items) + "]"


def signature(message: str) -> str:
    """One stable fingerprint per failure cause. Pure; safe on any
    string, returns "" only for empty input."""
    if not message:
        return ""
    s = _WS.sub(" ", message).strip()
    s = _SET_REPR.sub(_sorted_set, s)
    cut = _DUMP.search(s)
    if cut:
        s = s[:cut.start()].rstrip(" :,.([")
    s = _CAUSED_BY.sub(r"(Caused by \1)", s)
    s = _URL_HOST.sub("<host>", s)
    s = _ELB_HOST.sub("<host>", s)
    s = _TS.sub("<ts>", s)
    s = _UUID.sub("<uuid>", s)
    s = _IP.sub("<ip>", s)
    s = _DUR.sub("<dur>", s)
    s = _PCT.sub("<pct>", s)
    s = _FLOAT.sub("<n>", s)
    s = _NAME_SUFFIX.sub("-<id>", s)
    s = _HEX.sub("<id>", s)
    s = _INT.sub(_int_token, s)
    s = _CANARY_SLICE.sub(" Status codes:", s)
    s = _LATENCY_TAIL.sub("", s)
    if len(s) > MAX_LEN:
        s = s[:MAX_LEN].rstrip() + "…"
    return s
