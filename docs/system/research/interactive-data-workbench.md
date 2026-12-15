# NAPMS-2 — Interactive Data Workbench and Dataset Manipulation Patterns

**Status:** RESEARCH / PROPOSED — 2026-12-15. Independent system-analysis research, not an accepted model, requirement, architecture, delivery scope or implementation decision.

**Consumer:** Communication Set Workbench Use Case Modeling.

## 1. Scope, baseline and method

This report investigates user goals in interactive work with many structured artifacts, not the existence of the owner-confirmed Workbench need. The unit of analysis is a meaningful user outcome, not a menu item, algebraic operator or technology. The result is a candidate catalog and gap assessment, not a replacement Use Case Model.

Repository baseline: [main c6948e8d](https://github.com/lehater/napms-2/tree/c6948e8d5e31d08cfa341e4647c94457fcf17319). Read repository and documentation instructions and placement rules ([AGENTS](../../../AGENTS.md), [documentation instructions](../../AGENTS.md), [structure](../../structure.md)); examined relevant portions of [Vision](../../product/vision.md), [Capability Map](../../product/capability-map.md), [Operational Scenarios](../../product/operational-scenarios.md), [Roadmap](../../product/roadmap.md), [Functional Model](../functional-model.md), [Domain Model](../../domain.md) and [Engineering Profile](../../engineering/README.md).

The unaccepted comparison target is [Use Case Model at fab055d7](https://github.com/lehater/napms-2/blob/fab055d76386d385061f7bb871ce41e56ce52fbb/docs/system/use-cases.md), blob 720096c4c1409984f2502da96a6ffbbefd1b13f3. At inspection this branch was seven commits ahead of main, zero behind, with one added file (156 lines). UC-01–03 are owner-confirmed in detail; UC-04, operand selection and UC-12 are proposed; UC-13 is an owner-raised need with proposed scope. UC-05–11 remain catalog-level or composition notes. Coverage in this report means presence of the goal in this checkpoint, not acceptance or requirements completeness.

Method: purposive cross-class sampling of empirical studies, a review of data preparation, and documented capabilities of catalog, table explorer, preparation, SQL and GIS tools. Extract recurring problems, normalize actor goals, consolidate equivalent mechanisms, test the goals against OS-05 and CAP-06/12, and separate new goals from existing use cases and prospective cross-capability scenarios. Evidence is cited in section 10. Product documentation establishes existence of practices, not prevalence, effectiveness or NAPMS-2 necessity. Recommendations are reasoned transfer hypotheses.

Placement: system-level behavioral analysis in docs/system/research/, following docs/structure.md ownership rules; not engineering-method research or accepted product definition. Prior mathematical research PR #205 is referenced by the models; its research document was not accessible on main (404) and is not required for this user-goal analysis. No accepted model or working UC branch is changed.

## 2. Evidence and synthesis

### 2.1 Findings supported by external evidence

- Empirical interview studies distinguish finding data, wrangling and profiling; data exploration is iterative and profiling remains relevant even for directed analysis [E01, E02]. A data-preparation review distinguishes profiling, matching, mapping, transformation and repair [E03]. Thus knowing what to transform does not imply knowing whether it is fit for a task.
- Catalogs support asset search using multiple descriptive properties, contextual inspection and related assets; bookmarks provide direct return to useful assets [E04, E05, E06]. A catalog and a dataset explorer solve different search scopes.
- Table explorers and preparation tools support progressive filtering and summaries of a selected dataset, including distinguishing samples from full populations [E07–E10]. Preview alone is not a profile; row counts alone are not coverage measurements.
- Preparation tools support explicit multi-input construction and repeated operations [E11, E12]. GIS distinguishes selecting features by a spatial relation from actually clipping their geometry, and supports ephemeral results with explicit persistence [E13–E15]. This is a closer analogy to communication coverage than relational row equality.
- Existing tools offer alternative ways to recover previous results and repeat work: persistent filter criteria, project operation history and reusable processing flows [E16–E18]. These are not equivalent storage objects and are not universally required.
- Reconciliation tools expose candidate associations requiring judgment; quality tools distinguish measurement and expectation checks [E19, E20]. A successful transform is not proof of data suitability or truth.

### 2.2 Transfer constraints

For a compatible typed universe U, communication coverage is a set S of correlated address-pair and traffic values, not a bag of table rows. Two different decompositions can express the same coverage; equal marginal projections can express different joint coverage. Representation-only consolidation must preserve S. For a requested semantic region R, selecting entire objects or descriptive regions intersecting R differs from deriving S intersect R. Example: a region covering ports 80–90 that matches port 85 is not itself a subset limited to port 85. Matching raw source text is a separate evidence operation and does not establish normalized semantics. No row-wise SQL JOIN, DISTINCT, GROUP BY or null-fill rule is assumed to implement a semantic goal.

Membership validity, assertion meaning, applicability, completeness, time and provenance are separate. Mathematical compatibility is necessary for exact algebra; contextual comparability is additional for claims about actual configurations, observations or policy. Unknown membership is not a wildcard; absence, failure, unavailability, incomplete evaluation and a known empty set are different outcomes. A syntactically valid set can be unsuitable for a particular decision. A set of observed communications does not establish unobserved traffic or authorization.

Minimum context granularity remains set-level. Do not invent regional attribution. Do not overwrite acquired evidence, automatically mutate saved sets or require recognition for ordinary work. Preserve applicable read/search/export authority including results, snippets, counts, metadata and related-asset suggestions. Derived results and queries may not bypass source-specific authority.

## 3. Problem map

| Area | User need and characteristic situation | Desired outcome | Established approach / evidence |
| --- | --- | --- | --- |
| Discover | Unknown data location, many snapshots and similarly named objects | Find relevant eligible artifacts, objects or fragments with match evidence and search bounds | Catalog/faceted search, text or structured predicates, related-asset discovery [E04, E05, E07, E08] |
| Understand | Unknown content of a selected object; wide or heterogeneous data | Understand composition, salient values, coverage, anomalies and scope | Profiling, exploration, preview, progressive focus [E01–03, E07, E09, E10] |
| Judge fitness | Several sources, incomplete observations, failed interpretation, stale or incomparable contexts | Determine whether data can support intended use and what remains uncertain | Context inspection, quality indicators, explicit checks [E05, E19, E20] |
| Organize | Too many artifacts to remember; repeated selection for a task | Describe, find again and assemble relevant references without duplicating content | Descriptions, groups, labels, collections, bookmarks, saved criteria [E04, E06, E12, E16] |
| Construct | Desired result not present in any one input | Reusable result from selected or directly specified fragments; retain semantic correctness | Filtering, composition, partition, correction, overlays [E03, E11, E13, E14] |
| Compare | Need to establish shared, missing, excess, equivalent or related coverage | Meaningful relation findings and actionable derived subsets | Comparison and overlay, matching, duplicate detection [E03, E13, E21] |
| Iterate and recover | Explore alternatives, refine result, return to operands or earlier results | Continue without loss of relevant work or forced persistence | Temporary values, immutable inputs, independent results, optional history [E14–18] |
| Repeat and explain | Same task recurs, another user needs evidence, a result becomes questionable | Find usable prior result; where needed repeat a procedure or substantiate a claim | Named snapshots, saved criteria, replayable histories, lineage [E05, E16–18] |
| Enrich | Address-based data lack known business meaning | Attributable associations, unresolved alternatives and reusable context-qualified selections | Reconciliation, reference matching, quality checks [E03, E19, E20] |
| Deliver | Need to use the result outside current task or tool | Retained usable value or faithful representation | Explicit saving and external representation [E11, E15] |

The map groups problems, not mandatory stages. A user may discover and inspect, save a set, later rediscover it, compare with a new input, then inspect the difference. Statistical inference, predictive modeling and general reporting are outside the selected problem unless a concrete goal justifies them.

## 4. Unified candidate goal catalog

R-IDs are research identifiers, not proposed final UC IDs. Some rows are subgoals or lifecycle families rather than separate user-level UCs: the final column and section 5 specify consolidation. 'Inputs' are conceptual, not interface signatures.

| ID | Use Case / goal family | User goal | Inputs | Result | Examples | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | Maintain reusable sources | Obtain a reliable reusable acquisition reference | Source description | Identified maintained source | Dataiku datasets, Power Query connectors | E12, E22 |
| R02 | Obtain and retain data | Bring relevant evidence into scope | Source or supplied artifacts | Identified retained source data, outcome | Dataiku, Tableau Prep | E10, E11 |
| R03 | Retrieve known evidence | Reuse an existing snapshot or object | Identity or identifying metadata | Selected available evidence and context | OpenMetadata, DBeaver | E04, E05, E23 |
| R04 | Interpret source-native data | Obtain a faithful usable semantic representation | Raw data and type/interpretation | Normalized data or explicit outcome | Power Query, OpenRefine (analogy only) | E03, E12 |
| R05 | Discover relevant data | Find unknown-location data by criterion | Corpus, scope, metadata/content/coverage criteria | Identifiable matches, evidence, evaluation limits | OpenMetadata, Datasette | E04, E05, E07 |
| R06 | Explore and profile a dataset | Learn what a selected unfamiliar dataset contains without a preformulated target predicate | Selected artifact or set | Descriptive characteristics and narrowed focus; no forced mutation | Power Query, OpenRefine, Dataiku | E01, E02, E08–10 |
| R07 | Assess data fitness | Decide whether evidence is suitable for a specified intended use | Selected data, context and intended criteria | Fit/limitations/incomparability findings with reasons | OpenMetadata, Dataiku checks | E05, E20 |
| R08 | Describe reusable assets | Make retained material recognizable to self or others | Asset reference and descriptive metadata | Updated discoverable description without changed content | Power Query, OpenMetadata | E06, E12 |
| R09 | Curate and return to useful assets | Keep a task-relevant selection of references for later reuse | References and user intent | Re-findable selection; no implicit union or copying | data.world bookmarks, Dataiku zones | E06, E24 |
| R10 | Reuse a selection criterion | Repeat discovery or selection without rebuilding criteria | Defined search/filter, scope and binding | Reusable criterion, evaluated with stated scope/time | DBeaver filters, Datasette canned queries | E07, E16 |
| R11 | Construct a set directly | Express coverage without existing evidence | User-specified normalized value | Valid contextualized set or rejection | QGIS create layer (analogy), table editing | E15, E25 |
| R12 | Derive a subset | Isolate relevant coverage | Set and semantic predicate/region | New exact subset | QGIS clip, OpenRefine facets (analogy) | E08, E13 |
| R13 | Combine coverage | Build one set from multiple operands | Compatible sets | Semantic union or selected composition | QGIS overlay, Tableau Prep union (different semantics) | E11, E13 |
| R14 | Separate coverage into parts | Use common, differing or criterion-defined pieces independently | Set(s) and partition criterion | Identified reusable parts with specified remainder/overlap semantics | QGIS selection/overlay | E13, E14 |
| R15 | Modify intended coverage | Deliberately add/exclude/correct proposed coverage | Set, additions/exclusions or replacement intent | New contextualized value; original unchanged | OpenRefine, QGIS editing (analogy) | E08, E15 |
| R16 | Restructure without changing coverage | Simplify a description without semantic change | Valid normalized set | Equivalent coverage in changed representation | Data preparation, spatial overlay/generalization (analogy only, not approximation) | E03, E13 |
| R17 | Compare selected sets | Establish common and distinct coverage and meaningful relations | Compatible sets and comparison intent | Relation findings and reusable differences/intersection | QGIS overlay, DBeaver compare (row analogy) | E13, E21 |
| R18 | Discover equivalent or related sets | Find possible reusable substitutes, overlapping or contained sets in an unknown corpus | Reference set or coverage predicate and corpus scope | Related candidates, exact relation or explicitly approximate finding | Catalog related-asset discovery, GIS relation query | E04, E13, E14 |
| R19 | Iterate with alternative results | Try another derivation without losing usable current operands | Available input and intermediate values | Multiple independently usable results and explicit selection | QGIS temporary layers, Tableau Prep flows | E11, E15, E18 |
| R20 | Save, retrieve and manage a result | Preserve selected results as reusable immutable snapshots | Valid contextualized value and lifecycle intent | Named set, retrieval, rename or removal outcome | QGIS save layer, OpenRefine projects | E15, E17 |
| R21 | Resume an interrupted investigation | Recover selected inputs, criteria and working results after interruption | Previous work state or explicit retained checkpoints | Sufficient recovered material to continue | OpenRefine projects, QGIS temporary vs persistent layers | E15, E17 |
| R22 | Repeat a proven procedure | Apply the same preparation to another comparable input or time | Procedure, parameters and new eligible inputs | New result with repeat conditions and outcome | OpenRefine history replay, Dataiku flow | E17, E18 |
| R23 | Explain evidence and derivation | Understand material origin, assumptions and when necessary how result was obtained | Result and available context/evidence | Substantiated explanation with gaps explicitly marked | OpenMetadata lineage, Dataiku flow | E05, E18 |
| R24 | Associate and enrich | Relate anonymous content to known domain entities | Set and reference knowledge | Attributable matches, partial/ambiguous/unresolved cases | OpenRefine reconciliation | E03, E19 |
| R25 | Select by domain meaning | Reuse only coverage satisfying chosen recognized associations or assessment findings | Context-qualified set and findings | New exact selected coverage with unresolved handling | OpenRefine reconciliation/facets, spatial relations | E08, E13, E19 |
| R26 | Resolve ambiguous or conflicting findings | Decide or preserve alternatives without inventing facts | Candidate associations or evidence claims | Explicit resolution, unresolved or escalated outcome | OpenRefine reconciliation, Dataiku checks | E19, E20 |
| R27 | Deliver a usable representation | Transfer the selected normalized result | Value, target format and authority | Faithful representation or explicit failure | Tableau Prep output, OpenRefine export | E11, E17 |
| R28 | Assess conformance to expectations | Determine whether data/result satisfies explicit criteria | Dataset or coverage, meaningful expectations | Pass/fail/unknown findings and evidence | Dataiku checks, Power Query profiling | E09, E20 |

Mass processing is generally an extension of a goal (e.g. independently normalize multiple snapshots, compare many candidates, apply one selection to several operands), not a new UC. A genuinely new reusable batch policy, scheduled recurring processing or cross-input atomic guarantee would need a distinct need. For R14 a disjoint/exhaustive partition is a specific contract, not assumed for any group of outputs. For R16 no GIS simplification that changes geometries is proposed; the analogy is representation preparation only.

## 5. Gap analysis against the working Use Case Model

Legend: **F** fully represented as a goal, even if not yet detailed; **P** partially represented; **N** not represented as a goal; **L** subsequent development; **X** outside scope/not applicable. No F rating implies acceptance, implemented functionality or sufficient exception coverage. Recommendations distinguish missing outcomes from missing mechanisms.

| Research ID | Rating | Current UC / rationale | Recommended treatment |
| --- | --- | --- | --- |
| R01 | F | UC-01 details source lifecycle | No new goal |
| R02 | F | UC-02 details acquisition and retention | Preserve independent outcomes |
| R03 | F | UC-03, operand selection; UC-09 for named values | Keep retrieval distinct from discovery |
| R04 | F | UC-04 proposed complete type-specific interpretation | Keep validity/absence/failure guarantees |
| R05 | F | UC-13 explicitly proposed corpus discovery with metadata, raw and semantic modes, preview and fragment reuse | Review F-28/31/32 coverage; refine evaluation limits, no new UC |
| R06 | P | UC-03/13 inspection and OS-05 unfamiliar-set inspection; no explicit characterization without a known criterion | Add candidate Explore/Profile Data goal; independent when comprehension is the outcome |
| R07 | P | UC-03/04/12/13 expose context, validity and limitations; UC-07 comparison but no task-relative fitness outcome | Explicit inspect/assess scenario; separate UC only if user needs an independent assessment |
| R08 | P | UC-01 source descriptions, UC-08/10 named-set lifecycle; saved sets name only, other descriptive metadata unresolved | Extend lifecycle if justified; distinguish user description from immutable evidence |
| R09 | N | UC-09/10 identify/retrieve/manage individual named sets; no cross-artifact curated references | Candidate organize/curate goal; use one minimal mechanism, validate at corpus scale |
| R10 | N | UC-13 refinement but no retained criteria; UC-09 retrieves values rather than selection definitions | Candidate later enhancement if repeated search is frequent |
| R11 | F | UC-12 explicit valid direct input | No separate admission function required |
| R12 | F | UC-06 and UC-13 fragment extraction | Distinguish display filter, whole-object selection and semantic subset |
| R13 | F | UC-06 plus owner composition note | Elaborate multiple operand semantics |
| R14 | P | UC-06/07 can derive and reuse several pieces; no explicit partition/remainder guarantee | Add UC-06/07 scenario where independently usable parts matter; no new operator mandated |
| R15 | F | UC-06 explicit manual add/exclude; UC-12 direct specification | Do not edit historical evidence; a correction is a new value |
| R16 | F | UC-05/F-32 coverage preservation | Verify equivalence, not row-count alone |
| R17 | F | UC-07 catalog and composition note; F-32 defines semantic relations | Elaborate comparison results and context limitations |
| R18 | F | UC-13 includes overlap, containment and equality corpus search | Explicit reference-set query scenario within UC-13; ranked similarity optional and not exact equality |
| R19 | F | Owner composition note explicitly permits intermediate reuse and immutable inputs | Make branch/reuse/inspect behavior demonstrable; no new session entity |
| R20 | F | UC-08/09/10 catalog; F-31 and Domain Model explicit | Preserve named snapshots and independent lifecycle |
| R21 | P | Explicit saved checkpoints can recover selected values; exact working context recovery not promised | Clarify minimum lifetime and loss boundary; defer persistent resumable session |
| R22 | L | Procedure replay not in catalog; manual reuse of operands exists | Defer recipes/automation until recurring tasks demonstrated |
| R23 | P | UC-03/04/13 and F-28/31/32 preserve context; full transformation lineage deliberately optional | Ensure available evidence, limitations and distinct meanings inspectable; defer exact derivation history |
| R24 | L | Explicit future CAP-07/01/02 scenario in working model | Elaborate as prioritized adjacent product outcome, not generic CAP-12 joins |
| R25 | L | Same future scenario explicitly anticipates association and finding filters | Validate exact subset and unknown handling in integrated use cases |
| R26 | L | Future recognition notes preserve ambiguity; no resolution/knowledge feedback goal elaborated | Candidate governed confirmation/correction or knowledge contribution; retain alternatives |
| R27 | F | UC-11/F-33 explicit faithful conversion | No silent partial export |
| R28 | P | UC-04/12 validate semantic admissibility; UC-07 provides relations, but no explicit user expectation check | Use composition/comparison for user-specified coverage constraints; defer general rule engine |

Count: F 14, P 8, N 2, L 4, X 0 (28 relevant goals, no claim of complete product coverage). General relational schema design, unrestricted row joins, imputation of unknown communication membership, predictive modeling, generic BI reporting and automatic device updates are excluded rather than counted as gaps. R06 and R07 are distinct outcomes (describe vs decide fitness) but may be combined in one actor-goal scenario if no independent user task emerges. R18 is not a separate similarity-search capability. R09 and R10 concern different artifacts: reference collection vs query definition; a saved set is neither.

## 6. Practical semantics and counterexamples

These examples are analysis tests, not design specifications.

1. Unknown corpus: a user searches authorized retained artifacts for a criterion. Results distinguish metadata hits, original text hits and semantic coverage matches. An unavailable original or unnormalized type is unevaluated, not negative evidence. Preview and whole-object selection do not implicitly union or trim coverage.
2. Profile without prior predicate: inspect an unfamiliar communication set and characterize address families, protocol/traffic composition, meaningful ranges, observed time/scope and semantic limitations. Counts of description regions may differ after equivalent restructuring. A profile must name the unit (description regions, distinct values, or mathematically defined coverage measure); no expansion of a huge set into elementary rows is required. Any estimate/sample states its scope and limitations; it cannot establish exact absence or equality.
3. Fit for task: a complete interpretation of old configured data is not evidence that the same state exists now; a valid observed set from one interval cannot establish all permitted communications. User sees the known limits and selects the intended comparison scope. Do not invent a universal confidence score.
4. Compose from fragments: two sets each contain a region covering a requested condition; compare or clip, retain the requested fragments, union them and inspect the new value; reuse both original operands for another result without first saving all results. Saving one result creates a new named immutable entity. The original source or prior saved entity remains unchanged.
5. Curate: keep references to a raw snapshot, a locally identified ACL and a named derived set for a task. Collection membership says nothing about semantic compatibility, equality, provenance or shared authority. An expired/deleted/inaccessible member is handled explicitly; membership never extends retention or authority unless separately required. A collection is not a Communication Set.
6. Reuse criterion: a query evaluated against the current eligible corpus may return different objects than yesterday. A retained named result is fixed; a query pinned to immutable identities has another reproducibility contract. Avoid treating a dynamic view as an immutable result.
7. Compare and profile: equal coverage in different decompositions does not imply equal source context. Equal per-dimension summaries do not establish equal joint coverage. Use exact relations where claiming equality; similar summaries can at most guide further inspection. An observed/configured comparison does not, by itself, prove missing authorized access.
8. Enrich: recognized, partially recognized, ambiguous and unresolved portions remain distinguishable; selecting by a business association does not silently convert an inferred match into a fact or discard ambiguity. A user correction or confirmation must enter the appropriate domain knowledge responsibility, not silently rewrite an observation.
9. Check expectations: user-defined set B should cover A and not include prohibited region C. Exact inclusion/disjointness and reusable violating fragments can express the goal using F-32; data validity checks are different. If universe compatibility or contextual basis is missing, report that rather than a false pass/fail.

## 7. Recommendations by need and maturity

These are proposed modeling priorities, not an MVP commitment.

### 7.1 Material gaps to address during current modeling

- **P1 — R06: Explore/Profile Data.** Make independent exploration of unfamiliar data explicit, even when no search criterion or transformation is known. Begin with characteristics relevant to the Workbench, not an unrestricted statistics platform. Support progressive refinement and selection as existing UC-06/13 behavior.
- **P1 — R07/R23: assess usable context and limitations.** Ensure a user can tell what data represents, when and where, whether complete for the intended purpose, and what cannot be concluded. Use explicit known/unknown outcomes and scope, not generic scoring. A single inspect/assess goal may cover both; preserve independent invocation.
- **P1 — R05/R18: corpus discovery responsibility.** UC-13 already exists; it needs acceptance and functional traceability, not another UC. Explicitly support discovery of related coverage and distinguish raw text, normalized matching, local object identity, access and completeness of evaluation. Do not mandate automatic normalization or a search index.
- **P1 — R12/R14/R17/R19: closed composition.** Elaborate independent reusable fragment outputs, selected whole objects vs clipped subsets, explicit intent to alter coverage, and intermediate/alternative results. A partition or two-way difference may yield multiple independently usable pieces. Preserve exact relations and context. This is completion of existing UCs.
- **P1 — R21: working-value availability.** Define the functional guarantee for reuse while work is in progress, how the user can retain a value explicitly, and when unsaved values may be lost. Do not silently require persistent sessions. Cross-restart recovery is a separate conditional goal.

### 7.2 High-value practical enhancements

- **P2 — R08/R09:** make useful material recognizable and re-findable, first through names/descriptions and a minimal curated reference selection if needed. Validate whether a task collection across source snapshots, objects and named sets solves a real repeated task. Tags, folders, favorites, pinning and recent items are mechanisms, not five user goals. Favorites represent deliberate salience; recent items represent history and are not a substitute for deliberate grouping.
- **P2 — R28:** formulate targeted coverage expectations as compare/derive scenarios where a user needs an explicit verdict and exceptions. No general quality rule engine.
- **P2 — mass work:** avoid unnecessary per-object repetition where the same intent applies to many compatible inputs, but report independent outcomes; batch acquisition/normalization already fits UC-02/04. Do not assume transactional grouping or automatic conflict resolution.

### 7.3 As the corpus grows

- R09 curated task selections may be more valuable as repeated navigation cost increases. Sorting, grouping and filtering are ways of finding/organizing; user-owned persistent groups require distinct retention and authority rules.
- R10 reusable criteria when the cost of rebuilding searches is demonstrated. Prefer a single way to repeat a selection before introducing both query library and saved views. Re-evaluation scope, identity binding and availability must be explicit.
- R18 corpus equivalence/overlap search already fits UC-13. Exact relations and distinct context matter more than ranked similarity. Introduce heuristic ranking only for a demonstrated discovery task, with interpretation limits.
- R21 persistent recovery, R22 repeatable procedures and more extensive provenance become worthwhile when interruptions, recurring preparation, reproducibility or handoffs have measurable cost. Named snapshots already provide stable values; they do not capture all prior working state or procedure logic.

### 7.4 Subsequent domain-assisted product development

R24–26 are particularly relevant to owner-confirmed integrated direction. Recognition and association filtering need an explicit goal to review incomplete/ambiguous associations, and potentially contribute missing knowledge or correct existing knowledge under CAP-01/02 responsibilities. The product should support reuse of recognized fragments without requiring total recognition, while preserving evidence and avoiding automatic authoritative assertions. Policy conformance assessment remains CAP-05/08/09 as applicable. Domain-assisted mass processing is a cross-capability scenario, not a reason to introduce generic per-region annotations in CAP-12. Its exact regional attribution, conflict handling and authority need separate analysis with concrete examples. This future analytical scope is not a recommendation to deprioritize the owner's intended integrated delivery outcome.

### 7.5 Mechanisms not justified yet

| Mechanism | Problem it solves | Simpler baseline or trigger |
| --- | --- | --- |
| Persistent workspace/session entity | Resume exact state after interruption | Explicit named checkpoint and retained source identities first; add when recovery of selections/criteria matters |
| Undo/redo and in-place editing | Recover after destructive edits | Independent immutable inputs and new derived values; add for genuine mutable editor need |
| Managed version chains | Track succession of a logical asset | Independent named snapshots; need for history of same logical entity not established |
| Full transformation DAG / recipes | Recompute, audit or repeat procedures | Material context plus explicit checkpoints; introduce only for reproducibility/repeated execution goals |
| Mandatory region-level lineage | Attribute specific coverage to source claims | Set-level provenance and explicit attribution limits; add for a scenario requiring regional proof |
| Tags + folders + favorites + recents + collections | Organize/re-find assets | Start with one mechanism for each demonstrated distinct need; don't duplicate navigation concepts |
| Similarity scoring and automatic suggestions | Explore without exact criteria | Exact matching/overlap search first; define relevance and uncertainty before rankings |
| Data quality rule engine | Repeatedly enforce many expectations | Domain validity and targeted relation checks first |
| Generic SQL operations / arbitrary annotations | General tabular manipulation | Exact communication coverage and typed domain associations; do not broaden responsibility |

## 8. Impact on existing models

| Artifact | Assessment / proposed follow-up |
| --- | --- |
| Capability Map | No new L1/L2 capability demonstrated for current slice. CAP-06.08 owns retained source evidence; CAP-12.01 owns saved working values; CAP-12.02 owns semantic operations and relations. Broader personal cross-artifact organization may need a responsibility decision if confirmed, not automatic new capability. |
| Functional Model | F-28/F-31 retrieval and F-32 relation/selection are plausible bases but do not explicitly define corpus-wide raw and normalized discovery or descriptive characterization. Review minimally elaborating discovery, inspection/profiling and applicability of context within existing responsibilities, including transient values. Do not merely assign a function ID to every UC. If R09 becomes accepted, decide ownership for cross-artifact reference curation before extending F-31 beyond named values. |
| Domain Model | Current typed set, immutable snapshots, local identities, named values and set-level context suffice for R05–07 and composition, subject to defining derived profile semantics in requirements. No generic annotation or new managed entity needed. If persistent collections, saved queries or resumable states are accepted, model their identities, referenced vs copied content, lifecycle and authority separately; they are not Communication Sets. |
| Use Case Model | Main consumer: confirm UC-13; explicitly consider R06; elaborate R07/23 as inspect/assess goal or extensions; improve UC-06/07 results, working-value reuse and lifecycle; consider R08/09 and R10/21 only at demonstrated depth. No renumbering or amendment in this research. |
| Product scenarios / roadmap | OS-05 already includes unfamiliar inspection, composition and enrichment. No need to restate owner need. Working UC branch records integrated Workbench priority that is not yet reflected in accepted roadmap's current independent increment focus; reconcile product delivery ordering separately with owner. |
| Requirements | Define exact supported predicates/units, search scope, result availability, explicit partial/unknown outcomes, identity/context, applicable authority, fidelity, usability and performance criteria after model decisions. No index, query engine, UI or library choice follows. |

## 9. Functional sufficiency criteria

A coherent Workbench should support the following independently testable user outcomes. These are candidate scenario-level criteria for target functional sufficiency, not a release gate or an MVP checklist. A selected increment may cover only a justified subset with explicit limitations.

| ID | Test task / success criterion | Traceability |
| --- | --- | --- |
| W1 | Given several eligible retained artifacts and no identity, locate relevant objects by a content or metadata question, inspect evidence and identify what was not evaluated; choose whole object or derive a fragment without implicit union. | UC-03/13/06; R05 |
| W2 | Given an unfamiliar set and no predetermined filter, independently characterize meaningful composition and known limitations; the user can refine focus without changing original data. | R06, OS-05 |
| W3 | Given two mathematically compatible but contextually different sets, compare coverage and identify contextual limits; do not claim a real-world policy discrepancy solely from set differences. | UC-07, R07/R17 |
| W4 | Construct a candidate from independently selected fragments of multiple sources and manual additions/exclusions; use intermediate outputs again without saving every one; preserve originals. | UC-06/07/12; R12–19 |
| W5 | Select distinct common/difference pieces, use one in a new operation and revisit another available operand; a representation-only operation preserves exact coverage. | UC-05–07, R14/16/19 |
| W6 | Explicitly save one result, retrieve and reuse it after original evidence expires, with essential captured context and reduced verifiability visible; name changes do not change coverage. | UC-08–10, R20/23 |
| W7 | Recognize the difference between empty, missing, failed, inaccessible and incomplete evaluation; invalid input never becomes a usable set. Independent processing successes survive unrelated failures. | UC-02–04/12/13; S4–S6 |
| W8 | Faithfully convert a suitable result or report explicit inability without silently emitting non-equivalent coverage. Export does not authorize or execute policy changes. | UC-11, R27 |
| W9 | At realistic corpus scale, repeatedly find and reuse task-relevant materials without re-entering identities; if baseline retrieval is inadequate, validate minimal curation or saved criteria against actual tasks. | R08–10, conditional scale criterion |
| W10 | For the integrated domain-assisted direction, inspect recognized/ambiguous/unresolved associations, select coverage by domain meaning with explicit limits, and continue ordinary operations without complete recognition; contribute corrections only through appropriate authority. | R24–26, OS-05, CAP-07/01/02 |

W1–W8 are core coherence and semantic correctness candidates; W9 is conditional on corpus scale and recurring navigation cost; W10 is integrated product direction, not a precondition for independent CAP-06/12 operation. Verify S1–S6 in addition to these cross-goal tasks. Define representative corpus sizes, task completion, avoidable re-entry, result correctness and recoverability with owner/representative users later. No fabricated performance targets or evidence of actual usability are asserted here.

## 10. Evidence register

All external sources below are publicly documented evidence consulted through web search on 2026-12-15 (HTML documentation or indexed summaries/abstracts; no execution benchmark). E-IDs remain stable within this report. Source links are evidence of practices, not recommendations to install products.

| ID | Source | Evidence used |
| --- | --- | --- |
| E01 | Kandel et al., 2012, [Enterprise Data Analysis and Visualization: An Interview Study](https://vis.stanford.edu/papers/enterprise-analysis-interviews.html), [DOI](https://doi.org/10.1109/TVCG.2012.219) | Interviews with 35 analysts in 25 organizations; discovery, wrangling and profiling as distinct activities |
| E02 | Wongsuphasawat, Liu, Heer, 2019, [Goals, Process, and Challenges of Exploratory Data Analysis](https://idl.uw.edu/papers/eda-goals-process) | Profiling even in directed analysis; oscillation between exploration, acquisition and wrangling |
| E03 | 2023, [Data Preparation: A Technological Perspective and Review](https://link.springer.com/article/10.1007/s42979-023-01828-8) | Profiling, matching, mapping, transformation and repair across several interaction styles |
| E04 | OpenMetadata 1.12, [Discover assets](https://docs.open-metadata.org/v1.12.x/how-to-guides/data-discovery/discover) and [Discovery guide](https://docs.open-metadata.org/v1.12.x/how-to-guides/data-discovery) | Asset-level search, facets, associations |
| E05 | OpenMetadata 1.12, [Detailed view of assets](https://docs.open-metadata.org/v1.12.x/how-to-guides/data-discovery/details) | Metadata, schema, quality and lineage inspection |
| E06 | data.world, [Bookmarking resources](https://docs.data.world/en/249342-bookmarking-resources.html); OpenMetadata, [Guide for data users](https://openmetadata.mintlify.app/v1.12.x/how-to-guides/guide-for-data-users) | Return to resources; descriptions, tags and following |
| E07 | Datasette, [Documentation](https://docs.datasette.io/en/stable/) | Filters, facets, configured full-text search, canned queries |
| E08 | OpenRefine, [Exploring facets](https://openrefine.org/docs/manual/facets/), [Transforming data](https://openrefine.org/docs/manual/transforming) | Explore subsets, manipulate selected data |
| E09 | Microsoft Power Query, [Data profiling tools](https://learn.microsoft.com/en-us/power-query/data-profiling-tools), [Profile statistics](https://support.microsoft.com/en-gb/excel/profile-data-to-view-statistics-power-query) | Value characteristics, quality, sample vs whole dataset |
| E10 | Dataiku, [Sampling on datasets](https://knowledge.dataiku.com/latest/import-data/exploration/concept-dataset-sampling.html), [Datasets](https://knowledge.dataiku.com/latest/import-data/exploration/concept-datasets.html) | Exploratory sampling and dataset abstraction |
| E11 | Tableau Prep, [About](https://help.tableau.com/current/prep/en-us/prep_about.htm), [Aggregate, Join or Union](https://help.tableau.com/current/prep/en-us/prep_combine.htm), [Clean and Shape](https://help.tableau.com/current/prep/en-us/prep_clean.htm) | Multiple inputs, profile and changes, output |
| E12 | Microsoft Power Query, [Best practices](https://learn.microsoft.com/en-us/power-query/best-practices) | Naming/descriptions, preparation, profiling and source connections |
| E13 | QGIS 3.44, [Vector overlay](https://documentation.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectoroverlay.html) | Clip/intersection/difference with modified geometry rather than row equality |
| E14 | QGIS 3.10, [Vector selection](https://documentation.qgis.org/3.10/en/docs/user_manual/processing_algs/qgis/vectorselection.html) and QGIS 3.44 [Vector general](https://doc.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectorgeneral.html) | Select/extract by relation, output selected features |
| E15 | QGIS 3.44, [Creating layers](https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/create_layers.html) | Temporary scratch layers, explicit saving, direct layer creation |
| E16 | DBeaver, [Data filters](https://dbeaver.com/docs/dbeaver/Data-Filters/) | Reuse filter conditions |
| E17 | OpenRefine, [Running](https://openrefine.org/docs/manual/running), [Exporting your work](https://openrefine.org/docs/manual/exporting); University of Illinois, [History and Undo/Redo](https://guides.library.illinois.edu/openrefine/undoredo) | Persistent projects, recover/replay operations, separate export; independent practical guide |
| E18 | Dataiku, [The Flow](https://doc.dataiku.com/dss/latest/flow/index.html) | Explicit dataset/recipe relationships and lineage |
| E19 | OpenRefine, [Reconciling](https://openrefine.org/docs/manual/reconciling/) | Candidate matches, ambiguity and user judgment |
| E20 | Dataiku, [Metrics](https://doc.dataiku.com/dss/latest/metrics-check-data-quality/metrics.html), [Checks](https://doc.dataiku.com/dss/latest/metrics-check-data-quality/checks.html), [Data Quality](https://doc.dataiku.com/dss/14/metrics-check-data-quality/index.html) | Measurements vs explicit expectations, scope and quality findings |
| E21 | DBeaver, [Data compare](https://dbeaver.com/docs/dbeaver/Data-compare/) | Inspect differences of tables/results, not semantic network coverage |
| E22 | Microsoft Power Query, [Transform data](https://learn.microsoft.com/power-query/power-query-ui?azure-portal=true) | Connect, reference and transform queries |
| E23 | DBeaver, [Database Navigator](https://dbeaver.com/docs/dbeaver/Database-Navigator/) | Retrieve known connections and structured objects |
| E24 | Dataiku, [Flow zones](https://doc.dataiku.com/dss/latest/flow/zones.html) | Organize large flows; analogy to task grouping, not a proposed graph |
| E25 | DBeaver, [Data viewing and editing](https://dbeaver.com/docs/dbeaver/Data-Viewing-and-Editing/) | Direct editing as user intent, not permission to mutate immutable evidence |

## 11. Limitations and review questions

Purposive desk research, not a systematic review, product market census or hands-on comparison. Relevant project documents were fetched, with targeted review of Workbench sections; no exhaustive audit of adjacent capabilities, accepted OpenSpec obligations or implementation. Product documentation establishes supported patterns, not adoption statistics. The empirical literature is from broader analytical settings; transfer to networking is a reasoned hypothesis, not measured utility. KNIME, Alteryx, spreadsheet-specific UX and specialist network products were not separately examined; cross-class coverage was preferred over exhaustive product inventory. No fresh owner interviews, corpus usability experiment, architecture or algorithm assessment. Source register includes indexed excerpts/abstracts and official documentation; independently verify links and claims at review. No local git diff --check or OpenSpec CLI validation is claimed; only a documentation research file is intended.

Review questions:
- Are R06/R07 independent actor goals in actual tasks, or should one inspection/fitness scenario cover both while preserving independent invocation?
- Is cross-artifact task curation useful now, and what retained object types and reference lifetime are needed? Would naming and retrieval suffice?
- Which profile units are meaningful for real communication coverage, and which explicit coverage expectations matter in practice?
- What minimum working-value lifetime suffices for arbitrary iterative composition? Is explicit checkpointing enough?
- Do UC-13 and F-28/31/32 require only elaboration, or a separately named discovery function within existing capabilities?
- Which concrete domain-assisted scenarios require partial attribution, knowledge feedback or resolving ambiguity, and which capability owns each action?

Independent review should challenge the goal boundaries, gap ratings and transfer semantics against the pinned UC checkpoint and external evidence. Owner decisions and any amendments belong in the applicable canonical models through separate review. This report is not self-accepted.
