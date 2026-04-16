# Illustration Ideas for "The Golden Rules of Refactoring"

## 1. Hero Illustration: Safety Net Metaphor
- **Location:** Opening of the article
- **Type:** Metaphor illustration
- **Description:** A climber setting up safety ropes before ascending a rock face, paired with a developer writing tests before touching code. Both figures are in symmetric positions preparing their safety systems before proceeding.
- **Why it adds value:** Visceral, non-technical metaphor that makes the "tests first" argument feel intuitive rather than pedantic. Works for non-technical readers especially.

---

## 2. Risk vs. Value Matrix
- **Location:** Rule 7 (weigh risk against value)
- **Type:** Quadrant matrix infographic
- **Description:** A 2x2 grid with "Value" on one axis (Low → High) and "Risk" on the other (Low → High). Plot four example refactorings: a small, isolated, well-tested change (low risk / high value — green zone), a large architectural overhaul mid-release (high risk / uncertain value — red zone), and two intermediate cases. Each quadrant has a label: "Do it," "Plan carefully," "Deprioritize," "Avoid."
- **Why it adds value:** Gives developers and managers a shared framework for evaluating refactoring proposals. Turns a subjective conversation into a structured one.

---

## 3. Strangler Fig Pattern: Step-by-Step Replacement
- **Location:** Rule 10 (progressive replacement)
- **Type:** Three-phase sequence diagram
- **Description:** Phase 1: Old function and new function coexist in the codebase (both boxes visible, callers still pointing to old). Phase 2: Migration in progress — callers switching one by one, shown as arrows redirecting (e.g., "3 of 7 callers migrated"). Phase 3: Old function removed, all callers on the new version. A small progress bar shows the migration state in Phase 2.
- **Why it adds value:** The Strangler Fig is a powerful but unfamiliar pattern for many developers. A three-phase visual makes the mechanics obvious and shows why it's safer than a big-bang replacement.
