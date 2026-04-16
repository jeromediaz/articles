This document contains instruction for you to help me write an article for the medium platform about the 'golden rules' for refactoring.

The angle is more conceptual/principles-based, the target is both for juniors and there non-technical superiors. Stay general on the type of refactoring, even if the idea of the article came from working on legacy-code. For the format, use a mix of annotated list, narrative prose with code examples.


$ first write here a short description of what a refactoring is and what can trigger the need for one.


$$ here write the first part, it is about what to do BEFORE changing anything like
- ensuring all features are covered by tests (this is a safety net, not having one is dangerous) and to be more specific behavioral tests (focus on the behavioral part)
- we should understand the code before changing it
- we must define a clear objective for this refactoring: readability? decoupling? performance?
- never start if there are still failing tests

$$ organization
- document what was done, and to be more specific the INTENT, the why is important here, not the what
- involve others, especially when there is shared code: avoid friction, avoir merge conflicts
- weight risk vs value - even with safety nets like tests, every refactoring has a cost, it should be justified. The gain might be a future one, like increasing maintability to gain time in the future, or a direct one - performance, bug reduction. It should be justified.


$$ during the refactoring what to respect
- the boy scout rule: improve the code bit by bit, do not expect it to be perfect the first time
- no over-engineering, go toward simplicity
- break things into multiple steps if needed. A progressive replacement is safer than all rewriting at once.
- make sure not to break things for others. ie, if you have a public api make sure not to break the interface contract


