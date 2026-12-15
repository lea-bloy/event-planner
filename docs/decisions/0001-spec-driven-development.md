# ADR 0001 — Spec-Driven Development

Date: 2026-12-15 · Status: proposed

## Context
A ~70-hour project in 10 stages, built with a coding agent. Without a written spec, the agent fills gaps with guesses, and it is hard to tell whether a stage is done.

## Decision
- spec (what/why) → grill → plan (how) → tasks → implement, per stage, right before it is built.
- The spec in the repo is the source of truth. Linear holds status and schedule, not content.
- Fixed principles live in `specs/constitution.md`; they change only through an ADR.

## Consequences
- More writing before code, less rewriting after it.
- Every spec, plan and teaching note doubles as ready-made teaching material.
