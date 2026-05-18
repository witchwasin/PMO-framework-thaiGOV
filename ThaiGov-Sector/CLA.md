# Contributor License Agreement — WWS Framework · ThaiGov-Sector Edition

**Version:** 2.0 (2026-05-17 · dual-license update)
**License model this CLA aligns with:** Dual-license — Apache 2.0 (Open Core) + Custom Commercial Source-Available — see [LICENSE.md](LICENSE.md)
**Sibling edition CLA:** [ThaiGeneral-Sector CLA](../ThaiGeneral-Sector/CLA.md) (identical clauses · cross-reference only)

> 🎯 **Scope:** This CLA applies to contributions made to the **Open Core scope** (Apache 2.0). The dual-license CLA pattern grants the Owner the right to redistribute Your contribution under both licenses — this is industry-standard practice (GitLab, MongoDB, Sentry all use this pattern). Contributions to the Commercial scope are not accepted via public contribution.

---

## 🎯 Why a CLA + DCO?

Because the Framework uses a **dual-license** model, contributions to the Open Core scope must also be available under the Commercial License — the Owner needs explicit rights to redistribute, sublicense, and defend the work commercially. The CLA grants those rights without transferring Your copyright.

**Two-tier mechanism:**

| Mechanism | When required | Effort | Strength |
|---|---|---|---|
| **DCO sign-off** (Developer Certificate of Origin 1.1) | **Every commit** | Low (`git commit -s`) | Sufficient for most contributions |
| **Formal CLA signature** | **Substantive contributions** (≥ 50 LOC OR new method/prompt/schema OR corporate-authored) | One-time, per individual/entity | Required for legal cleanup of substantive IP transfer |

This pairs the Linux-kernel / Docker DCO convention (low friction) with formal CLA for material contributions — pattern proven in commercially-licensed projects.

---

## ① Developer Certificate of Origin (DCO 1.1)

Every contribution must be signed off using `git commit -s`. The `Signed-off-by:` line means:

```
Developer Certificate of Origin
Version 1.1

Copyright (C) 2004, 2006 The Linux Foundation and its contributors.
1 Letterman Drive
Suite D4700
San Francisco, CA, 94129

Everyone is permitted to copy and distribute verbatim copies of this
license document, but changing it is not allowed.


Developer's Certificate of Origin 1.1

By making a contribution to this project, I certify that:

(a) The contribution was created in whole or in part by me and I
    have the right to submit it under the open source license
    indicated in the file; or

(b) The contribution is based upon previous work that, to the best
    of my knowledge, is covered under an appropriate open source
    license and I have the right under that license to submit that
    work with modifications, whether created in whole or in part
    by me, under the same open source license (unless I am
    permitted to submit under a different license), as indicated
    in the file; or

(c) The contribution was provided directly to me by some other
    person who certified (a), (b) or (c) and I have not modified
    it.

(d) I understand and agree that this project and the contribution
    are public and that a record of the contribution (including all
    personal information I submit with it, including my sign-off) is
    maintained indefinitely and may be redistributed consistent with
    this project or the open source license(s) involved.
```

> **Practical:** every commit must include a trailer:
>
> ```
> Signed-off-by: Real Name <email@example.com>
> ```
>
> Use `git commit -s` (lowercase `-s`) to add automatically.

**Note for this project:** the Framework is **Custom Commercial Source-Available** rather than open source — by signing-off you also acknowledge that your contribution will be governed by the Framework's outbound license (see [LICENSE.md](LICENSE.md)). The DCO text above is reproduced verbatim from Linux Foundation for compatibility · the project license is the Framework's `LICENSE.md`.

---

## ② Formal CLA — Required for Substantive Contributions

Sign **once per contributor** (or per entity for corporate) by emailing a signed copy to `witchwasin@gmail.com` (subject: `WWS Framework CLA - <YOUR NAME>`). Maintainer will record + reply confirmation.

Submit before first substantive PR is merged (PR will be held in review until CLA is on file).

### ② A — Individual CLA (template)

```
WWS FRAMEWORK INDIVIDUAL CONTRIBUTOR LICENSE AGREEMENT (v1.0)

Between:
    Contributor: [YOUR FULL LEGAL NAME]
    Email: [YOUR EMAIL]
    GitHub username: [YOUR GITHUB]
    Address: [YOUR ADDRESS — optional but recommended for traceability]
    Date: YYYY-MM-DD

And:
    Owner: Witchwasin (sole proprietor) · witchwasin@gmail.com
    Project: WWS Framework (ThaiGov-Sector and/or ThaiGeneral-Sector editions)

By signing below, You ("Contributor") agree to the following terms with respect to
any work, modification, addition, or contribution (the "Contribution") You submit
to the Project:

1. DEFINITIONS
   "Contribution" means any original work of authorship, including any modifications
   or additions to an existing work, that You submit to the Project in any form
   (issue, PR, comment, attachment, branch).

2. COPYRIGHT GRANT
   You hereby grant to the Owner a perpetual, worldwide, non-exclusive, no-charge,
   royalty-free, irrevocable copyright license to reproduce, prepare derivative
   works of, publicly display, publicly perform, sublicense, and distribute Your
   Contribution and such derivative works.

3. PATENT GRANT
   You hereby grant to the Owner a perpetual, worldwide, non-exclusive, no-charge,
   royalty-free, irrevocable (except as stated in this section) patent license to
   make, have made, use, offer to sell, sell, import, and otherwise transfer the
   Contribution, where such license applies only to those patent claims licensable
   by You that are necessarily infringed by Your Contribution(s) alone or by
   combination of Your Contribution(s) with the Project to which Your
   Contribution(s) was submitted. If any entity institutes patent litigation against
   You or any other entity (including a cross-claim or counterclaim in a lawsuit)
   alleging that Your Contribution, or the Project to which Your Contribution was
   submitted, constitutes direct or contributory patent infringement, then any
   patent licenses granted to that entity under this Agreement for that Contribution
   or Project shall terminate as of the date such litigation is filed.

4. RELICENSING RIGHT
   You acknowledge that the Project is currently licensed under the "Custom
   Commercial Source-Available License" and grant Owner the right to relicense
   (including under more permissive open-source licenses such as Apache 2.0 or MIT)
   should Owner choose, without requiring further consent from You.

5. ORIGINALITY + AUTHORITY
   You represent that:
   (a) Each Contribution is Your original creation;
   (b) You have the legal right to grant the rights conveyed under this Agreement;
   (c) If Your employer(s) has rights to intellectual property You create, You have
       received permission to make Contributions on behalf of that employer, OR You
       have signed a Corporate CLA (Section ② B) executed by the employer;
   (d) Each Contribution either is submitted with full credit (no plagiarism) OR is
       independently authored by You.

6. THIRD-PARTY MATERIAL
   If You submit a Contribution that includes third-party material, You must clearly
   identify the material's source and license (in the PR description and inline
   where appropriate) and ensure the third-party license is compatible with the
   Project's outbound license.

7. NO WARRANTY
   Unless required by applicable law or agreed in writing, You provide Contributions
   on an "AS IS" basis, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express
   or implied, including warranties of merchantability, non-infringement, or fitness
   for a particular purpose.

8. NOTICE OBLIGATION
   You agree to notify the Owner of any facts or circumstances of which You become
   aware that would make these representations inaccurate in any respect.

9. GOVERNING LAW
   This Agreement shall be governed by the laws of Thailand. Disputes shall be
   resolved per the Project LICENSE.md governing law and dispute resolution clauses.

Signed:
    _______________________________
    [YOUR FULL LEGAL NAME]
    Date: ___________________
```

### ② B — Corporate CLA (template)

If You contribute on behalf of an employer / company, use this template instead:

```
WWS FRAMEWORK CORPORATE CONTRIBUTOR LICENSE AGREEMENT (v1.0)

Between:
    Corporation: [COMPANY LEGAL NAME]
    Address: [COMPANY ADDRESS]
    Signing Authority: [NAME, TITLE]
    Designated Contact: [NAME, EMAIL]
    Authorized GitHub usernames: [LIST]
    Date: YYYY-MM-DD

And:
    Owner: Witchwasin · witchwasin@gmail.com
    Project: WWS Framework

By signing below, the Corporation ("Contributor") agrees to all terms in Section ② A
above (Individual CLA), with the following modifications:

A. "Contributor" refers to the Corporation rather than an individual.
B. The Corporation represents that it has authority to bind its employees and agents
   with respect to Contributions made through the Authorized GitHub usernames.
C. Contributions made by the Authorized usernames are deemed Corporation
   Contributions and governed by this Agreement.
D. The Corporation will promptly notify Owner of any change to Authorized usernames
   list.
E. The Corporation accepts joint and several responsibility for any patent / IP
   claim related to its Contributions.

Authorized usernames (initial):
    1. github.com/_____________
    2. github.com/_____________
    3. github.com/_____________
    (update by notifying witchwasin@gmail.com — keep current)

Signed for Corporation:
    _______________________________
    Name: [SIGNATORY NAME]
    Title: [SIGNATORY TITLE]
    Date: ___________________
```

---

## ③ When a CLA is **NOT** required

Sign-off (DCO) alone is sufficient when:

- Total contribution < 50 LOC across all commits
- Pure documentation typo / link fix / formatting
- New synthetic fixture only (no schema / prompt / method change)
- Bug report (issue, no code)
- Suggestion / question

When in doubt → ask in PR · Maintainer will indicate if formal CLA is needed.

---

## ④ Already Signed?

Maintainer keeps a private ledger (encrypted) of CLA signatories. Confirmation will be sent to the email used at signing.

Lost confirmation? Email `witchwasin@gmail.com` (subject: `WWS Framework CLA - Verify <YOUR NAME>`).

---

## ⑤ CLA Revocation

You may revoke this CLA prospectively (for future Contributions) by emailing notice. Past Contributions made under the CLA remain bound (perpetual license per Sections 2-3).

---

## 📜 Versions

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-05-17 | Initial — DCO 1.1 verbatim · Individual CLA · Corporate CLA · 50 LOC threshold |
