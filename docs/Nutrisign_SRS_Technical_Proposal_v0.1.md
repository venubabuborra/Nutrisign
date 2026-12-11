# Software Requirements Specification and Technical Proposal

**Product:** Nutrisign Longevity and Personalised Nutrition Marketplace  
**Responds to:** Objective Commentary, Functional Requirements Specification and Product Database Specification, Version 1.0, 6 December 2026  
**Document version:** 0.1  
**Date:** 10 December 2026  
**Status:** Draft for Nutrisign review  
**Prepared for:** Nutrisign  
**Prepared by:** [Organisation name]  
**Classification:** Client confidential

This document is our understanding of the brief and the scope we propose to deliver against it. It is not a clinical protocol, a legal opinion, or a quotation. Fees are intentionally omitted. A commercial proposal will be issued after Nutrisign confirms the Phase 1 boundary in writing.

---

## 1. Document control

| Item | Detail |
| --- | --- |
| Current version | 0.1 — draft for review |
| Next version | 0.2 — agreed baseline after workshops and query replies |
| Distribution | Nutrisign product, clinical, legal, and commercial owners; [Organisation name] delivery team |
| Related documents | Cover note and next steps; Phase 0 workshop agenda |
| Supersedes | None. This is the first response. |

| Version | Date | Notes |
| --- | --- | --- |
| 0.1 | 10 December 2026 | Initial understanding, compliance matrix, architecture, phases, queries, dependencies, and AI policy. |

**How to review.** Reply by query ID (section 19). Write “Agreed”, “Agreed with comment”, or “Change requested”, and name the section. We will fold agreed text into v0.2. Unanswered blocker queries stay open, and Phase 1 build does not start while they are open.

**Traceability.** Requirement IDs CON, REC, and BR are taken from the FRS. IDs prefixed ADM, NFR, INT, ACC, and JRN are ours, assigned so section 11, section 12, section 13, section 14, and section 24 of the FRS can be answered line by line.

---

## 2. Purpose of this response

The FRS asks a development partner to state architecture, a line-by-line scope position, delivery approach, ownership, and assumptions, and to keep exclusions explicit. This document does that.

It also sets the working sequence the FRS recommends before a full build commitment:

1. A written understanding of MVP scope (this document).
2. A clickable prototype, architecture note, and database design (Phase 0).
3. Build of the agreed MVP (Phase 1) against the acceptance criteria in FRS section 24.

Nutrisign remains the owner of clinical content, legal wording, brand identity, cloud and store accounts, and the decision to go to public launch.

---

## 3. Our understanding

### 3.1 The product

Nutrisign is an independent, evidence-led personalised nutrition and healthy-longevity platform. People use it to understand nutritional needs in the context of age, diet, fitness, health status, diagnosed conditions, medication, lifestyle, and laboratory information they choose to enter; to see modifiable nutrition and lifestyle gaps; and to discover suitable products from trusted brands.

The service connects an assessment to practical next steps: food-first guidance, nutrition targets, eligible products where appropriate, physical-activity guidance, professional referral when a rule requires it, and reassessment over time.

The first commercial proof, as the FRS defines it, is behaviour and trust: assessment completion, usefulness of explanations, eligible product discovery, a purchase action or consented enquiry, return for reassessment, and brand renewal because leads and referrals are measurable. Catalogue size is a later measure.

### 3.2 What makes the model different, and what we will implement

| Principle in the FRS | What the software will do |
| --- | --- |
| Personalisation before promotion | Safety and market gates run before a product can appear as a recommendation or carry a purchase link. |
| Open catalogue | Matching is across approved brands. Nutrisign-owned products, when they exist, are one portfolio in the same model. |
| Evidence and quality transparency | Ingredient evidence, finished-product evidence, and claims are separate records. The consumer sees grade, scope, limitations, and review date. |
| Independent ranking | The suitability function does not read fees, commissions, sponsorship, or featured flags. A regression test locks this. |
| Ongoing relationship | The user can update measurements and adherence. Feedback is stored. Published clinical rules change only through the approval workflow. |
| Market-aware discovery | A product may be stored for many markets. A purchase call to action exists only for a reviewed market, authorised seller, and valid date range. Unknown status produces no purchase link. |

### 3.3 Strategic boundaries we will hold in the product

The first release is a nutrition-support and product-discovery service.

The product will:

- Describe gaps, limitations, and missing data in plain language.
- Distinguish user-reported data, measured data, uploaded documents, and clinician-confirmed data.
- Suppress or narrow products when a hard safety rule matches, and show the reason.
- Send a lead only after the user has seen the exact fields and consented for that recipient and purpose.
- Keep identifiable health information away from brand users.

The product will ship with copy and rules that stay inside these limits, because the rules and the consumer wording come from Nutrisign’s reviewers:

- No diagnosis of disease.
- No prediction of an individual’s lifespan.
- No prescribing, and no instruction to stop a medicine.
- No claim that a supplement prevents or cures disease.
- No presentation of an unscanned or unconfirmed extraction as a verified lab result.

Any future health-risk score requires a validated model, disclosed limitations, and clinical governance. That work is Phase 3, and only after those conditions are met.

### 3.4 Launch focus we have taken from the FRS

| Topic | Position used for this proposal |
| --- | --- |
| Market | India. The data model allows other markets. Purchase links in Phase 1 are India-only, and only after market review. |
| Age | Adults 18 and over. A date of birth under 18 cannot complete registration. |
| Language | English. Strings are externalised so Indian languages can be added later without a redesign. |
| Categories | General nutrition, protein and muscle health, fibre and gut health, and selected micronutrients. The exact need-state codes are Q-01. |
| Conditions | Captured in Phase 1 as safety inputs (suppression, caution, professional-review instruction). Condition-specific pathways are later, after clinical sign-off. |
| Commerce | External authorised seller link, plus a consented lead. No inventory and no seller-of-record role in this plan. |
| Catalogue size | The software is designed for the FRS scale (up to 10,000 products and 100,000 registered users) without a redesign. Loading and scientifically verifying 500–1,000 products is a Nutrisign workstream. |
| Brands | 8–15 pilot brands is a commercial target. The software does not encode that number as a limit. |

### 3.5 Reading of “brand portal basic”

FRS section 6 puts a **basic brand portal** in the MVP and puts **brand self-service product submission and document workflow** in Release 2. We have followed that split.

Phase 1 brand users can see their organisation, the status of products an administrator has entered for them, leads explicitly shared with them, and basic analytics (impressions, eligible views, clicks, lead submissions).

Phase 1 catalogue authoring is done by administrators and by CSV/XLSX import. The review states (draft, submitted, in review, changes requested, approved, rejected, suspended, expired) exist in Phase 1 because administrators and reviewers use them.

Phase 2 adds the brand user’s own submission wizard, versioned document upload, resubmission after changes requested, and alerts when a brand edits formulation, label, price, market, seller, or evidence.

If the first public launch requires brands to submit products themselves, answer Q-09 with that requirement. We will move the wizard into Phase 1 before the baseline is frozen, and we will restate the schedule. We will not treat it as included unless you say so.

---

## 4. Release boundaries

Durations are planning assumptions for one squad. They are not a commercial commitment. App-store review time, late clinical content, and account-opening delays sit outside build duration.

**Planning squad:** one product lead, one designer, two mobile engineers, one web engineer, two backend engineers, one QA engineer, and part-time DevOps and technical leadership.

```mermaid
flowchart LR
  p0[Phase0_Discovery]
  p1[Phase1_MVP]
  p2[Phase2_Brand_and_review]
  p3[Phase3_Commerce_and_markets]
  p0 --> p1
  p1 --> p2
  p2 --> p3
```

| Phase | Aligns to FRS | Outcome | Indicative duration |
| --- | --- | --- | --- |
| Phase 0 | WP-01 discovery | Prototype, ERD, API outline, threat-model sketch, sample rule and test | About 3 weeks |
| Phase 1 | Release 1 / MVP | Consumer apps and web, rules engine, catalogue, leads, admin, basic brand portal | About 20 weeks after Phase 0 inputs are ready |
| Phase 2 | Release 2 | Brand self-service, document workflow, dietitian workspace, human-confirmed extraction, richer attribution | Scoped after Phase 1 acceptance |
| Phase 3 | Release 3 | Further markets, caregiver access, wearables, checkout, validated risk models if governed | Each item has its own approval gate |

---

## 5. What Phase 1 includes

### 5.1 Consumer applications

- Android and iOS from a single React Native codebase.
- A responsive consumer website for the same account, assessment, summary, catalogue, compare, and lead flows.
- Email and mobile one-time passcode, session management, account recovery, and an 18+ age gate.
- Separate, versioned consent for account creation, health-data processing, analytics, marketing, and sharing a lead with a named brand or seller.
- Profile limited to fields a calculator, a preference, or a gate will use: date of birth, sex where a formula requires it, country, region, units, dietary pattern, goals, and preferences.
- Health, lifestyle, and nutrition assessments as defined by the questionnaire you approve.
- Manual lab entry with marker, value, unit, date, reference range, and source.
- Secure upload of a lab report for storage and human review. The file is not parsed into verified results in Phase 1.
- An assessment summary that shows gaps, missing data, limitations, priorities, and next actions, and that can be reproduced from stored inputs plus a formula version.
- Product discovery limited to products that pass the required safety and destination-market filters, with search, category, filter, and sort.
- For each recommended product: need addressed, match rationale, serving information, evidence level, quality status, cautions, market scope, and data freshness.
- Comparison of selected products on a consistent per-serving basis, including form, allergens, verification, seller route, and price per unit when a checked price exists.
- A tracked redirect to a verified seller URL, with the seller and the commercial relationship identified before the user leaves.
- A lead form that shows the exact payload, records explicit consent, and stores status and attribution.
- Basic progress: update weight, goals, intake, activity, adherence, and selected measurements, with history shown as change over time. The copy will not claim that a product caused the change.
- Transactional notifications and a separate marketing opt-in, with opt-out.
- Data-rights workflows: access, correction, withdrawal of consent, deletion request, and a grievance contact. What is deleted versus retained follows the schedule your counsel supplies.

### 5.2 Recommendation and safety engine

- Controlled need-state codes produced from the assessment. Free-text diagnosis is not a result type.
- A data-sufficiency check before a target or a match is shown. Missing required inputs produce a request for those inputs or an “insufficient information” state.
- Hard exclusions and cautions for age, pregnancy and lactation, allergy, condition, medication, lab markers, ingredient, and dosage, using the rule table you approve. A hard exclusion cannot be overridden by a commercial attribute.
- A market gate for destination market, category, regulatory status, seller authorisation, and effective dates.
- Version-controlled calculators. Each run stores inputs, units, formula version, and output.
- Matching from need-state to ingredient, claim, and function mappings, then to formulation, per-serving amount, form, preferences, and constraints.
- Evidence stored at ingredient, finished-product, and claim level, with grade and limitations available to the client.
- Ranking of eligible products only, using documented suitability factors.
- Human-readable reason codes for matches, exclusions, warnings, data gaps, and evidence references.
- Professional escalation for predefined high-risk cases: recommendations suppressed where the rule says so, reason shown, and an admin flag recorded. A staffed dietitian inbox with response targets is Phase 2 unless Q-06 brings it forward.
- An immutable recommendation record: timestamp, input snapshot or reference, rule and formula version, products considered, filters, score components, and final results.
- Rule governance: author, reviewer, approval date, effective date, source, version, test cases, second-person publish, and rollback.
- User feedback (useful, not useful, purchase intent, tolerability, user-reported outcome) stored for analysis. Feedback does not publish a rule change.

### 5.3 Catalogue and data

- Relational model and field groups in section 14, aligned to FRS Part C.
- Admin create, read, update, and controlled status changes for products and related records.
- Mandatory dry-run import from CSV/XLSX, with a row-level error report.
- Publication rule we recommend, to be confirmed as Q-32: a product publishes only when every child row that belongs to it is valid. Invalid sibling products in the same file are reported and withheld. A half-written formulation is never public.
- Search and filters over the published, market-eligible catalogue.
- Provenance on material fields: source, submitter, verification status, reviewer, timestamps, version, and change reason.
- Status workflow from draft through in review, listed, market-approved, and suspended, recalled, or expired, with the discoverable / recommendable / purchase-link flags in FRS section 20.
- Immediate suppression of a product and its purchase routes, with audit retained. Notifying affected users where a recall requires it is included, using contact details the user has agreed we may use for service messages.

### 5.4 Brand, leads, and admin

- Organisation record: legal entity, address, contacts, tax or business identifiers you require, markets served, and authorised representatives. In Phase 1 this is administered with the brand, and the brand user can view it.
- Lead inbox restricted to that brand’s consented leads. No bulk export of health profiles. Exports that do exist are permissioned and logged.
- Basic brand analytics: impressions, eligible views, clicks, and lead submissions. Attributed sales appear when a tracking method for them exists; network postbacks are Phase 2.
- Commercial agreement fields (listing fee, subscription, cost per lead, commission, attribution window, duplicate policy) can be stored against the brand. Generating tax invoices is outside Phase 1; invoicing stays on your finance process unless you ask to bring it in.
- Admin management of users, roles, products, brands, documents, evidence, markets, leads, and content.
- Review queue with assignment, decision reason, reviewer identity, and timestamps. SLA targets are configuration once you set the numbers.
- Configurable taxonomy, ingredient dictionary, units, claim vocabulary, evidence grades, and safety flags.
- Dashboards for acquisition, assessment completion, eligible-recommendation rate, click-through, lead conversion, brand performance, product-data expiry, and safety incidents.
- Complaint and adverse-event intake, triage status, escalation, and closure.
- CSV/XLSX export for authorised roles, with the export itself written to the audit log.
- Platform administrator actions under MFA. Customer-support views are limited to the account, enquiry, and referral data needed to resolve a request. The full health profile is not the default support view.

### 5.5 Engineering and handover included in Phase 1

- Documented REST API, OpenAPI, JSON.
- Automated tests for the agreed critical safety rules and recommendation scenarios, delivered with the test evidence.
- CI/CD, separate development, staging, and production environments, monitoring, and error reporting with health fields stripped.
- Backup and a recovery drill against the agreed RPO and RTO.
- Vulnerability scanning in the pipeline. A third-party penetration test is procured by Nutrisign before public launch; remediation of findings that are in our code is part of Phase 1 launch readiness.
- Source code, architecture diagrams, database schema and migrations, API documentation, deployment scripts, test cases, and admin and user manuals.
- Repositories, cloud project, domain, analytics property, and store listings created in Nutrisign-owned accounts once those accounts exist.

---

## 6. What sits in later phases

### 6.1 Phase 2 — Release 2

- Brand self-service product submission, validation of required fields, units, duplicate SKU or GTIN, country, and document type.
- Versioned upload of labels, specifications, certificates of analysis, GMP and quality certificates, licences, stability, allergen statements, and evidence documents.
- Brand resubmission after “changes requested”, and reviewer alerts when formulation, label, price, market status, seller, or evidence changes. Material changes return the product to review and pull the purchase link until re-approval.
- Affiliate-network postback and richer conversion attribution, on top of the Phase 1 redirect and UTM or sub-ID.
- External CRM integration and automated lead routing. Phase 1 already keeps a lead pipeline inside the admin portal.
- Document and lab extraction that fills a draft. A reviewer confirms ingredient amount, dosage, allergen, warning, market authorisation, and claim text before those fields can be published.
- Dietitian workspace: flagged-case queue, professional notes, and an approved plan attached to the user, with no ability to edit commercial ranking or brand payment.
- Deeper progress views and a broader notification catalogue, if the Phase 1 basic versions need to grow.
- Selected partner APIs named at Phase 2 scoping.

Still required in Phase 2: a person approves clinical content. The software does not become an autonomous clinical decision-maker, and it is not positioned as a medical device.

### 6.2 Phase 3 — Release 3

Each item starts only after the approval named next to it.

| Item | Gate before build |
| --- | --- |
| Purchase routes outside India | Market-by-market regulatory review and seller authorisation |
| Caregiver or family access | Explicit, revocable permission model signed off by counsel; no default access to another adult’s health data |
| Further life-stage pathways | Clinical review of the questionnaire and rules |
| Integrated checkout, refunds, settlement, reconciliation | Counsel confirms Nutrisign’s commerce role; merchant account and gateway chosen (Q-27) |
| Apple Health, Health Connect, and selected device APIs | Privacy review of the new data types |
| Longitudinal risk stratification | A validated model, disclosed limitations, and clinical governance. An unvalidated disease or lifespan score will not be built |

WhatsApp Business, ONDC or other buyer-seller network integrations, and HL7/FHIR or laboratory interfaces are quoted as their own efforts when you are ready. They are not part of Phases 0 to 3 as currently drawn.

---

## 7. Outside this engagement

These items stay with Nutrisign, or with a specialist you appoint. We will leave seams in the software so they can be attached later. We will not silently absorb them into Phase 1.

| Item | Why it sits outside |
| --- | --- |
| Authoring the questionnaire, calculators, nutrient targets, and safety rules | Clinical accountability. We implement and version what your reviewers approve. |
| Evidence grading of real products | Your scientific reviewer applies the rubric. The software stores the grade. |
| Preparing, cleansing, and verifying the seed catalogue and label files | Data acquisition. The importer and admin screens are in Phase 1. |
| Privacy notice, consent wording, retention schedule, grievance officer, brand contracts, food-regulatory and e-commerce opinion | Legal advice. We implement the approved text and the controls. |
| Logo, visual identity, tone of voice, app icon, and font licences | Brand design. We apply the assets you supply. Until they arrive, the prototype uses a neutral placeholder. |
| Cloud invoices, SMS and email usage, Apple Developer and Google Play fees, domain renewal | Incurred in accounts you own. |
| Penetration-test engagement | Independent tester, hired by you, before public launch. |
| Payment gateway, GST invoicing, inventory, warehousing, returns, and seller-of-record operations | Commerce model is referral-only in this plan. |
| Separate native codebases in Kotlin and Swift | One React Native codebase ships both stores. |
| Training a model on Nutrisign data or on consumer data | Prohibited. See section 16. |
| A 24×7 security operations centre | Monitoring and on-call for the agreed support window are a later support arrangement. |
| Store featuring, advertising campaigns, and brand recruitment | Your commercial work. The product records the leads those efforts produce. |

---

## 8. Users and permissions

| Role | Phase | Access we will enforce |
| --- | --- | --- |
| Consumer | 1 | Own profile, own consents, own assessments, explanations, compare, outbound link, own enquiries, preferences, data-rights requests. |
| Caregiver or family member | 3 | A linked profile only, with explicit revocable permission. |
| Dietitian or clinical reviewer | 1 flag, 2 workspace | Phase 1: see the escalation queue and record a disposition. Phase 2: notes and an approved plan. Cannot change commercial rank or brand payments. |
| Brand user | 1 basic, 2 submission | Own organisation, own products, own documents, own consented leads, own analytics. No consumer health profile. |
| Catalogue reviewer | 1 | Product data, documents, claims, and status. Approve, reject, suspend, or request changes. |
| Clinical or regulatory administrator | 1 | Safety rules, market restrictions, evidence grades, warnings, and review dates, through the approval workflow. |
| Platform administrator | 1 | Users, roles, configuration, audit. MFA required. Privileged actions logged. |
| Customer support | 1 | Limited account and enquiry view. Full health profile is off by default and, if ever granted, is an audited break-glass action you must explicitly request. Our recommendation is to keep break-glass out of Phase 1. |

---

## 9. Compliance matrix

**Status key**

- **Phase 1** — included in the MVP described in section 5.
- **Phase 2** — included in Release 2, not in the first build.
- **Phase 3** — included only after the gate in section 6.2.
- **Client** — Nutrisign supplies the content, account, or third-party contract. The software provides the place to put it.
- **Out** — not part of this plan. A new written scope would be required.

### 9.1 Consumer requirements

| ID | Function | Priority in FRS | Our position |
| --- | --- | --- | --- |
| CON-01 | Registration and authentication | Must | Phase 1. Email and mobile OTP, session, recovery, 18+ confirmation. |
| CON-02 | Consent management | Must | Phase 1. Separate versioned consents, including per-recipient lead sharing. Caregiver consent is stored as a type and used when Phase 3 enables that role. |
| CON-03 | Profile | Must | Phase 1. Data minimisation: fields must map to a formula, a gate, or a stated preference. |
| CON-04 | Health assessment | Must | Phase 1, against your questionnaire. Used for safety and for the approved need-states. |
| CON-05 | Fitness and lifestyle | Must | Phase 1, against your questionnaire. |
| CON-06 | Nutrition assessment | Must | Phase 1 manual capture. Wearable or food-database integrations are Phase 3. |
| CON-07 | Lab data | Must | Phase 1 manual entry and secure upload. OCR or model extraction with human confirmation is Phase 2. |
| CON-08 | Assessment summary | Must | Phase 1. Reproducible from inputs and formula version. Limitations shown. |
| CON-09 | Product discovery | Must | Phase 1. Safety and market filters are mandatory, not optional toggles. |
| CON-10 | Recommendation explanation | Must | Phase 1. Reason, serving, evidence, quality, cautions, market, freshness. |
| CON-11 | Product comparison | Must | Phase 1. Per-serving comparison. Missing amounts are labelled as unavailable. |
| CON-12 | Purchase and referral | Must | Phase 1 tracked external URL or consented enquiry. Seller and commercial relationship shown. |
| CON-13 | Progress and reassessment | Should | Phase 1 basic history and updates. Richer charts in Phase 2 if needed. |
| CON-14 | Notifications | Should | Phase 1 transactional messages and a separate marketing opt-in. WhatsApp is Out of this plan until scoped. |
| CON-15 | Data rights | Must | Phase 1 workflows. Retention behaviour is Client (counsel’s schedule). |

### 9.2 Recommendation and safety requirements

| ID | Function | Priority in FRS | Our position |
| --- | --- | --- | --- |
| REC-01 | Need-state creation | Must | Phase 1. Controlled codes only. |
| REC-02 | Data sufficiency | Must | Phase 1. |
| REC-03 | Safety gate | Must | Phase 1 engine. Rule content is Client. |
| REC-04 | Market gate | Must | Phase 1. Unknown status means no purchase link. |
| REC-05 | Nutritional calculation | Must | Phase 1 engine. Formulas and reference sources are Client. |
| REC-06 | Product match | Must | Phase 1. |
| REC-07 | Evidence grading | Must | Phase 1 display and storage. Grades applied to real products are Client. |
| REC-08 | Ranking | Must | Phase 1. Commercial inputs excluded from the score, with an automated test. |
| REC-09 | Reason codes | Must | Phase 1. |
| REC-10 | Professional escalation | Must | Phase 1 suppression, consumer instruction, and admin flag. Staffed clinical workflow is Phase 2 (see Q-06). |
| REC-11 | Auditability | Must | Phase 1. Recommendation decisions remain readable after a later rule version is published. |
| REC-12 | Rule governance | Must | Phase 1, including second-person publish, tests, and rollback. |
| REC-13 | Feedback loop | Should | Phase 1 capture. Automatic changes to clinical rules are Out. |

### 9.3 Brand and marketplace requirements

| ID | Function | Our position |
| --- | --- | --- |
| BR-01 | Organisation onboarding | Phase 1 record and brand view. Admin-assisted setup. |
| BR-02 | Product submission | Phase 1 via admin and CSV/XLSX. Brand self-service create is Phase 2 (Q-09). |
| BR-03 | Document upload | Phase 1 admin upload with version metadata. Brand upload and the full document workflow are Phase 2. |
| BR-04 | Review workflow | Phase 1 states, reviewer actions, and audit. Brand resubmit loop is Phase 2. |
| BR-05 | Market availability | Phase 1 admin entry of countries, sellers, stock status, URL, currency, and dates. Brand-entered availability is Phase 2. Platform approval is required in both phases. |
| BR-06 | Lead handling | Phase 1. Consent, timestamp, purpose, source, and status. No health-profile export. |
| BR-07 | Analytics | Phase 1 impressions, eligible views, clicks, lead submissions. Accepted-lead and attributed-sale metrics land as the corresponding tracking exists; postback detail is Phase 2. |
| BR-08 | Commercial plans | Phase 1 stores the agreement fields. Invoice generation is Out of Phase 1 (your finance process). |
| BR-09 | Product updates | Phase 2 for brand-originated change and forced re-review. Phase 1 audits administrator edits. |
| BR-10 | Delisting and recall | Phase 1 immediate suppression, audit, and service-message notification where required. |

### 9.4 Admin, governance, and reporting

| ID | FRS section 11 item | Our position |
| --- | --- | --- |
| ADM-01 | Admin console for users, roles, products, brands, documents, evidence, markets, leads, and content | Phase 1 |
| ADM-02 | Review queues with SLA, assignment, reason, reviewer, timestamps | Phase 1. SLA numbers are Client configuration. |
| ADM-03 | Taxonomy, ingredient dictionary, units, claim vocabulary, evidence grades, safety flags | Phase 1 software. Seed content is Client. |
| ADM-04 | Versioned rules and calculators, approval, rollback | Phase 1 |
| ADM-05 | Audit log for sensitive access, consent, product status, rules, lead exports, admin actions | Phase 1 |
| ADM-06 | Funnels, completion, eligible rate, click-through, lead conversion, brand performance, data expiry, safety incidents | Phase 1 |
| ADM-07 | Complaint and adverse-event intake through closure | Phase 1 |
| ADM-08 | CSV/XLSX export, least privilege, export logged | Phase 1 |

### 9.5 Journeys to demonstrate

| ID | Journey in FRS section 12 | Our position |
| --- | --- | --- |
| JRN-01 | Adult registers, consents, completes assessment, sees gaps, views eligible products with explanations, compares two, opens an authorised seller link | Phase 0 prototype and Phase 1 build |
| JRN-02 | Condition or medication triggers a caution; products suppressed or narrowed; reason and professional-review instruction shown | Phase 0 prototype and Phase 1 build, using your sample rule |
| JRN-03 | Brand submits, uploads documents, reviewer requests changes, brand resubmits, India-only approval, India purchase route | Phase 0 storyboard. Brand-operated steps are Phase 2. Phase 1 demonstrates the same states with an administrator submitting on the brand’s behalf, then a reviewer approving India only. |
| JRN-04 | Consumer sees the exact lead payload, consents, brand receives the limited lead, status and attribution stored | Phase 1 |
| JRN-05 | Reviewer changes a safety rule, second person approves, tests pass, version publishes, prior recommendations stay auditable | Phase 1 |

### 9.6 Non-functional requirements

| ID | Area | FRS minimum | Our position |
| --- | --- | --- | --- |
| NFR-01 | Security | TLS, encryption at rest, secrets, MFA for privileged users, RBAC, OWASP-aligned development, vulnerability scanning, pen test before public launch | Phase 1 design and build. Pen-test purchase is Client. See section 15. |
| NFR-02 | Privacy | Minimisation, purpose limitation, consent records, retention and deletion, access and correction, processor terms, breach response, health data excluded from advertising by default | Phase 1 controls. Notice text, retention schedule, and the processor contract are Client. |
| NFR-03 | Performance | p95 API at or under 2 seconds for normal catalogue and profile operations; search at or under 3 seconds; state the load | Design target for Phase 1. The load profile is Q-20. |
| NFR-04 | Availability | 99.5% monthly, excluding announced maintenance; backup and recovery; agree RPO and RTO | Design target. Proposed RPO within 1 hour and RTO within 4 hours (Q-20). |
| NFR-05 | Scalability | Modular design for 100,000 registered users and 10,000 products without a major redesign; infrastructure quoted separately | Architecture in section 12. Infrastructure is chosen with you (Q-25) and billed to your cloud account. |
| NFR-06 | Accessibility | Responsive web and app, readable type, screen-reader labels, keyboard access on web, plain language, localisation-ready | Phase 1 target: WCAG 2.2 AA for web, labelled mobile controls, externalised strings. |
| NFR-07 | Auditability | Tamper-evident logs for consent, product review, rule publication, privileged access, and lead sharing | Phase 1. Application roles cannot update or delete audit rows. |
| NFR-08 | Maintainability | Documented APIs, automated tests, CI/CD, code review, environment separation, monitoring, error reporting, handover | Phase 1. |
| NFR-09 | Portability | Nutrisign owns source and data; cloud, domain, stores, analytics, and repositories in Nutrisign’s control; data exportable | Phase 1 handover. Account creation is Client (section 20). |
| NFR-10 | Interoperability | REST, JSON, CSV/XLSX. HL7/FHIR quoted separately | REST and files in Phase 1. FHIR is Out of this plan until scoped. |

### 9.7 Integrations

| ID | Integration | MVP approach in the FRS | Our position |
| --- | --- | --- | --- |
| INT-01 | OTP and messaging | One India-capable SMS and email provider | Phase 1, provider you contract. WhatsApp and extra regional gateways are Out until scoped. |
| INT-02 | Analytics | Privacy-conscious product analytics | Phase 1, tool subject to Q-22. Health properties are not sent. Cohort warehouse is a later option. |
| INT-03 | Affiliate tracking | UTM or sub-ID and a redirect service | Phase 1. Affiliate-network APIs and postback are Phase 2. |
| INT-04 | Payments | Not required for the referral MVP | Out of Phases 0–2. Phase 3 only after Q-27 and legal confirmation. |
| INT-05 | Lab reports | Secure upload and manual entry | Phase 1. Extraction with user confirmation and human review is Phase 2. |
| INT-06 | Wearables | Not required for MVP | Phase 3. |
| INT-07 | Commerce / ONDC | External authorised seller links | Phase 1 links. Network integrations are Out until a legal review and a separate scope. |
| INT-08 | CRM | Basic lead pipeline in the admin portal | Phase 1 in-product pipeline. External CRM is Phase 2. |

### 9.8 MVP acceptance criteria

We will treat FRS section 24 as the Phase 1 acceptance list.

| ID | Acceptance criterion (summary) | How we will demonstrate it |
| --- | --- | --- |
| ACC-01 | Adult can register, manage consent, and complete the assessment on supported mobile and web | Device pass on a current Android phone, a current iPhone, and a desktop browser. |
| ACC-02 | User-reported, measured, uploaded, and clinician-confirmed data are distinct | Data-origin field visible in the summary and stored on each input. |
| ACC-03 | Summary is reproducible from stored inputs and a versioned method | Same inputs and formula version produce the same stored output; version is visible to an auditor. |
| ACC-04 | A product failing a hard safety or market rule cannot appear as an eligible recommendation or purchase option | Automated tests plus a scripted demo (JRN-02). |
| ACC-05 | Every recommended product shows match reason, cautions, evidence or verification status, and market scope | UI inspection on the demo catalogue. |
| ACC-06 | Sponsored status and payments do not change suitability scores or bypass gates | Unit test that fails if the ranker references commercial fields. |
| ACC-07 | Compare uses a consistent per-serving basis and shows when price and stock were last checked | Demo compare screen. |
| ACC-08 | A lead is not sent unless the user consented to the specified fields for that recipient | API test: missing consent returns an error and writes no lead. |
| ACC-09 | Brand users see only their own products, documents, and leads | Authorisation tests. Health profile endpoints refuse brand tokens. |
| ACC-10 | Admin can approve, reject, suspend, and reinstate; decisions and rule changes are audited | Scripted admin demo and audit export. |
| ACC-11 | CSV import validates, reports errors, and does not publish invalid records | Fixture file with valid and invalid products. |
| ACC-12 | Automated tests cover the agreed critical safety rules and scenarios; evidence is delivered | Test report in the handover pack. The rule list is the one you approve in Phase 0. |
| ACC-13 | Nutrisign receives source, diagrams, schema, API docs, deployment scripts, test cases, and manuals | Handover checklist signed at Phase 1 acceptance. |

---

## 10. Indicative screens

Phase 0 freezes the final list. The ranges below are for planning and for the prototype, not a change-request meter.

**Consumer (mobile and web), about 24–28 screens:** welcome, register, OTP, age confirmation, consent steps, profile, goals and diet, health history, medicines and allergies, lifestyle, nutrition, lab list, add marker, upload, assessment summary, discovery, filters, product detail with explanation, compare, seller handoff, lead consent, progress, notification preferences, data rights, account.

**Admin, about 16–20 screens:** sign-in with MFA, home dashboard, users and roles, review queue, product editor, formulation and ingredients, documents, import dry-run, ingredient dictionary, rule editor, rule publish, lead pipeline, incidents, audit viewer, taxonomy, exports.

**Brand portal Phase 1, about 6 screens:** sign-in, organisation, product status list, product status detail, lead inbox, basic analytics.

Phase 2 adds the brand submission wizard (identity, composition, claims, market and seller, documents, review conversation). That wizard is several additional screens and is the main reason it is scheduled separately.

---

## 11. Technical approach

### 11.1 Stack we propose

Hosting provider, region, and any AI API remain Nutrisign’s decision (Q-11, Q-25, Q-26). The application stack below is what we will build, and it runs on the major India regions of AWS, Azure, or Google Cloud without a rewrite.

| Layer | Proposal |
| --- | --- |
| Mobile | React Native, one codebase, store builds for Android and iOS. |
| Web | Next.js for the consumer site, the admin console, and the brand portal. Role decides what a signed-in user sees. |
| API | NestJS, TypeScript, modular monolith. |
| Contract | OpenAPI 3, JSON, `/v1` resources. Resource shape follows FRS section 22, with the final design completed in Phase 0. |
| System of record | PostgreSQL. UUIDs as primary keys. Product name and barcode are attributes, never keys. |
| Files | Private object storage. Short-lived signed URLs. Encryption at rest. |
| Cache and sessions | Redis. |
| Search | PostgreSQL full text for Phase 1. The query path is isolated so a dedicated search service can be added if relevance work outgrows it. At 10,000 products this is sufficient. |
| Background work | Job worker in the same codebase for import, notification, and scheduled freshness checks. |
| Infrastructure description | Infrastructure as code in the Nutrisign cloud account, applied by CI from the Nutrisign repository. |
| CI/CD | Pipeline in the repository host you choose (Q-21), with review required before production. |
| Environments | Development, staging, production. Production data does not sit in developer laptops. |

We recommend this shape because the FRS’s hard problem is correctness and audit, not independent scaling of dozens of services. A modular monolith keeps one transaction boundary around “evaluate rules, write the recommendation record, and return the explanation”, which is what ACC-03, ACC-04, and REC-11 require. Modules can be split later if a real load boundary appears. The capacity target in NFR-05 does not require that split on day one.

### 11.2 Design rules

- The server decides eligibility. The apps render the decision and the reason codes. A modified client cannot widen a result set.
- Every calculator and rule execution pins a version. Reproducing a historical summary is a read of stored inputs plus that version, not a replay against today’s rules, unless an auditor explicitly asks for a replay.
- Commercial columns live in the commercial tables. The ranker module is not allowed to import them. The test suite enforces that.
- Brand-supplied data remains unverified until a reviewer changes its status. The consumer UI uses the status labels in FRS section 19.
- Critical extracted fields, when extraction exists in Phase 2, stay in a draft state until a human confirms them.
- Health events are excluded from product-analytics payloads and from error reports.
- Localisation keys exist from the first screen. Phase 1 ships English values only.

### 11.3 API resources we expect to expose

Final paths are fixed in Phase 0. The capability set is:

- Consumer registration, profile, and consents.
- Assessments and the versioned summary.
- Recommendations and a single recommendation record.
- Product search by market and category, product detail, offers for a market, and compare.
- Lead creation, which requires a consent record for that recipient and payload.
- Click events and the redirect service.
- Brand product and document endpoints (write operations for brand tokens arrive in Phase 2; read and lead endpoints arrive in Phase 1).
- Admin review queue, product decision, and rule publish.

Authentication is bearer tokens for consumers and staff, with refresh rotation. Privileged publish and suppress operations require a recent MFA session.

### 11.4 Proposed runtime defaults, for confirmation in Phase 0

| Topic | Default we will use unless you change it |
| --- | --- |
| Access token | 15 minutes |
| Refresh token | 30 days, revoked on logout and on password or device reset |
| Admin session | 8 hours, MFA at sign-in |
| OTP | 6 digits, expires in 5 minutes, rate-limited per destination |
| Lab and label upload | PDF, JPEG, PNG; 10 MB per file; malware scan before storage |
| Under 18 | Registration stops. No profile is created. |
| Proprietary blend with no amounts | May be stored. Ineligible for dose-based ranking until amounts exist. The UI says the amount is unavailable. |

---

## 12. Application architecture

```mermaid
flowchart TB
  subgraph clients [Clients]
    mobile[ReactNative_Android_iOS]
    consumerWeb[Nextjs_Consumer]
    staffWeb[Nextjs_Admin_and_Brand]
  end

  subgraph platform [Platform_in_Nutrisign_cloud]
    edge[TLS_and_WAF]
    api[NestJS_modular_API]
    worker[Jobs_import_notify_freshness]
    rules[Versioned_rules_and_calculators]
  end

  subgraph data [Data_store_region_decided_by_Nutrisign]
    pg[PostgreSQL]
    files[Private_object_storage]
    cache[Redis]
    audit[Append_only_audit]
  end

  subgraph external [Services_contracted_by_Nutrisign]
    otp[SMS_and_email]
    analytics[Product_analytics_no_health_payload]
    sellers[Authorised_seller_websites]
  end

  mobile --> edge
  consumerWeb --> edge
  staffWeb --> edge
  edge --> api
  api --> rules
  api --> worker
  api --> pg
  api --> files
  api --> cache
  api --> audit
  worker --> pg
  worker --> files
  api --> otp
  api --> analytics
  api --> sellers
```

**Request path.** The apps talk only to the API over TLS. The API loads the user’s current consent and profile, runs sufficiency, safety, and market gates, then match and rank, and writes the recommendation record in the same operation as the response. Seller websites are opened afterwards through our redirect, which records the click and appends the tracking parameters you approve. Brands never receive a health payload from that redirect.

**Staff path.** Admin and brand users share the web application. Authorisation is checked on every API call from the role and the organisation id on the token, not from a hidden screen. Brand tokens fail closed on any consumer clinical endpoint.

**Data path.** PostgreSQL holds structured product, rule, consent, assessment, and lead data. Object storage holds labels, certificates, and lab uploads. Audit rows are append-only. Redis holds sessions and short-lived catalogue caches that are invalidated when a product is suspended.

**Operating path.** The worker runs import commits, sends transactional messages, and raises freshness alerts when price, URL, or document dates pass the threshold you configure. It does not change a safety rule.

### 12.1 Recommendation flow

```mermaid
flowchart LR
  snap[Input_snapshot]
  enough[Data_sufficiency]
  ask[Ask_or_show_insufficient]
  safety[Hard_safety_gate]
  market[Market_gate]
  match[Need_state_match]
  rank[Suitability_rank]
  why[Reasons_cautions_evidence]
  out[Compare_seller_link_or_consented_lead]

  snap --> enough
  enough -->|required_input_missing| ask
  enough --> safety
  safety --> market
  market --> match
  match --> rank
  rank --> why
  why --> out
```

A product removed by the safety gate or the market gate is absent from the ranked list. Where the rule is a caution rather than a hard exclusion, the product can remain with the caution text, and the purchase link follows the rule you wrote. Where market status is unknown, there is no purchase link.

### 12.2 Logical deployment

Production runs in the region you select. We recommend an India region and will cost nothing into this document either way. Staging is a smaller copy of the same topology with no real consumer data. Builds produce a mobile binary and a web and API release. Production deploy is a pipeline action by a role you control, after the staging checks pass.

Mobile binaries are distributed by Google Play and the App Store. That distribution channel is global by platform design. **Data residency follows the cloud region you choose**, which is independent of where a shopper’s app binary was downloaded.

---

## 13. Recommendation engine

### 13.1 What the engine is

A versioned, testable rules and formula component inside the API. Authors work in the admin UI. A second person publishes. Each published version is immutable. Rollback points traffic at a previous version; it does not rewrite history.

We will not place a general-purpose black-box rules product in the middle of clinical decisions unless you later require a named product. A small set of explicit rule types is easier to test and to explain to a reviewer:

- Age window
- Pregnancy or lactation
- Allergen match
- Condition caution or exclusion
- Medication caution or exclusion
- Lab threshold caution, when you define the marker and the threshold
- Ingredient presence and per-serving amount
- Market, seller, and date window
- Dietary preference (for example vegetarian or vegan)
- Data missing, which yields “insufficient information” rather than a guess

Dose ceilings and upper limits are implemented only where you supply the numeric limit and the source. The engine will not invent a tolerable upper intake.

### 13.2 What the engine refuses to do

- It does not accept a free-text diagnosis as an output.
- It does not let a fee, a commission, a sponsor flag, or a merchandising pin change order or bypass a gate.
- It does not let user feedback publish a new rule.
- It does not call a language model to write the reason text. Reason codes are templates approved with the rule, filled with product name, amount, market, and evidence grade.
- It does not show a purchase link for a market whose status is missing, expired, suspended, or recalled.

### 13.3 Worked behaviour we will test before launch

The concrete rule rows come from you. The test harness will cover at least:

1. A hard exclusion (for example a declared allergy to an ingredient in the formulation) removes the product from recommendations and removes the purchase link.
2. A pregnancy flag plus a rule you mark as contraindicated does the same.
3. Unknown market status leaves no purchase link.
4. Two eligible products, one with a higher commission, keep the order produced by the suitability factors alone.
5. A recommendation stored under rule version N is still readable after version N+1 is published.
6. Publish is rejected when the publisher is the author, or when the attached tests have not passed.
7. A lead POST without a matching consent row is rejected and creates no brand-visible record.
8. A brand token requesting another brand’s product or lead is rejected.

---

## 14. Data architecture

Phase 0 delivers the logical ERD, the physical schema, and the migration approach. This section is the model we will take into that design. It follows FRS sections 15 to 21.

### 14.1 Principles

- Stable internal UUIDs. Names, SKUs, and GTINs are unique only where you ask for a business uniqueness rule, and they are never the primary key.
- Brand, legal organisation, product family, market SKU, formulation version, pack, seller offer, and evidence document are separate entities.
- Ingredient quantities are stored in normalised units, and the original label text and serving basis are kept beside them.
- Ingredient-level evidence, finished-product evidence, and claims are different tables.
- Market eligibility and purchase availability carry country or region and effective dates. A product being sold on a website is not treated as legal eligibility.
- Material fields keep source, submitter, verification status, reviewer, timestamps, and change history.
- Labels can carry a language. The original-language string is retained when a translation is added.
- Brand-supplied rows stay in submitted-unverified until review.

### 14.2 Entities

| Entity | Role |
| --- | --- |
| Brand | Commercial identity. Many products, many brand users. |
| Organisation | Legal entity: owner, manufacturer, importer, marketer, or seller. Roles are separate foreign keys. |
| Product family | Consumer-facing identity across packs. |
| Product SKU | Saleable pack in a market, with optional GTIN. |
| Formulation version | Time-bounded composition and label. |
| Ingredient master | Canonical name, synonyms, category, safety profile, regulatory profile, provenance. |
| Ingredient form | Chemical form, extract, strain, standardisation, or branded ingredient. |
| Product ingredient | Amount, unit, basis, marker, extract ratio, proprietary-blend flag, original label text. |
| Serving | Serving size, servings per pack, directions, maximum daily use, dosage form, age bounds. |
| Market authorisation | Status, licence reference, holder, valid from, valid to, market code. |
| Seller offer | Seller, price, currency, stock status, region, purchase URL, last checked, affiliate id. |
| Evidence record | Study, monograph, guideline, or dossier, linked to ingredient, product, claim, or safety statement. |
| Claim | Exact text, type, population, market, legal-review status, evidence link, approved wording, review date. |
| Quality document | Certificate or test, with issuer, scope, expiry, batch where relevant. A certificate is never stored as a blanket approval. |
| Product-market status | Discoverable, recommendation-eligible, and purchase-link flags, derived from review and rules. |
| Review event | Actor, decision, reason, timestamp, from-status, to-status. |
| Safety rule | Versioned predicate used by the engine. |
| Recommendation mapping | Need-state to ingredient, category, or product eligibility. Authored by your scientific owners. |
| Recommendation decision | The audit snapshot described under REC-11. |
| Lead and click | Consent reference, recipient, purpose, timestamp, tracking ids. Minimum personal data. |
| Consent | Subject, purpose, policy version, granted or withdrawn, timestamp. |
| User, role, organisation membership | Access control. |

### 14.3 Field groups we will implement

Identity, responsible parties, market, composition, serving and directions, nutrition facts, allergens and suitability, quality, evidence, claims, commercial offer, governance, and media, as listed in FRS section 17. The ingredient master follows FRS section 18. Verification statuses and consumer labels follow FRS section 19. Publication flags follow FRS section 20.

Nutrition-fact rows store value, unit, basis, source, and label version. Allergen and diet tags are structured. Claims cannot be generated from ingredient literature; a claim exists only as an approved string linked to evidence and a market.

### 14.4 Import

- Templates for CSV and XLSX are part of the admin release.
- Dry-run is mandatory and writes nothing public.
- Duplicate detection uses GTIN when present, plus brand, name, pack, market, and a formulation fingerprint. Two formulations that differ are not merged.
- On commit, a product with any failing child row stays unpublished. The operator receives a downloadable error file.
- Scheduled jobs re-check price, availability, seller URL, and document expiry against thresholds you set, and open a review task when a threshold is passed. They do not silently change an approved clinical field.

### 14.5 Illustrative product shape

The JSON example in FRS section 23 is the right external shape: identifiers, market, serving, ingredients with original label text, allergens, diet tags, market status, verification status, seller offers, evidence, and provenance. Phase 0 will publish the actual schema. `market_status` and `verification_status` remain explicit. An empty `seller_offers` array means there is nothing to link to, so the client shows no purchase button.

---

## 15. Security, privacy, and non-functional design

### 15.1 Security

| Control | Phase 1 design |
| --- | --- |
| Transport | TLS only. |
| Storage | Encryption at rest for the database, object storage, and backups. |
| Secrets | A secrets manager in your cloud account. Secrets are not stored in the repository or in the mobile binary. |
| Access | RBAC as in section 8. Privileged MFA with an authenticator app, subject to Q-19. |
| Admin protection | Separate staff roles, short admin sessions, full audit. |
| Application security | OWASP-aligned secure development, dependency review, code review, and vulnerability scanning in CI. |
| Files | Type allow-list, size cap, malware scan, private bucket. |
| Pen test | You commission it before public launch. We fix defects in the delivered code as part of launch readiness and retest with the tester. |
| Logging | Security and audit logs. Request logs exclude health fields and OTP values. |

A short threat-model note is a Phase 0 deliverable. It will cover account takeover, token theft, cross-brand data access, lead consent bypass, rule tampering, import of hostile files, and exposure of lab uploads.

### 15.2 Privacy

We will build the controls. Your counsel decides the legal basis, the notice, the retention periods, and whether any subprocessors may sit outside India.

- Purpose-specific consent, versioned, withdrawable.
- Collection limited to the field list you approve in Session 1.
- Brand users receive lead fields you list in Q-08 and nothing from the health profile.
- Analytics and crash reports receive product and screen events without clinical values.
- Access, correction, withdrawal, and deletion-request workflows are in the product.
- Deletion behaviour is implemented from your retention schedule. Our design intent is to remove the identifiable profile when the request is approved, and to retain only what counsel requires (for example an audit that a deletion occurred, or a lead record your contract obliges you to keep). We need that schedule before production health data is stored (Q-10).
- Processor and subcontractor terms are a contract item. We will disclose subprocessors we operate (for example the SMS provider you have chosen, error monitoring if you approve it).
- Breach notification steps will follow the timetable in the contract you set. This document does not invent a legal timetable.

Health data is not used for advertising. Marketing messages require a separate opt-in and can be turned off without closing the account.

### 15.3 Performance, availability, and recovery

| Target | Proposal |
| --- | --- |
| API latency | p95 at or under 2 seconds for ordinary profile and catalogue reads, on the load you agree. |
| Search | p95 at or under 3 seconds on that load. |
| Uptime | 99.5% in a calendar month, excluding a maintenance window you agree. |
| RPO | Within 1 hour, using point-in-time database recovery. |
| RTO | Within 4 hours for a regional service restore. |
| Capacity | Schema and application structure sized for 100,000 registered users and 10,000 products. Actual cloud size is chosen when the load profile is known, and can start smaller. |

These become testable acceptance numbers after Q-20. They are design targets in this draft, not a service-credit regime. Service credits, if any, belong in a later support agreement.

### 15.4 Accessibility and language

Web: WCAG 2.2 AA as the build target, including keyboard access and visible labels. Mobile: screen-reader labels, dynamic type that does not break the primary flows, and plain-language summaries. The clinical reviewers own the reading level of the medical-adjacent copy.

Indian languages are a later increment. The architecture will not hard-code English into components.

---

## 16. AI policy

### 16.1 In the product, Phase 1

The gap summary, the safety decision, the rank, and the consumer-facing reasons are produced by the versioned rules and formulas in section 13.

A language model is not on that path. It will not write clinical advice, diagnoses, product suitability, or reason text. No consumer health data is sent to a third-party model API in Phase 1.

This is the planning assumption until you answer Q-26. If you want a model in Phase 1, that is a scope change: we will need the provider, the region, the fields allowed to leave the platform, and your counsel’s position before any design work.

### 16.2 In the product, Phase 2 option

Label or lab extraction may pre-fill a draft. The provider is your choice. Ingredient amount, dose, allergen, warning, market authorisation, and claim text remain unpublished until a reviewer confirms them. The original file is kept. The UI shows the field as reviewer-confirmed, not as machine-verified, until that confirmation exists.

### 16.3 In delivery

Engineers may use coding assistants while writing ordinary source code, tests, and documentation.

They will not paste secrets, production health data, identifiable assessments, lead exports, or unpublished Nutrisign commercial terms into a prompt. Assistant output is reviewed and tested under the same code-review rule as any other change. Safety-rule tests are written and read by a person.

We will not train a model on your data or on consumer data, and we will not reuse that data for any other client. That restriction is also a contract condition in FRS section 27, and we accept it.

---

## 17. Delivery plan

### 17.1 Phase 0 — about 3 weeks

**Entry.** Written go-ahead, and attendance at the workshops. Draft clinical material can be incomplete; blockers must have an owner and a date.

**Work.** User stories, information architecture, clickable prototype of JRN-01, JRN-02, and JRN-04, plus a storyboard of JRN-03 and JRN-05. Logical ERD. API outline. Threat-model sketch. One safety rule taken from your table through authoring, second approval, test, and a visible consumer reason.

**Exit.** You accept the prototype and the ERD in writing, and v0.2 of this proposal is the baseline. Phase 1 does not start on silence.

### 17.2 Phase 1 — about 20 weeks

Clock starts when the Phase 0 exit is signed and the blocker queries are closed or explicitly waived. Weeks overlap.

| Milestone | Focus | Indicative window |
| --- | --- | --- |
| M1 | Environments, design applied from your brand or the placeholder, auth, consent, profile | Weeks 1–4 |
| M2 | Assessments, lab entry and upload, summary using the first approved formula | Weeks 4–8 |
| M3 | Catalogue schema, admin editing, import dry-run and commit | Weeks 6–12 |
| M4 | Rules engine, match, explanation, compare, tracked seller link | Weeks 10–15 |
| M5 | Leads, basic brand portal, audit, dashboards, incidents, data rights | Weeks 14–17 |
| M6 | Hardening, accessibility pass, test evidence, handover documents, store-build support | Weeks 17–20 |

Each milestone ends with a working demonstration on staging, not a slide.

Store review by Apple and Google happens after M6 and is outside the 20 weeks. We prepare the listing assets from copy you approve, submit from your accounts, and respond to review questions that are about the build.

### 17.3 Phase 2 and Phase 3

Scoped and scheduled only after Phase 1 acceptance, using the same requirement IDs. A Phase 2 start still needs the clinical and commercial owners named in section 20.

### 17.4 Governance during build

- A single Nutrisign product owner who can accept milestones.
- A weekly working session and a written decision log.
- Scope changes recorded against a requirement ID. A change that moves Phase 2 work into Phase 1 is estimated again before it is added.
- Staging is available to you from M1 onward.
- Acceptance of Phase 1 is the ACC list in section 9.8, on the rule pack you approved, using a demo catalogue you have signed off as realistic.

---

## 18. Ownership and handover

We accept the ownership position in FRS section 27, as a statement of intent for the contract:

- Custom source code, UI implementation of your design, database schema, the product data model, recommendation rules authored in the platform, and project documentation transfer to Nutrisign, subject to third-party components we will list.
- Open-source software remains under its own licences. We will deliver an inventory and will not introduce a licence that prevents you from owning and operating the service, without telling you first.
- Repositories, cloud accounts, the domain, store accounts, and analytics properties are opened in Nutrisign’s name. We work in them under access you can revoke.
- We do not reuse, disclose, or train models on Nutrisign or consumer data except as you authorise in writing.
- Handover includes code, diagrams, schema, API docs, deployment scripts, tests, manuals, and a transition period whose length is set in the contract. This draft does not set that length.

Warranty period, response times, and any post-launch support arrangement (FRS WP-09) are contract terms. They will be proposed with the commercial document, after scope is frozen. This technical proposal does not create a support SLA.

---

## 19. Query register

Please answer in a reply that quotes the ID. **Blocker** means Phase 1 build waits for it. **Confirm** means we will proceed with the stated default if you do not object in v0.2. **Later** means it does not block Phase 1.

### 19.1 Blockers

| ID | Question | Why it blocks |
| --- | --- | --- |
| Q-01 | What are the exact need-state codes for launch, and which micronutrients are in the first calculator set? | REC-01 and REC-05 have no content without this list. |
| Q-02 | Who is the named clinical owner for the questionnaire, the formulas, and the reference sources, and what is their sign-off path? | We will not invent targets. |
| Q-03 | Please supply the first hard-exclusion and caution table (age, pregnancy, allergy, condition, medication, dose) and the source for each row. | REC-03 and JRN-02 cannot be accepted on empty rules. |
| Q-04 | Which lab markers are manual-entry fields in Phase 1? | Drives the form, the units, and any threshold rules. |
| Q-05 | Please confirm that, in Phase 1, conditions and medicines are safety inputs only, and that condition-specific pathways are a later clinical release. | This is our reading of the launch sequence. A different reading changes scope. |
| Q-06 | Is Phase 1 escalation an in-app instruction plus an admin flag, or a staffed reviewer queue with a response target? | Changes the dietitian scope inside Phase 1. |
| Q-07 | Do you adopt the A–E evidence grades in FRS section 19, and who applies them to the seed catalogue? | REC-07 display depends on the rubric. |
| Q-08 | What is the exact field list of a qualified lead? Our proposal is name, mobile, email, city or region, product id, and need-state code, and never the health profile. | BR-06 and ACC-08. |
| Q-09 | Please confirm Phase 1 product authoring is admin entry plus spreadsheet import, and brand self-service submission is Phase 2. | The main scope boundary in this proposal. |
| Q-10 | Please provide the privacy notice, consent wording, retention schedule, grievance contact, and the form of data-processing terms. | Required before production health data is stored. |
| Q-11 | Must the production database, file store, backups, SMS, email, and any future model call remain in India? | Chooses region and which subprocessors are eligible. |
| Q-12 | Who approves consumer disclaimer copy and store-listing text, clinical and legal? | Store review and ACC consumer wording. |

### 19.2 Confirmations

| ID | Question | Default if you do not object |
| --- | --- | --- |
| Q-13 | Is the Phase 1 interface English only? | Yes. |
| Q-14 | Is an under-18 date of birth a hard registration block, with no child account? | Yes. |
| Q-15 | Who prepares and scientifically verifies seed products, and how many records do you expect at first production load? | You prepare them. We import. The 500–1,000 figure remains a business target, not a launch gate, unless you say otherwise. |
| Q-16 | Who are the pilot brands, and do authorised India seller URLs already exist? | None assumed. The demo can run on sample records you approve. |
| Q-17 | Are sponsored placements out of Phase 1? | Yes. The ranker still excludes commercial fields. |
| Q-18 | Should Phase 1 store commercial terms, while tax invoices stay on your finance process? | Yes. |
| Q-19 | Is authenticator-app MFA acceptable for privileged users? | Yes. |
| Q-20 | Please confirm the performance-test load, the monthly maintenance window, RPO within 1 hour, and RTO within 4 hours. | Those recovery numbers, a window you name, and a modest launch load we will propose in Phase 0. |
| Q-21 | Which repository host should the Nutrisign organisation use? | Your choice of GitHub or GitLab. |
| Q-22 | Which product-analytics and error-monitoring tools may we use if health fields are excluded? | Decided before M1. No tool is installed by default in production. |
| Q-23 | What is the public app name, and who owns the Apple and Google organisation accounts? | You own the accounts. The name comes from you. |
| Q-24 | Should a post-launch support arrangement be scoped only after Phase 1 acceptance? | Yes. It is not part of this document. |
| Q-32 | Please confirm import behaviour: a product with any invalid child row does not publish; other valid products in the file may publish; dry-run is mandatory. | That behaviour. |

### 19.3 Later decisions

| ID | Question | Notes |
| --- | --- | --- |
| Q-25 | Which cloud provider and region? | Discuss India regions on AWS, Azure, or Google Cloud. Account, root access, and billing sit with Nutrisign. |
| Q-26 | Do you want any AI API at all in Phase 1? | Our assumption is no. Phase 2 extraction needs a named provider, a region, and a cross-border decision. |
| Q-27 | If checkout is ever added, which gateway, who is merchant of record, and how is GST handled? | Examples you may later choose among include Razorpay, Cashfree, and PayU. No design work in this plan. |
| Q-28 | Please confirm WhatsApp, wearables, ONDC, external CRM, and FHIR stay out of Phases 0–1. | External CRM is Phase 2 when you pick a product. The others wait for their own scope. |
| Q-29 | Which Indian languages, if any, should be estimated after launch? | Architecture is ready. Translation and clinical review of the strings are a separate effort. |
| Q-30 | For Phase 2, will dietitians be Nutrisign staff, a partner clinic, or both? | Affects the workspace and the audit story. |
| Q-31 | May a future extraction provider process documents outside India? | Tied to Q-11 and Q-26. |

---

## 20. Dependencies Nutrisign supplies

Nothing in this table is a software module we will invent in parallel. Where a date slips, the milestone that needs it slips with it.

| ID | Dependency | Needed by | Blocks |
| --- | --- | --- | --- |
| D-01 | Product owner with authority to accept milestones | Phase 0 start | All phases |
| D-02 | Clinical reviewer named for formulas and safety rules | Session 2 | M2 and M4 content |
| D-03 | Approved questionnaire and field list | End of Phase 0 | M2 |
| D-04 | First formula set and reference sources | End of Phase 0 | M2 |
| D-05 | First safety-rule table | End of Phase 0 | M4 and ACC-04 |
| D-06 | Evidence rubric and who grades seed products | End of Phase 0 | Truthful evidence labels |
| D-07 | Disclaimer and empty-state copy | Before store submission | Public launch |
| D-08 | Privacy notice, consent text, retention schedule, grievance contact | Before any production health data | Production |
| D-09 | Logo, app icon, wordmark, colour values, type, tone of voice | M1 if the first staging build should look final; otherwise placeholder until you deliver | Brand fidelity |
| D-10 | Domain name and DNS access | Before production | Launch |
| D-11 | Cloud account, billing, region decision, root access held by you | Before staging in your account | M1 in your cloud |
| D-12 | GitHub or GitLab organisation | Phase 0 | Repository handover from day one |
| D-13 | Apple Developer and Google Play organisation accounts | Before M6 submission | Store launch |
| D-14 | India SMS: DLT registration, header, OTP template, and the SMS contract | Before mobile OTP in production | CON-01 on mobile. Email OTP can proceed earlier. |
| D-15 | Email domain authentication (SPF, DKIM) and the email provider | Before production mail | OTP and service messages |
| D-16 | Catalogue reviewer and regulatory approver named | Before seed import | Going beyond sample data |
| D-17 | Sample products, labels, and seller URLs for the prototype and acceptance | Phase 0 and M6 | JRN-01 acceptance |
| D-18 | Lead-field definition and brand commercial terms | Session 3 | M5 |
| D-19 | Pen-test vendor engaged before public launch | Before launch | NFR-01 public-launch gate |
| D-20 | Payment-gateway merchant account | Only if a future phase adds checkout | Not Phase 1 |

**Brand assets.** When D-09 arrives we need a vector wordmark, a 1024 px app icon, adaptive-icon foreground, a splash mark, hex colours, and confirmation that we may embed the fonts. We do not design the logo inside this engagement.

**Placeholder.** If D-09 is late, M1 uses a neutral type and a single colour so engineering can proceed. Applying the final identity later is skinning, provided the assets arrive before store submission.

---

## 21. Assumptions

1. One squad, as listed in section 4, works on this product as the primary engagement.
2. Phase 1 commerce is referral and consented lead. Nutrisign is not seller of record in this plan.
3. Clinical, legal, and brand content arrive from Nutrisign. Review comments on a build return within five business days so the milestone clock can hold.
4. The first safety pack contains on the order of tens of rules, not an open-ended medical knowledge base. A much larger rule project is estimated when the table is seen.
5. English is the only shipped language in Phase 1.
6. Android and iOS ship from React Native. We will not also write Kotlin and Swift applications inside Phase 1.
7. The demo and acceptance catalogue is data you approve. Production scale of 500–1,000 verified products is your operational project, using our importer.
8. Third-party service charges are billed to accounts you own.
9. Hosting and AI providers are unconfirmed. The application design does not depend on a single cloud’s proprietary application service.
10. “Included” in section 9 means included in the phase named there. It does not mean included in a fixed fee. This document sets no fee.
11. FRS assumptions we have adopted, and which you may still overturn by answering the query register: India launch, adults only, referral commerce, no disease prediction in the MVP, international data allowed in the model, purchase links only for reviewed markets.
12. A qualified Indian food-regulatory, e-commerce, and privacy review of the operating model remains your action, as the FRS recommends, before public launch.

---

## 22. Risks that move the schedule

| Risk | Effect | What we will do |
| --- | --- | --- |
| Clinical rules or formulas arrive late | M2 and M4 can be built against fixture rules, and cannot be accepted | Keep fixture and production rule versions separate. Acceptance uses only your signed rules. |
| Q-09 is answered by pulling brand self-service into Phase 1 | Phase 1 grows by several weeks | Reissue the schedule in v0.2 before build starts. |
| SMS DLT approval is slow | Mobile OTP in production waits | Ship email OTP first. Mobile OTP switches on when the template is approved. |
| Store review objects to health wording | Launch date moves | Submit only copy Q-12 has approved. We will not improvise medical claims in the listing. |
| Seed catalogue is empty | Acceptance uses labelled sample products | JRN-01 still runs. A public catalogue launch waits for D-17. |
| Residency decision (Q-11) arrives after environments are built in the wrong region | Rebuild of staging and production | We will not create the production project until Q-11 and Q-25 are answered. |
| Scope of “basic” brand analytics or commercial terms expands into invoicing and payouts | Finance system work | Keep invoice generation outside Phase 1 unless a change is written down. |

---

## 23. Next steps

The cover note is the version of this list meant to be emailed. The contractual sequence is:

1. Nutrisign reviews v0.1 and returns query answers and comments, ideally within 10 business days.
2. The four workshops in the companion agenda are held.
3. We issue v0.2 as the agreed baseline.
4. You give written go-ahead for Phase 0.
5. You accept the prototype, ERD, and sample rule, or you send a single consolidated set of changes.
6. You give written go-ahead for Phase 1.
7. Milestones M1 to M6 are demonstrated on staging.
8. Phase 1 is accepted against section 9.8.
9. Store submission is made from your accounts, and the handover checklist is signed.
10. A commercial proposal and any support or Phase 2 scope are separate documents, issued against the baseline. They are not part of v0.1.

---

## 24. Glossary

Terms below are used as in the FRS glossary. Short forms are repeated here for readers of this proposal alone.

| Term | Meaning in this proposal |
| --- | --- |
| Need-state | A structured nutrition or wellness need derived from assessment inputs. It is not a medical diagnosis. |
| Hard safety gate | A mandatory rule that excludes or suppresses a product regardless of match score or commercial value. |
| Market eligibility | Reviewed status for a defined product, claim, seller, and jurisdiction during a stated period. |
| Qualified lead | A user enquiry with explicit consent to share defined contact information with a named brand or seller. |
| Evidence grade | Your internal assessment of evidence for a specific ingredient or product, outcome, and population. It is not a regulatory approval. |
| Product family / SKU | The consumer-facing product concept, and the specific saleable pack or market variant. |
| RPO / RTO | Recovery point objective / recovery time objective. |
| Phase 1 | The MVP build corresponding to FRS Release 1, as bounded in this document. |
| DLT | The Indian telecom registration required before application SMS can be sent. |

---

*End of version 0.1. Please reply by query ID. Version 0.2 will replace this draft as the baseline for Phase 0.*
