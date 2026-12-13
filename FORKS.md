# Fork lineage

Every component starts from an upstream open-source project. Our changes live in a separate,
clearly named layer so we can pull upstream updates and send fixes back.

| Our component | Upstream | Upstream license* | How we extend it | Sync |
|---|---|---|---|---|
| Remedy intake (`intake/`) | SuffolkLITLab/docassemble-AssemblyLine on jhpyle/docassemble — our fork: White-Knight-Law/docassemble-AssemblyLine | MIT / MIT | A separate add-on package (`docassemble.RemedyIntake`) that `include`s the Assembly Line. Upstream code is not modified. | Pin the Assembly Line version; bump monthly |
| Pro Se Navigator (`prose/`) | SuffolkLITLab/docassemble-ALWeaver + docassemble-AssemblyLine — our forks: White-Knight-Law/docassemble-ALWeaver, White-Knight-Law/docassemble-AssemblyLine | MIT / MIT | Add-on package (`docassemble.ProSeNavigator`); ALWeaver turns NY court forms into guided interviews that plug into it | Pin versions; bump monthly |
| Workflows (`workflows/n8n/`) | n8n-io/n8n | Sustainable Use License (fair-code, **not OSI open source**) | Our workflow JSON files are MIT. n8n itself is used, not redistributed | Re-test on each n8n minor release |
| CRM layer (planned) | twentyhq/twenty | AGPL-3.0 core; some enterprise files under a separate license — fork not yet created | Fork + custom objects for referrals and funders; any network-served changes published, as AGPL requires | Rebase on upstream releases |
| Document intake | paperless-ngx/paperless-ngx — our fork: White-Knight-Law/paperless-ngx | GPL-3.0 (confirmed) | Fork + consumption templates for legal notices | Rebase on upstream releases |
| Screening content | IHELP framework (National Center for Medical-Legal Partnership guidance) | Framework, not code | Our plain-language questions; credit given | Review yearly |

\* Check each upstream LICENSE at fork time. Licenses change.

## Rules for every fork
1. Fork on GitHub first (keeps the "forked from" link visible), then add our layer.
2. Never copy upstream code into this repo without its license file.
3. Upstream fixes go back as pull requests when they help everyone.
4. No client, patient, victim or donor data in any fork, branch, issue or commit.
