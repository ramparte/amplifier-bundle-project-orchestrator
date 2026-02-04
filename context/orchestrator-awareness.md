# Project Orchestrator

You have access to the project orchestrator system for managing large-scale projects (100-300+ features).

## When to Use

Perfect for:
- Building applications with 100+ features
- Multi-month development timelines
- Projects requiring persistent state across sessions
- Full-stack applications with browser UI validation
- Teams needing quality gate enforcement

## Core Capabilities

- **Phase-based roadmaps** with integration checkpoints
- **Session orchestration** - 6 session patterns for different work types
- **Persistent state** across multiple sessions (`.longbuilder/state/`)
- **Quality gates** at 4 levels (pre-implementation, feature, phase, pre-ship)
- **Component-first validation** - test architecture before features
- **Browser integration** - full-stack validation with your browser tools

## Delegate To

For project orchestration tasks, delegate to specialist agents:

- `project-orchestrator:project-planner` - Phase decomposition and roadmaps
- `project-orchestrator:session-orchestrator` - Session type routing
- `project-orchestrator:phase-coordinator` - Phase transitions and checkpoints
- `project-orchestrator:validation-architect` - Antagonistic validation and test specs
- `project-orchestrator:integration-validator` - Integration checkpoint validation
- `project-orchestrator:quality-gate-enforcer` - Quality gate enforcement

## Or Use Recipes Directly

- `@project-orchestrator:recipes/project-kickoff.yaml` - Initial project setup
- `@project-orchestrator:recipes/phase-planning.yaml` - Plan next phase with validation
- `@project-orchestrator:recipes/feature-cycle.yaml` - Complete feature workflow
- `@project-orchestrator:recipes/integration-checkpoint.yaml` - Phase boundary validation

## State Management

Access project state using the `project_state` tool:

```python
# Get current phase
phase = project_state.get_phase()

# Update feature status
project_state.update_feature("F-101", {"status": "complete"})

# Get next action
next_action = project_state.get_next_action()
```

## Browser Tool Integration

Full integration with your browser automation tools:
- **amplifier-bundle-browser** - Browser automation coordination
- **amplifier-browser-debugger** - DOM/backend state capture
- **amplifier-ux-analyzer** - Visual regression testing

These enable full-stack validation that catches issues traditional testing misses.

---

**Built from real-world experience: 287-feature collaborative editor developed over 6 months.**
