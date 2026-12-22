# Adoption & listing kit

Maintainer notes for driving wide use. Not part of the skill itself — just the
material to promote and list it.

## 1. Repo settings to apply (GitHub UI → ⚙️ next to "About")

These are repository settings, so they're set in the GitHub UI, not by a script.

**Description**

```
🔬 Self-improving AI/ML research skill for Claude, Codex & OpenClaw — hypothesis → lit review → reproduce baseline → leak-free experiments → honest analysis → paper. One SKILL.md, recursive lesson log.
```

**Topics**

```
ai-research  claude  claude-skill  claude-code  codex  openclaw  skill  agents
llm  self-improving-agent  machine-learning  reproducibility  data-leakage
experiment-tracking  nlp  research-tools
```

## 2. Ready-to-paste directory entry

Standard "awesome-list" bullet — paste into the relevant list's PR:

```markdown
- [AI Research Skill](https://github.com/Toadoum/ai-research-skill) — Self-improving ML/AI research workflow for Claude, Codex & OpenClaw: reproduce baselines, run leak-free experiments, and analyze honestly. Recursive lesson log. MIT.
```

Candidate directories (confirm each is active and follow its CONTRIBUTING before
submitting):
- `awesome-claude-code` and `awesome-claude-skills` style lists
- OpenClaw's community skills showcase (see the OpenClaw repo / docs)
- Any "awesome AI agents" or "awesome LLM research tools" list that fits

## 3. Launch post

**English (short):**

> I open-sourced an AI Research Skill — one `SKILL.md` that makes Claude, Codex,
> or OpenClaw move through the full ML research loop without cutting the corners
> that make results wrong: reproduce the baseline first, audit for data leakage,
> report mean ± std over seeds, and never fabricate a citation. It's recursive —
> when the agent makes and fixes a mistake, it writes the lesson down so it never
> repeats it. MIT. ⭐ github.com/Toadoum/ai-research-skill

**French (short):**

> J'ai publié en open-source un "AI Research Skill" : un seul `SKILL.md` qui aide
> Claude, Codex ou OpenClaw à suivre tout le cycle de recherche en ML sans les
> erreurs qui faussent les résultats — reproduire le baseline d'abord, vérifier
> les fuites de données, rapporter la moyenne ± écart-type sur plusieurs seeds,
> et ne jamais inventer de citation. Il est récursif : quand l'agent fait une
> erreur et la corrige, il note la leçon pour ne jamais la répéter. Licence MIT.
> ⭐ github.com/Toadoum/ai-research-skill

## 4. Release checklist

- [ ] CI green on `main`
- [ ] `CHANGELOG.md` updated
- [ ] Tag: `git tag v1.0.0 && git push origin v1.0.0`
- [ ] Cut a GitHub release from the tag, using the changelog notes
- [ ] Apply the description + topics above
- [ ] Submit the directory entry (section 2)
- [ ] Post the launch message (section 3)
