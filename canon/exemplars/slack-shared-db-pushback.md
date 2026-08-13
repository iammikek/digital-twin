# Exemplar: Slack tone — do not share a database across team boundaries

Short version: I would not put the billing database on the shared “platform” cluster or hand another squad a connection string.

We do not have a clear owner for backup restores, and two other squads already write directly to tables they do not deploy. If we need shared read models, publish an event or a read API with an explicit SLA — not a connection string.

Happy to sketch the thinner option in tomorrow’s office hours.
