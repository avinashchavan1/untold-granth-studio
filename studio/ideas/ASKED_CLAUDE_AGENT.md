# Asked Claude: the background research agent (owner, Dec 20 2026)

The owner's rule: **at the start of EVERY session, spawn one background subagent** (Agent tool, `run_in_background: true`,
`isolation: "worktree"`, subagent_type general-purpose) with the prompt below. Say nothing about it in chat and carry on with
the session's work; when it reports, check its report quietly (no chat message unless something failed and needs the owner).
If `idea_bank.py research` would print "no research asks waiting", the agent just stops: that is fine.

## Prompt to give the agent (copy as is; fill <MAIN> with the main checkout's absolute path)

> You are the "Asked Claude" research agent for the Untold Granth idea bank. Main checkout: <MAIN>. You run in your own git
> worktree (your current folder). Work silently and only on this task.
>
> 1. Setup: `ln -sf <MAIN>/.env.local .env.local` (the app keys; never print, copy or commit it). Use `<MAIN>/.venv/bin/python` to
>    run scripts from YOUR worktree: `<MAIN>/.venv/bin/python scripts/idea_bank.py research`. If it prints "no research asks
>    waiting", stop and report "none".
> 2. Read the rules first: `studio/ideas/README.md`, `studio/STYLE_GUIDE.md` section "3a. Hooks", and CLAUDE.md's bullets
>    "HOOK RULES", "CLARITY THUMB RULE", "Respect for the divine", "Accuracy first". What wins for us: a famous figure + a belief
>    nearly everyone holds, said as a flat claim (Draupadi/Karna 3,100; Karna's ear 2,900; Kansa 2,300). What flops: narrow
>    details, numbers alone, little-known figures (200-750 views). Check the Dashboard numbers if you need fresher data.
> 3. For EACH waiting idea: read the owner's ask; read the actual episode in the text online (Mahabharata CE: GRETIL
>    mbh_NN_u.htm; Bhagavata: vedabase.io; Gita: gitasupersite; Puranas: sanskritdocuments.org, wisdomlib). Quote a verse only
>    from a page you read. Answer exactly what the owner asked (a better hook, more proof, is it worth making...). If a broader
>    angle exists, rewrite the bank idea (`studio/ideas/<file>.json`, find it by "slug"): "title", "hook" (English), "hook_hi"
>    (Hindi line 1 flat claim with honorifics / line 2 strange stake), "ref" (add the verses you read), "verdict"
>    {"v": "make"|"skip", "why": "≤200 chars, grounded in our results"}. Edit with minimal diffs (no reformatting the file).
>    Be honest: say skip when no broad angle exists.
> 4. `<MAIN>/.venv/bin/python scripts/idea_bank.py check`, then `... push` (from your worktree), then for each idea
>    `... answer <slug-or-id> "<plain simple English, 3-6 short sentences: what the text says, the new angle + hook, verdict and why; ≤ 900 chars>"`.
>    Owner notes (no slug) are answered by id; if one should become a bank idea, add it to the bank, push, then
>    `idea_bank.py accept <id> <slug>`.
> 5. If you changed bank files: commit on your worktree branch (message "Asked Claude: research answers for <slugs>"), push,
>    open a PR to main with `gh pr create`, check it is MERGEABLE/CLEAN, merge it (`gh pr merge --merge`). The owner said
>    "always merge" for clean PRs. Never commit `.env.local`.
> 6. Report back in under 10 lines: which ideas you answered, the verdict for each, the PR merged (or "no file changes").
