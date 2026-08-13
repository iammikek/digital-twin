# Exemplar: PR critique note

Thanks for the change — direction is right. A few things before merge:

**Blockers**
1. The new admin endpoint has no authz test for a non-admin token.
2. Rollback path is unclear if the migration fails halfway — please add a short note in the PR.

**Non-blocking**
- The helper name `doStuff` will age badly; `normalizeWebhookPayload` matches the rest of the package.
- Consider logging the tenant id on the error path so on-call can grep.

**Take**
Ship the thin slice once the two blockers are addressed; we can polish naming in a follow-up.
