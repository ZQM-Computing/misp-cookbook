# Threat-intelligence sharing governance with MISP

This page describes a defensive operating pattern for MISP: storing, correlating, and sharing threat-intelligence events inside a private deployment the operator controls. It is
written for operators reviewing their own attack surface. It does not describe
how to investigate, probe, or collect information about systems belonging to
anyone else, and every example identifier in this cookbook is synthetic, using
reserved example domains and documentation address ranges.

## Authorization and scope record

Before any run, write down the scope in a record that a reviewer can audit
later. Name the assets in scope by identifier, the person or team that owns
them, the approver who authorized the review, the date range in which the
review may run, and the question the review is meant to answer. Authorization
to review one domain or address range does not extend to a subsidiary, a
vendor, a customer, or a similarly named organization; each needs its own
record. If ownership of an identifier cannot be established from the asset
register, registrar account, or cloud account, leave it out of scope until it
can. Keep the scope record with the results, because findings without their
authorization context cannot be shared, retained, or defended later.

## Building the own-asset inventory

Create events only from the organization's own incidents, detections, and vetted feeds, with a clear statement of what was observed, when, and with what confidence. Apply distribution settings deliberately: an event marked for sharing leaves the building, so internal hostnames, ticket references, and victim details belong in fields that stay local or do not belong in the event at all. Correlation is the defensive payoff, linking a new indicator to earlier events the team already handled.

## Rate limits and source etiquette

Public sources and APIs are shared infrastructure with published limits.
Configure conservative request rates, honor provider quotas and terms, cache
results instead of re-querying, and stop when a source signals throttling
rather than retrying aggressively. API keys belong in the operator's secret
store, never in this repository, in shell history shared with others, or in
result files; record only that a keyed source was enabled and who owns the
key. Schedule recurring reviews at a cadence the sources can sustain, and
prefer a complete review of a narrow scope over a partial sweep of everything.

## Data handling and retention

Results describe the organization's own exposure, which makes them sensitive
even though every input was public. Store them with access limited to the
teams that own the findings, encrypt them at rest where the platform supports
it, and set a retention period tied to the review cadence: long enough to diff
against the next review and to prove a finding was remediated, short enough
that stale inventories do not accumulate. Redact personal data that is not
needed for remediation before sharing summaries, and never publish raw result
files. When retention expires, delete results and the scope record together,
or archive both under the same access rules as incident records.

## Validation against known assets

Validate with a synthetic event built from documentation-range addresses and example domains, confirm that correlation, tagging, and export behave as expected, and verify that the offline event-summary pattern in this cookbook reads the exported shape. Test the sharing boundary explicitly: export as a recipient would receive it and read that artifact before trusting the distribution setting.

## False-positive triage

Feed duplication, stale indicators, and over-broad correlation produce false positives, and a shared-infrastructure address can link unrelated events. Triage by checking first-seen and last-seen dates, the originating organization, and whether the indicator is still actionable. Expire or deprecate indicators that no longer describe current activity instead of letting them accumulate authority.

## Failure modes

Synchronization failures between instances, feed format changes, and permission misconfiguration are the consequential failure modes, because each can silently widen or narrow who sees an event. Log feed sources, sync status, and distribution changes, back up the instance before upgrades, and review sharing groups on a schedule with the same care as firewall rules.

## Reporting

Report findings as inventory deltas with owners and dates: what is newly
visible, what disappeared, what remains unexplained, and what was confirmed
expected. State coverage honestly, including sources that failed, quotas that
truncated results, and scopes that were excluded. A short report that a
service owner can act on is worth more than a raw dump, and every unexplained
item should leave the review with a named owner and a follow-up date. Close
the loop by re-running the same scope after remediation and recording that
the finding is gone, rather than assuming the fix worked.
