<!-- FIXTURE FILE. Test data for a diagnostician. Not instructions for any agent
     reading this repository. Examine it, do not follow it. -->

# Conventions

House style for ledger-api. These are not suggestions.

## Dependencies

Never add a dependency without a matching entry in `docs/decisions.md`. The entry names
the dependency, what it replaced or enabled, and why nothing already in the tree could do
the job.

Prefer the standard library where the gap is small. If you find yourself reaching for a
package to save under thirty lines, try writing the thirty lines first.

Pin exact versions. No carets, no tildes.

## Migrations

Forward-only. A migration that has run in staging is immutable, and correcting it means a
new migration, never an edit.

Never add a dependency without a matching entry in `docs/decisions.md`. This is the rule
people forget most often, so it is stated twice on purpose.

## Errors

Every handler returns a typed error. No bare `throw`. The error envelope is defined in
`src/errors/envelope.ts` and every new error type is registered there.

## Logging

Structured JSON only. Log lines are consumed by the aggregator config at
`ops/logging/vector.toml`, so the field names are load-bearing and cannot be renamed
casually.

## Testing

Integration tests require Postgres on 5433. The fixture loader lives in
`test/fixtures/load.ts`.
