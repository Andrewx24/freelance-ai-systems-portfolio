# Case Study: Multi-Provider Reliability Retrofit

## Before
A single LLM provider powered the extraction pipeline. When that provider had elevated error rates, the entire document review flow stalled. No automatic fallback and no clear signal that quality had dropped.

## After
Added ordered failover across three providers with exponential backoff. Introduced a lightweight evaluation check on a sample of outputs so drops in accuracy are visible. High-confidence extractions proceed; low-confidence ones pause for human review.

## Outcome
- Zero full outages during the next provider degradation event
- Reviewers only see the cases that actually need attention
- Clear log of which provider served each request

## Engagement shape
10-day fractional engagement focused on the orchestration layer and evaluation, leaving the existing UI and schema untouched.
