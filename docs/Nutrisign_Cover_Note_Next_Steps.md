# Cover note and next steps

**To:** Nutrisign  
**From:** [Organisation name]  
**Date:** 10 December 2026  
**Subject:** Response to the Longevity and Personalised Nutrition Marketplace FRS (v1.0, 6 December 2026)

---

Dear Nutrisign team,

Thank you for the objective commentary, functional requirements specification, and product database specification dated 6 December 2026. We have treated it as the brief for a comparable vendor response: India-first, adult, evidence-led nutrition support and product discovery, with purchase handed to an authorised seller.

This note is the covering letter. The specification itself is in the attached technical proposal. A proposed workshop agenda is attached so the open decisions can be closed in working sessions.

## Documents in this pack

| Document | Use |
| --- | --- |
| [Nutrisign_Cover_Note_Next_Steps.md](Nutrisign_Cover_Note_Next_Steps.md) | This letter. Send it as the email body or as the first attachment. |
| [Nutrisign_SRS_Technical_Proposal_v0.1.md](Nutrisign_SRS_Technical_Proposal_v0.1.md) | Our understanding, compliance matrix, architecture, phases, query register, dependencies, and AI policy. |
| [Nutrisign_Phase0_Workshop_Agenda.md](Nutrisign_Phase0_Workshop_Agenda.md) | Four sessions to close the items that block discovery and build. |

This pack contains **no fees, rate cards, or third-party price estimates**. A commercial proposal will follow once the Phase 1 boundary in the technical proposal is confirmed in writing. Cloud usage, SMS, email, store enrolment, and any future AI API are Nutrisign-held accounts and are outside a build fee.

## How we have understood the product

Nutrisign connects an adult’s assessed nutrition situation to food-first guidance, a versioned gap summary, and products that have already passed safety and market gates. Explanations, evidence grade, cautions, and data freshness are part of the result. Suitability ranking does not take listing fees, commissions, or sponsorship as inputs.

The first public release is a referral and consented-lead service. The software stores seller URLs and tracks the click. It does not take payment, hold stock, or act as seller of record.

Clinical authority stays with Nutrisign. We will implement the questionnaire, formulas, safety rules, and consumer wording your clinical and legal reviewers approve. We will not invent diagnostic rules, lifespan scores, or disease-treatment claims.

## What we propose to build first

**Phase 0 (about 3 weeks)** produces the clickable prototype, logical data model, API outline, and a worked safety-rule example. Build of the live system starts after you accept that pack.

**Phase 1 (about 20 weeks after Phase 0 inputs are ready)** is the MVP in your section 6:

- One React Native codebase for Android and iOS, plus a responsive consumer website.
- Admin console, and a basic brand portal for organisation profile, product status, consented leads, and basic analytics.
- Catalogue authoring by administrators and by CSV/XLSX import. Brand self-service submission is Phase 2, matching your split between “brand portal basic” and “brand self-service product submission”.
- Adult account, versioned consent, assessments, manual lab entry, secure report upload, explainable matches, comparison, tracked outbound links, and consented leads.
- Versioned rules engine with a hard safety gate, an India market gate, two-person publish, and an audit record of each recommendation.
- English interface. Purchase calls to action for reviewed India offers only.

Conditions, medicines, allergies, and pregnancy are collected in Phase 1 as **safety inputs**. They can suppress or narrow a product and show a professional-review instruction. Condition-specific recommendation pathways wait for your clinical approval.

**Hosting provider, region, and any AI API are your decisions.** Our planning assumption, until you say otherwise, is an India region in an account you own, and no consumer health data sent to a third-party model in Phase 1.

## What this plan leaves out

Phase 2 covers brand self-service submission, document workflow, richer attribution, dietitian workspace, and human-confirmed document extraction. Phase 3 covers international purchase routes, caregiver access, wearables, and checkout after your counsel confirms the commerce model. Payments, inventory, diagnosis, prescribing, lifespan prediction, and unvalidated clinical AI are outside Phase 1. Pen-test execution, legal drafting, clinical authorship, logo design, and scientific loading of the 500–1,000 product target are Nutrisign responsibilities, with our support on the software side. The full list is in sections 6 and 7 of the technical proposal.

## What we need from you

Please reply against the query IDs in section 19 of the technical proposal. Twelve items block a reliable build start:

- **Q-01 to Q-07** — need-states, formulas, safety rules, lab markers, evidence grades, and how escalation works in the first release.
- **Q-08** — the exact fields a lead may contain.
- **Q-09** — confirmation that brands do not self-serve product submission until Phase 2.
- **Q-10 and Q-11** — privacy text, retention, and whether production data must remain in India.
- **Q-12** — who approves consumer and store-listing wording.

Section 20 lists the materials only you can supply: brand assets, clinical pack, legal pack, cloud and store accounts, and India SMS registration (DLT).

## Proposed next steps

1. You circulate this pack to product, clinical, legal, and commercial owners.
2. Within **10 business days**, you return comments and answers by query ID. A partial reply is useful; please mark anything still open.
3. We hold the four workshops in [Nutrisign_Phase0_Workshop_Agenda.md](Nutrisign_Phase0_Workshop_Agenda.md). Suggested order is fixed so safety rules are discussed before screen design is frozen.
4. We issue **version 0.2** of the technical proposal, marked as the agreed baseline, including any scope moves (for example if brand self-service must be in the first public launch).
5. Phase 0 starts on written go-ahead. Exit is your acceptance of the prototype, ERD, architecture note, and a sample rule with its test.
6. Phase 1 starts only after that acceptance. Each milestone in section 17 is demonstrated. Acceptance follows the FRS section 24 criteria, which are mapped in section 9.8 of the technical proposal.
7. A separate commercial proposal, and any support arrangement after launch, is issued against the agreed baseline. This letter does not set a fee.

Please send reviews to [email] and copy [email]. We are ready to schedule the workshops as soon as your clinical reviewer and a decision-maker for hosting and privacy can attend.

Yours sincerely,

[Name]  
[Role]  
[Organisation name]  
[Email]  
[Phone]
