#!/bin/bash
# Decides whether failed CI job logs show only transient network/registry errors (such as
# a ghcr.io timeout), which are worth one automatic re-run, rather than a real build
# failure. Only the error lines of each log are looked at, so a hiccup that was retried
# successfully earlier in a log doesn't turn a real failure into a "transient" one.
#
# Usage: ci_transient_failure.sh <job.log>...
# Exit 0: every log failed transiently (re-run). Exit 1: at least one didn't (don't).
set -euo pipefail

TRANSIENT='Client\.Timeout exceeded|DeadlineExceeded|context deadline exceeded|i/o timeout|TLS handshake timeout|connection reset by peer|connection refused|no such host|net/http: request canceled|unexpected EOF|(502|503|504) (Bad Gateway|Service Unavailable|Gateway Time-?out)|toomanyrequests|Too Many Requests|received unexpected HTTP status: 5[0-9][0-9]'
# A command in the Dockerfile failed, or the build definition is broken: never transient
REAL='did not complete successfully|exit code: [1-9]|failed to compute cache key|dockerfile parse error|failed to read dockerfile'

[[ $# -gt 0 ]] || { echo "no logs given"; exit 1; }
for log in "$@"; do
    # GitHub's error annotations and BuildKit/buildx ERROR lines, minus the workflow's own
    # script source (which contains `echo "::error::..."` text)
    # (raw job logs contain ANSI colour codes, stripped first)
    errors=$(sed 's/\x1b\[[0-9;]*[A-Za-z]//g' "${log}" |
        grep -E '##\[error\]|^[^ ]+ (#[0-9]+ )?ERROR|ERROR: ' | grep -v -F 'echo "::error::' || true)
    if grep -q -E "${REAL}" <<<"${errors}"; then
        echo "${log}: real build failure"
        exit 1
    fi
    if ! grep -q -E "${TRANSIENT}" <<<"${errors}"; then
        echo "${log}: failure is not a known transient network error"
        exit 1
    fi
    match=$(grep -m1 -o -E "${TRANSIENT}" <<<"${errors}")
    echo "${log}: transient: ${match%%$'\n'*}"
done
exit 0
