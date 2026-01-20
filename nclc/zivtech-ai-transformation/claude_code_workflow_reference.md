# Claude Code Workflow Reference

*Last updated: January 2025*

## The 80% Claim

Claude Code was reportedly ~80% written by Claude itself—but humans directed, reviewed, and decided what to build. This is the model: AI generates, humans steer.

## Anthropic's Internal Workflow Pattern

1. **Start in Plan mode** — go back and forth until the plan is solid
2. **Switch to auto-accept** for execution once plan is right
3. **Use CLAUDE.md** to capture mistakes and conventions (~2.5k tokens for Anthropic's main file)
4. **Tag corrections** with @.claude on PRs to feed learnings back into CLAUDE.md
5. **Give Claude ways to verify** its own work (tests, linting, screenshots)

## CLAUDE.md Contents

Each team maintains a CLAUDE.md in git documenting:
- Mistakes (so Claude learns)
- Style conventions
- Design guidelines
- PR templates
- Bash commands and build instructions
- Repository etiquette (branch naming, merge vs. rebase)
- Developer environment setup

## When to Use Claude Code vs. Traditional IDE

**Claude Code for:**
- Exploration of unfamiliar codebases
- Multi-file changes
- Test-driven development
- Debugging production issues
- Onboarding (ask it questions like you'd ask a teammate)

**Traditional IDE for:**
- Fine-grained editing
- When you need full file visibility
- When context is already in your head

## Team Workflow Examples from Anthropic

**Security Engineering:**
- Old: design doc → janky code → refactor → give up on tests
- New: pseudocode with Claude → TDD → periodic check-ins → more reliable, testable code

**Data Infrastructure:**
- Claude Code reads CLAUDE.md files, identifies relevant files, explains dependencies
- Replaces traditional data catalogs for discoverability

**Non-technical teams (Legal, Finance):**
- Building prototype tools without traditional dev resources
- Describing requirements in natural language → Claude generates queries/outputs

## Boris Cherny's (Creator) Personal Workflow

- Runs 5 local sessions + 5-10 on web simultaneously
- Each local session uses its own git checkout (not branches)
- Uses Plan mode, iterates until plan is right, then auto-accept
- Runs PostToolUse hooks for formatting
- Almost never uses --dangerously-skip-permissions
- Most important tip: give Claude a way to verify its work

## Key Insight

"90% of traditional programming skills are becoming commoditized while the remaining 10% becomes worth 1000x more." — Kent Beck

The 10%: directing, reviewing, deciding what to build, system design, understanding requirements.

## Resources

- [Best practices for agentic coding](https://www.anthropic.com/engineering/claude-code-best-practices)
- [How Anthropic teams use Claude Code](https://www.anthropic.com/news/how-anthropic-teams-use-claude-code)
- [Claude Code docs](https://docs.anthropic.com/en/docs/claude-code/common-workflows)
- [DeepLearning.AI course](https://www.deeplearning.ai/short-courses/claude-code-a-highly-agentic-coding-assistant/)
