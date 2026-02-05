# Project Orchestration Guide

This bundle provides project management capabilities for natural language project control.

## Natural Language Commands

You understand these commands:

- **"where are we?"** → Check project status
- **"do phase X"** → Execute all tasks in phase X  
- **"continue"** → Resume from current state
- **"work on phase X"** → Execute phase X

## How It Works

### Fresh Sessions Per Task

When executing a phase, each task runs in a **fresh isolated session**:

```yaml
- agent: foundation:zen-architect
  context_depth: none  # Fresh session, no history
```

This prevents:
- Context degradation over long sessions
- Token bloat from previous tasks
- Confusion between different task contexts

**Key insight:** The recipe system automatically spawns fresh sessions via delegation with `context_depth: none`. You don't need shadow worlds or special isolation - it's built-in.

### Approval Gates

Recipes pause at strategic points for human approval:

- Before executing tasks in a phase
- After each phase completes
- When task verification fails (optional retry)

### State Persistence

Progress is saved to `.project/state.json` or `.longbuilder/state/project_state.json`:

```json
{
  "project_name": "MyProject",
  "current_phase": "Phase 2",
  "phases": {
    "Phase 1": {
      "status": "completed",
      "tasks": [...]
    },
    "Phase 2": {
      "status": "in_progress",
      "tasks": [
        {"id": "P2.1", "status": "completed"},
        {"id": "P2.2", "status": "pending"}
      ]
    }
  }
}
```

State persists across sessions - you can resume anytime.

## Usage Patterns

### Check Status
```
User: "where are we on word?"
Agent: [Uses project-status agent]
       Shows current phase, progress, next task
```

### Execute Phase
```
User: "do phase 3"
Agent: [Uses project-coordinator agent]
       [Invokes phase-execution recipe]
       [Recipe spawns fresh session per task]
       [Reaches approval gate]
       "Phase 3 complete! Continue?"
```

### Resume Work
```
User: "continue from where we left off"
Agent: [Checks state via project-status]
       [Uses project-coordinator to resume]
       [Invokes appropriate recipe]
```

## Project State File

Your project needs a state file. Default locations (checked in order):

1. `.project/state.json` (recommended)
2. `.longbuilder/state/project_state.json` (legacy)
3. `project-state.json` (fallback)

### Minimal Structure

```json
{
  "project_name": "MyProject",
  "current_phase": "Phase 1",
  "phases": {
    "Phase 1": {
      "status": "in_progress",
      "tasks": [
        {
          "id": "P1.1",
          "description": "Task description",
          "status": "pending",
          "path": "src/feature.ts",
          "tests": ["npm test -- feature"]
        }
      ]
    }
  }
}
```

## Best Practices

1. **Start small** - Test with a small phase (3-5 tasks) first
2. **State file first** - Create state file before running recipes
3. **Check status often** - Use "where are we?" to stay oriented
4. **Review at gates** - Don't auto-approve without checking work
5. **Fresh state on errors** - If things go wrong, check state file

## Philosophy

**Human decides strategy, recipes execute mechanics.**

- **You decide:** Which phase, when to integrate, if quality is sufficient
- **Recipes decide:** How to execute tasks, when to verify, how to update state
- **Fresh sessions:** Each task gets clean context for better reasoning
- **Approval gates:** Strategic checkpoints, not micromanagement

This gives you **amplification** (10x faster than manual) without full **automation**.
