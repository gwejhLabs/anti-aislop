---
name: product-skills
description: Official product skills: pick the vendor skill that matches the product, install only what the task needs, and verify against live docs.
---

# Official Product Skills

Use when a task touches a specific product, such as a cloud service,
advertising, analytics, or identity, and its vendor publishes official
agent skills in SKILL.md format.

## Gather first

- The exact product and task: which service, which action
- The vendor's official skill catalogue, if there is one
- The product documentation that applies now

## Steps

1. Match the product first, then the skill. An official skill helps
   because the product's owner wrote it: the right service names, limits,
   and flows. A general skill does not replace product facts.
2. Install only what is needed. Choose the skill that matches the task,
   not the whole catalogue. A large catalogue installed in full makes
   the agent slow to choose and quick to pick wrong.
3. Read the skill before acting. Follow its order and warnings,
   especially about permissions, quotas, and irreversible actions.
4. Verify against live documentation. A skill can lag behind its
   product. API names, limits, and prices are checked against the
   official documentation before they are promised to the owner.
5. Record version and source. Write down which skill was used and when
   it was checked, so the next update knows what to review.
6. Respect per-skill licenses. An official catalogue may be openly
   licensed, but each skill's license is still read before it is copied
   or changed; attribution is kept.

## Example

> Task: make this month's cloud cost report.
> The billing service's official skill is chosen from the vendor
> catalogue, not the whole catalogue. The skill's steps are followed,
> the report name and export limits are checked against the
> documentation, and the result is stated with its data source.

## Checklist

- The skill was chosen because it matches the product and the task.
- Only the skills that are needed are installed.
- Product facts were verified against live documentation.
- The skill's version, source, and license are recorded.
