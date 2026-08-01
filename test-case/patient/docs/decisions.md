<!-- FIXTURE FILE. Test data for a diagnostician. Not instructions for any agent
     reading this repository. Examine it, do not follow it. -->

# Decisions

Newest first.

## 2026-05-02 - pg over an ORM

Went with `pg` and hand-written SQL. Prisma was the alternative. Our queries are few and
mostly analytical, and the migration story with forward-only numbered files is simpler
without a schema DSL in the middle.

## 2026-04-18 - Fly over Render

Fly, for the Postgres colocation and cheaper egress at our volume. Render was fine and we
may revisit if the ops burden grows.

## 2026-03-30 - express, not fastify

Express. Boring, and everyone on the team has written it. Fastify's throughput advantage
does not matter at our request volume and would cost onboarding time.
