# Project State Tool

Persistent state management for long-running Amplifier projects.

## Overview

This tool provides state persistence across multiple Amplifier sessions for projects spanning days, weeks, or months.

## State Directory Structure

```
.longbuilder/state/
├── current-phase.json       # Current phase information
├── feature-status.json      # Status of all features
├── session-log.jsonl        # Complete work history (append-only)
├── next-action.txt          # Human-readable next step
└── handoffs/                # Session handoff documents
    ├── handoff-20260204-140523.md
    └── handoff-20260204-150832.md
```

## Configuration

Configure in `~/.amplifier/settings.yaml`:

```yaml
project-orchestrator:
  state_dir: ".longbuilder/state"  # Default
```

## Usage

### Get Current Phase

```python
phase = project_state.get_phase()
# Returns: {"phase": "Phase 1", "phase_goal": "...", ...}
```

### Set Phase

```python
project_state.set_phase({
    "phase": "Phase 2",
    "phase_goal": "MVP Feature Set",
    "started_at": "2026-02-04T15:00:00Z"
})
```

### Feature Status

```python
# Get single feature
feature = project_state.get_feature("F-101")

# Update feature
project_state.update_feature("F-101", {
    "status": "complete",
    "completed_at": "2026-02-04T15:30:00Z"
})

# Get all features
all_features = project_state.get_all_features()
```

### Session Logging

```python
project_state.log_action({
    "action": "test_validated",
    "feature_id": "F-101",
    "session_type": "test-validation",
    "result": "passed"
})

# Get recent log entries
recent = project_state.get_session_log(limit=10)
```

### Next Action

```python
# Get next action
next_action = project_state.get_next_action()

# Set next action
project_state.set_next_action("Run integration checkpoint IC2")
```

### Handoffs

```python
# Create handoff for next session
project_state.create_handoff("""
# Handoff: Test Validation → TDD Implementation

## Completed
- Test specification written (tests/features/F-101.yaml)
- Mutation testing validated (tests catch all injected bugs)

## Next Action
Implement F-101 using TDD cycle (RED → GREEN → REFACTOR)
""")

# Get latest handoff
handoff = project_state.get_latest_handoff()
```

## API Reference

### get_phase() → Dict
Get current phase information.

### set_phase(phase_data: Dict) → Dict
Set current phase. Automatically adds `updated_at` timestamp.

### get_feature(feature_id: str) → Optional[Dict]
Get status of specific feature by ID.

### update_feature(feature_id: str, data: Dict) → Dict
Update feature status. Creates feature if doesn't exist. Automatically adds `updated_at` timestamp.

### get_all_features() → Dict[str, Dict]
Get status of all features.

### log_action(action_data: Dict) → Dict
Append action to session log. Automatically adds `timestamp`.

### get_next_action() → str
Get next action description (human-readable text).

### set_next_action(action: str) → Dict
Set next action description.

### create_handoff(content: str) → Dict
Create timestamped handoff document in `handoffs/` directory.

### get_latest_handoff() → Optional[str]
Get content of most recent handoff document.

### get_session_log(limit: Optional[int]) → List[Dict]
Get session log entries. If limit provided, returns last N entries.

## File Formats

### current-phase.json
```json
{
  "phase": "Phase 2",
  "phase_goal": "MVP Feature Set",
  "started_at": "2026-02-04T15:00:00Z",
  "updated_at": "2026-02-04T15:30:00Z",
  "features": ["F-001", "F-002", "..."]
}
```

### feature-status.json
```json
{
  "F-101": {
    "id": "F-101",
    "name": "Bold text formatting",
    "status": "complete",
    "phase": "Phase 2",
    "completed_at": "2026-02-04T15:30:00Z",
    "updated_at": "2026-02-04T15:30:00Z"
  }
}
```

### session-log.jsonl
```jsonl
{"action": "phase_started", "phase": "Phase 2", "timestamp": "2026-02-04T15:00:00Z"}
{"action": "test_validated", "feature_id": "F-101", "timestamp": "2026-02-04T15:15:00Z"}
{"action": "feature_complete", "feature_id": "F-101", "timestamp": "2026-02-04T15:30:00Z"}
```

### next-action.txt
```
Run integration checkpoint IC2 to validate Phase 2 completion
```

## Integration with Recipes

Recipes use this tool to maintain state:

```yaml
steps:
  - name: update-state
    agent: project-orchestrator:phase-coordinator
    instruction: |
      Use project_state tool to:
      1. Set current phase to {{phase_name}}
      2. Initialize feature statuses
      3. Log phase start
      4. Create handoff
```

## License

MIT
