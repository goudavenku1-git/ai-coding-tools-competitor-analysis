# Product positioning brief

**Opportunity:** Multi-repository code understanding — read-only, evidence-linked analysis for developers.

**Market context.** Existing coding tools increasingly offer agents, repository context, code edits, and review workflows. Cursor already has multi-root and multi-repository cloud support. Copilot has related public-repository context for eligible code review in preview; Gemini Code Assist Enterprise offers private code customization. It would be inaccurate to claim multi-repository access is missing from all competing products.

**Evidence.** An exploratory sample of 112 public G2 review records across six products contained 29 primary accuracy/verification concerns and 25 context/architecture concerns. Other themes included cost (14), reliability (13), workflow integration (13), scope control (7), learning (5), and support (2); four reported no specific pain. These are sample counts, not market prevalence.

**Target customer hypothesis.** Developers and engineering leads working on interconnected services in several repositories.

**Job to be done.** When investigating or planning a code change, understand the affected components and dependencies without searching each repository manually or trusting an unsupported answer.

**Positioning statement.** For developers maintaining interdependent repositories, the proposed assistant offers a read-only, permission-aware dependency map and source-linked explanations that help them verify change impact before editing code.

**MVP.** Connect selected repositories, ask a cross-repository question, view a dependency map and inspect exact repository/file/line evidence with an uncertainty indicator.

**Success measures (proposed).** Correct dependency identification, time to correct answer, percentage of valid citations, and access-control incidents. No baseline or improvement is claimed yet.

**Next step.** Validate the problem with developers. Test a prototype against their current workflow using known answers. Proceed only if the prototype improves understanding without compromising repository permissions.

**Status:** Opportunity hypothesis based on AI-assisted secondary research, not a validated market gap.

