# Versioning And Releases

## Purpose

Define how adopted projects version, tag, and document releases, and where the prepare/publish boundary sits, so `release-readiness` and `release-scribe` produce consistent artifacts.

## Versioning Scheme

- Default: semantic versioning `MAJOR.MINOR.PATCH`.
- Pre-1.0, minor versions may carry breaking changes; the release notes must say so.
- A project that needs a different scheme (calver, build numbers) records the choice in `docs/project_context.md`, plus an ADR when the tradeoff is architectural.

## Tags

- Release tags are annotated tags named `v{version}` on the default branch after the release PR merges.
- Creating a tag, publishing a release, or deploying is always an explicit human action per `.shared/standards/hooks-and-ci-policy.md`. Pipelines draft; humans publish.
- The tag or release description links the readiness report that produced it.

## Changelog

- `CHANGELOG.md` at the repo root, newest release first, one section per release with `Added` / `Changed` / `Fixed` / `Security` / `Deprecated` / `Removed` subsections as applicable.
- Entries are drawn from story deliverable docs, not commit subjects; write for a reader of the release, not the diff.
- The file is created at the first release; `release-readiness` drafts each entry as part of release prep.

## Release Notes

- An audience-facing summary per release: outcome, notable changes, upgrade or migration notes, and known issues with workarounds.
- Drafted by `release-scribe` from the milestone's deliverable docs and the readiness report; kept in the release description and the readiness report rather than duplicated in `docs/`.

## Prepare/Publish Boundary

| Prepared by pipelines | Published by humans |
| --- | --- |
| readiness report and evidence | approving the release |
| draft release notes and changelog entry | creating the tag |
| version proposal | publishing the release / deploying |

## Release Evidence

A release is traceable when: the tag links the readiness report, the readiness report links story deliverables and eval results, and the changelog entry matches the shipped scope.
