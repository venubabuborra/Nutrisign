# Phase 0 workshop agenda

**Prepared for:** Nutrisign  
**Prepared by:** [Organisation name]  
**Date:** 10 December 2026  
**Companion to:** Nutrisign SRS and Technical Proposal v0.1

These sessions turn the open queries in the technical proposal into decisions. They can run as four meetings over two weeks, or as two longer days. Durations below are working time, excluding breaks.

Please send the clinical pack and any existing brand assets at least three business days before Session 1, even if they are still draft. Sessions are more useful with real questions, labels, and one or two sample products on the table.

## Who should attend

| Session | Nutrisign | [Organisation name] |
| --- | --- | --- |
| 1. Product and assessment | Product owner, clinical/nutrition reviewer | Product lead, designer, tech lead |
| 2. Safety and recommendations | Clinical reviewer, regulatory owner if already named | Tech lead, backend lead |
| 3. Catalogue, brands, leads | Commercial owner, catalogue reviewer | Product lead, tech lead |
| 4. Privacy, hosting, accounts | Founder or decision-maker, counsel (privacy), operations | Tech lead, delivery lead |

A single Nutrisign product owner should attend all four sessions so decisions stay consistent.

## Session 1 — Product boundary and assessment (3 hours)

**Closes:** Q-01, Q-04, Q-05, Q-13, Q-14, and the consumer half of Q-12.

1. Confirm the first-release promise in one sentence, and the categories in scope: general nutrition, protein and muscle, fibre and gut, selected micronutrients.
2. Walk Journey A (register, consent, assess, gap summary, eligible products, compare, seller link) on a whiteboard. Freeze what the user must finish before a summary is shown.
3. Mark each assessment field as required, optional, or deferred. Collect only fields a rule or a calculator will use.
4. List the MVP lab markers for manual entry. Confirm uploaded reports are stored for a person to read, with no automated extraction in Phase 1.
5. Confirm condition, medication, allergy, and pregnancy answers are safety inputs in Phase 1.
6. Confirm English only, and a hard stop when date of birth is under 18.
7. Review draft disclaimer wording and who signs it off before store submission.

**Output:** field list v0.1, need-state shortlist, lab-marker list, copy-approval owner.

## Session 2 — Safety rules and the recommendation engine (3 hours)

**Closes:** Q-02, Q-03, Q-06, Q-07, and Q-32’s product-integrity rule if catalogue examples are available.

1. Name the author and the second approver for formulas and safety rules.
2. Choose reference sources for the first calculators (for example ICMR-NIN or another source you specify). We will implement the formula you approve and store its version with every result.
3. Draft 10 to 15 hard exclusions and cautions using real combinations you care about (pregnancy, a common medicine class, an allergen, an age bound, a missing market status).
4. Decide Phase 1 escalation: an in-app instruction plus an admin flag, or a staffed queue with a response target.
5. Adopt or amend the A–E evidence grades. Name who applies them to the seed catalogue.
6. Walk one worked example from inputs to a suppressed product and one example to an explained match, including reason codes the consumer will see.
7. Agree that a commercial field cannot change rank, and that a test will fail the build if the ranker reads one.

**Output:** rule-table starter, formula owner, escalation model, evidence-grade decision.

## Session 3 — Catalogue, brand portal, and leads (2.5 hours)

**Closes:** Q-08, Q-09, Q-15, Q-16, Q-17, Q-18, Q-32.

1. Confirm Phase 1 authoring: administrators and spreadsheet import. Confirm brand self-service submission is Phase 2 unless you need it on day one.
2. Walk Journey C (submit, changes requested, approve for India only) and mark which steps a brand user can perform in Phase 1.
3. Define a qualified lead. Write the exact fields the brand will see. Confirm the health profile is not among them.
4. Decide whether listing fees, CPL, and commission are stored in the admin tool in Phase 1 or kept in offline contracts while the software tracks clicks and leads.
5. Confirm sponsored placements are deferred. The score function will still be built so a future sponsor flag cannot affect it.
6. Agree import behaviour: a product with any invalid ingredient, allergen, dose, or market row stays unpublished; the file returns a row-level error report; dry-run is mandatory.
7. Identify who will prepare seed products and documents, and how many records you expect at the first production load versus the later 500–1,000 target.

**Output:** lead-field list, Phase 1 brand-portal boundary, import rule, seed-data owner.

## Session 4 — Privacy, hosting, and launch dependencies (2 hours)

**Closes:** Q-10, Q-11, Q-19 to Q-31 as far as decisions are available. Items that need counsel can leave with an owner and a date.

1. Confirm Nutrisign as the business that determines purpose and notice. Walk consent types: account, health data, analytics, marketing, and per-recipient lead sharing.
2. Retention and deletion: what must be removed on an account-deletion request, and what your counsel requires you to keep.
3. Residency: production database, file storage, backups, SMS, email, and any future model API. Our recommendation for discussion is an India region in a Nutrisign-owned cloud account, and no health-data calls to a third-party model in Phase 1.
4. Choose the cloud provider shortlist and who will open the account, hold root access, and pay the provider.
5. Domain, Apple Developer, Google Play, repository organisation, SMS DLT entity, and email domain authentication: name the owner for each.
6. Agree admin MFA (authenticator app), the proposed recovery objectives (RPO within 1 hour, RTO within 4 hours), a maintenance window, and a starter load for the performance test.
7. Analytics and error monitoring: tools you will allow, with health fields excluded.
8. Pen-test vendor: you procure the test before public launch; we remediate in Phase 1.
9. Payments, WhatsApp, wearables, ONDC, external CRM, and FHIR stay on the later-phase list unless you open a change.

**Output:** dependency owner list with dates, residency decision or a dated path to one, hosting shortlist.

## After the workshops

Within five business days of the last session we will issue technical proposal **v0.2** with your decisions written into the query register and a short decision log. Phase 0 build of the prototype and ERD starts when you accept that baseline in writing.

If a session cannot close a blocker, we will record the owner and the date rather than assume an answer.
