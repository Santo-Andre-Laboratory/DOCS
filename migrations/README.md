# Database Migrations

This directory contains destructive or structural migrations against the Santo André Laboratory Supabase project `ipfbjwhnhgbxoynqmfxz`.

## Rule

- Every migration file is SQL.
- Every migration is wrapped in a transaction.
- Every migration documents risk, preconditions, and rollback.
- No migration is executed automatically by the CLI. Human confirmation is required.

## Running a migration

Use the Supabase SQL Editor, psql, or the Supabase CLI with an owner/service-role key:

```bash
# Example via psql
psql "postgres://..." -f migrations/2026-06-21_drop_legacy_lab_log.sql
```

Or open the file in the Supabase Dashboard SQL Editor and run it manually after verifying preconditions.

## Current migrations

| File | Purpose | Status |
|------|---------|--------|
| `2026-06-21_drop_legacy_lab_log.sql` | Drop deprecated `public.lab_log` after CLI migration to `public.logline_acts` | Pending |
