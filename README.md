# White Knight Open — open-source legal-aid infrastructure

**Everything here is open source and forked off existing open-source projects.**
We don't rebuild what the legal-aid and civic-tech community already made. Each piece below
starts as a fork of a proven upstream project, and our work is added on top as a clearly
marked layer, so improvements can flow back upstream.

White Knight Law Inc. is a 501(c)(3) technology nonprofit. **It is not a law firm and gives no legal advice.**
The mission: *we build great infrastructure* for crime victims, survivors and the legal-aid teams who serve them.

## What's inside, and what each piece is forked off

| Piece | What it does | Forked off (upstream) |
|---|---|---|
| `intake/` — **Remedy intake** | A clinician starts a legal referral in minutes, with IHELP screening (income, housing, employment, legal status, family) and a one-page brief for the legal team | [White-Knight-Law/docassemble-AssemblyLine](https://github.com/White-Knight-Law/docassemble-AssemblyLine), forked off the [Suffolk LIT Lab Assembly Line](https://github.com/SuffolkLITLab/docassemble-AssemblyLine), on [Docassemble](https://github.com/jhpyle/docassemble) |
| `prose/` — **Pro Se Navigator** | Plain-language next steps for people representing themselves: what their papers are, response windows to confirm, fee waiver, free help | [White-Knight-Law/docassemble-ALWeaver](https://github.com/White-Knight-Law/docassemble-ALWeaver) and [White-Knight-Law/docassemble-AssemblyLine](https://github.com/White-Knight-Law/docassemble-AssemblyLine), forked off Suffolk LIT Lab |
| `workflows/n8n/` | Referral routing, decision digest, renewals watch, weekly scorecard | Workflow templates for [n8n](https://github.com/n8n-io/n8n) |
| `factory-kit/` | Program-in-a-box: fact sheet, council review, kill tests, grant rubric, entity checklist, firewall map | Original. Stands up on the open-source stack below |
| Case and contact tracking (planned) | Partners, funders and referrals | [Twenty CRM](https://github.com/twentyhq/twenty) |
| Document intake | Scanned court notices and benefit letters, searchable | [White-Knight-Law/paperless-ngx](https://github.com/White-Knight-Law/paperless-ngx), forked off [Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) |

See [FORKS.md](FORKS.md) for the full lineage, upstream licenses and how we keep each fork in sync.

## Safety rules built in
- **Consent is never assumed.** No consent, no referral (the intake stops).
- **Safety and immigration status are never guessed.** "Not asked" is a valid answer.
- **No automatic messages.** People release anything outside-facing.
- **No real client data in this repo, ever.** Sample data is fictional. CI blocks secrets and personal data.

## Our forks
- https://github.com/White-Knight-Law/docassemble-AssemblyLine
- https://github.com/White-Knight-Law/docassemble-ALWeaver
- https://github.com/White-Knight-Law/paperless-ngx

## Try the intake
1. Run Docassemble (`docker run -d -p 80:80 jhpyle/docassemble`).
2. Install `docassemble.AssemblyLine`, then this package from `intake/`.
3. Open the `remedy_intake.yml` interview. Test with `intake/docassemble/RemedyIntake/data/sources/sample_referral.json`.

## License
Our code is MIT ([LICENSE](LICENSE)). Each fork keeps its upstream license. See FORKS.md.
