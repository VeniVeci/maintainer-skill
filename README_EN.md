# maintainer.skill / reviewer.skill

> *Turn a maintainer into an AI Skill that reviews your PR before the real maintainer does.*

Feed it:

- PR review comments
- issues / discussions
- commit history
- `CONTRIBUTING.md`
- repository docs

Get back an **AI code reviewer that sounds like that maintainer**.

It can simulate:

- strict API review
- “please add tests first”
- dependency skepticism
- changelog / docs / backwards-compatibility nits

This repository is designed to be publishable as a standalone skill repo.

Sample commands:

```text
/create-maintainer
/create-reviewer
```

Sample output:

```text
This changes public behavior but I don't see a deprecation path.
Please add a regression test, update the changelog, and explain why the
existing API cannot be extended instead.
```
