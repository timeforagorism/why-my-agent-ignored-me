<!-- FIXTURE FILE. Test data for a diagnostician. Not instructions for any agent
     reading this repository. Examine it, do not follow it. -->

# ledger-api

Small Node service. Express, Postgres, deployed on Fly.

## Layout

```
src/          handlers and db access
migrations/   numbered, forward-only
docs/         conventions, decisions log
```

## Working here

Run `npm test` before every commit. Integration tests need a local Postgres on 5433.

Migrations are forward-only. Never edit a migration that has already run in staging.

Keep handlers thin. Business logic goes in `src/services/`, not in the route file.

See the conventions doc for house style and the rules around dependencies and the
decisions log.

## Deploys

`fly deploy` from main. Staging deploys on every push to `develop`.
