# 02 · Architecture and data boundaries

```mermaid
flowchart TD
 A[Author] --> B[Private case file]
 B --> C[Blind texts and digest]
 C --> R1[First reviewer]
 C --> R2[Second reviewer]
 R1 --> D[Compare IDs and resolve disagreements]
 R2 --> D
 D --> E[Independent final approvals]
 E --> F[Validate and freeze with external pin]
 F --> G[Reserve one attempt]
 G --> H[Three v13 predictors]
 H --> I{Best errors above two and safeguards met?}
 I -->|Yes with frozen bundle| J[Single local candidate in isolated workers]
 H --> K[Private case ledger]
 J --> K
 K --> L[Recompute counts and reconcile receipt]
 L --> M[Aggregate exports for review]
```

P7-02–04. The participant site and both walkthroughs have no connection to this pipeline. Use one private offline host. The manifest binds case, settings, first and final review files, optional resolution, validation code, rules, model worker, known development sources and runtime metadata. The case digest also binds the candidate digest. An external freeze pin is required at run and check. Exclusive file creation prevents reuse of an intact directory.

The ledger contains IDs, truths, constrained outputs, per-case error contributions, statuses and timing. It excludes message bodies and unrestricted responses. Reconciliation checks all 40 IDs in order, labels, score components, method membership and export bytes. An incomplete model run cannot produce a reconciled comparison. The custodian archives receipt and pin separately. These controls detect ordinary changes. They cannot stop a privileged operator replacing files, cloning the study or bypassing the CLI.
