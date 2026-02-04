# Project Orchestrator

**Multi-phase project management for large-scale application development (100-300+ features)**

Built from real-world experience developing Word3, a 287-feature collaborative editor over 6 months.

## What is This?

A comprehensive Amplifier bundle that orchestrates complex software projects with:

- **Phase-based roadmaps** with integration checkpoints
- **6 session patterns** for different work types (validation, testing, implementation, review)
- **Persistent state** across multiple sessions (`.longbuilder/state/`)
- **Quality gates** at 4 levels (pre-implementation, feature, phase, pre-ship)
- **Component-first validation** - test architecture before building features
- **MVP strategy** - prove system with 10-15 features, then expand
- **Browser automation integration** - full-stack validation with UI testing

## When to Use

Perfect for:
- Applications with 100-300+ features
- Multi-month development timelines (3-12 months)
- Component-based architectures needing integration validation
- Projects requiring state persistence across many sessions
- Full-stack applications with browser UI validation
- Teams needing quality gate enforcement

## Quick Start

### Installation

```bash
# Install the bundle
amplifier bundle add git+https://github.com/ramparte/amplifier-bundle-project-orchestrator@main

# Set as active bundle
amplifier bundle use project-orchestrator
```

### Initialize Project

```bash
amplifier tool invoke recipes operation=execute \
  recipe_path=@project-orchestrator:recipes/project-kickoff.yaml \
  context='{"project_name": "MyApp", "target_features": 150}'
```

### Develop Features

```bash
amplifier tool invoke recipes operation=execute \
  recipe_path=@project-orchestrator:recipes/feature-cycle.yaml \
  context='{"feature_id": "F-101", "feature_name": "Bold formatting"}'
```

## Core Concepts

### Component-First Architecture

Test architectural components BEFORE building features:

```
Week 1-2: Build Component 1 (isolated)
Week 3-4: Build Component 2 (isolated)
Week 5-6: Build Component 3 (isolated)
Week 7: Integration Checkpoint
    ↓ Architecture validated
Then add features incrementally
```

**Why**: Architectural failures are 10x more expensive than feature bugs. Catch them early.

### MVP Strategy

Prove the system works with 10-15 features, not 100-300:

1. Select 10 core features that exercise the full system
2. Build end-to-end
3. Validate architecture works
4. Then add features incrementally

**Why**: Discover architectural problems when you have 10 features, not 287.

### Quality Gates (Evidence-Based)

Hard stops at 4 levels:

- **Level 1: Pre-Implementation** - Blocks coding without complete spec
- **Level 2: Feature-Level** - Blocks merge (coverage, tests, performance)
- **Level 3: Phase-Level** - Blocks phase advancement (integration, regression)
- **Level 4: Pre-Ship** - Blocks production (load testing, security, accessibility)

**Why**: Quality erosion happens gradually. Gates enforce standards.

### Fresh Session Strategy

Better reasoning in isolated contexts:

- Each session = ONE well-defined task
- Handoff document = ONLY what next session needs
- State files = persistent progress
- Fresh context = better reasoning

**Why**: Long sessions accumulate irrelevant context and degrade reasoning quality.

## Documentation

- **[USAGE_GUIDE.md](docs/USAGE_GUIDE.md)** - Complete usage guide with examples
- **[WORD3_CASE_STUDY.md](docs/WORD3_CASE_STUDY.md)** - Real-world 287-feature project
- **[CUSTOMIZATION.md](docs/CUSTOMIZATION.md)** - Customization and configuration

## Key Components

### Agents

- **project-planner** - Phase decomposition and roadmaps
- **session-orchestrator** - Session type routing
- **phase-coordinator** - Phase transitions and checkpoints
- **validation-architect** - Antagonistic validation and test specs
- **integration-validator** - Integration checkpoint validation
- **quality-gate-enforcer** - Quality gate enforcement

### Recipes

- **project-kickoff.yaml** - Initial project setup and decomposition
- **phase-planning.yaml** - Plan next phase with antagonistic validation
- **feature-cycle.yaml** - Complete feature workflow (spec → test → implement → validate → merge)
- **integration-checkpoint.yaml** - Phase boundary validation

### Tools

- **project_state** - Persistent state management across sessions

## Browser Integration

Full integration with your browser automation tools:

- **[amplifier-bundle-browser](https://github.com/ramparte/amplifier-bundle-browser)** - Browser automation coordination
- **[amplifier-browser-debugger](https://github.com/ramparte/amplifier-browser-debugger)** - DOM/backend state capture
- **[amplifier-ux-analyzer](https://github.com/ramparte/amplifier-ux-analyzer)** - Visual regression testing

These enable full-stack validation that catches issues traditional testing misses:

```yaml
# Test specification with 3 validation layers
actions:
  - open: "http://localhost:3000"
  - click: "#bold-button"

assertions:
  behavior: [DOM/UI checks]
  state: [backend validation]
  visual: [screenshot comparison]
```

## Project Lifecycle

```
1. PROJECT KICKOFF
   ├─ Extract feature inventory
   ├─ Create component-first roadmap
   └─ Initialize state system

2. PHASE 1: Component Foundation
   ├─ Build components independently
   ├─ Test each component in isolation
   └─ Integration Checkpoint 1

3. PHASE 2: MVP Feature Set
   ├─ Select 10-15 core features
   ├─ Implement end-to-end
   └─ Integration Checkpoint 2

4. PHASE 3+: Incremental Expansion
   ├─ Add features in logical groups
   ├─ Test integration after each phase
   └─ Integration Checkpoints

5. PRE-SHIP VALIDATION
   ├─ Load testing
   ├─ Security review
   ├─ Accessibility audit
   ├─ Browser matrix
   └─ Production deployment
```

## Real-World Results

**Word3 Case Study** (287 features, 6 months):

- **Velocity**: 11 features/week average (increased over time)
- **Quality**: 92% test coverage, 0 high/critical security issues
- **Success**: 100% integration checkpoint pass rate (7/7)
- **Cost Savings**: 12-18 weeks vs traditional approach

Key wins:
- CRDT architectural issue found Week 3 (not Week 20)
- 43 integration issues caught at checkpoints (avg 2h fix time)
- 0 UI-backend desync bugs shipped to production

See [WORD3_CASE_STUDY.md](docs/WORD3_CASE_STUDY.md) for full details.

## Dependencies

This bundle automatically includes:

- **amplifier-bundle-browser** - Browser automation
- **amplifier-browser-debugger** - DOM/state inspection  
- **amplifier-ux-analyzer** - Visual regression
- **amplifier-bundle-deliberate-development** - Development methodology
- **amplifier-foundation** - Foundation agents
- **amplifier-bundle-recipes** - Recipe system

## Contributing

Contributions welcome! Please:

1. Review [USAGE_GUIDE.md](docs/USAGE_GUIDE.md) for patterns
2. Check [WORD3_CASE_STUDY.md](docs/WORD3_CASE_STUDY.md) for philosophy
3. Submit PRs with clear descriptions

## License

MIT License - see [LICENSE](LICENSE)

## Author

**ramparte** - Built from real-world experience managing large-scale projects

## Acknowledgments

- Amplifier team for the foundation framework
- Word3 project for proving the methodology
- Real-world projects that showed traditional approaches fail at scale

---

**Built for projects that are too large for ad-hoc development, but need to move fast without becoming waterfall bureaucracy.**
