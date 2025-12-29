# Performance Smoke Test

Tool: k6

## Scenario
20 VUs performing login and board operations.

## Run
k6 run boards_smoke.js

## Thresholds
p95 < 800ms
Error rate < 1%
