# Project Orchestrator Usage Guide

Complete guide to using the project orchestrator bundle for managing large-scale projects.

## Installation

```bash
# Install the bundle
amplifier bundle add git+https://github.com/ramparte/amplifier-bundle-project-orchestrator@main

# Set as active bundle
amplifier bundle use project-orchestrator
```

## Quick Start

### 1. Initialize New Project

```bash
# Start interactive session
amplifier

# In session:
> Run the project-kickoff recipe for "MyApp" with 150 estimated features
```

Or from CLI:

```bash
amplifier tool invoke recipes operation=execute \
  recipe_path=@project-orchestrator:recipes/project-kickoff.yaml \
  context='{"project_name": "MyApp", "target_features": 150, "project_type": "web-app"}'
```

**Output**:
- `FEATURE_INVENTORY.md` - Complete feature list
- `IMPLEMENTATION_ROADMAP.md` - Phase-based roadmap
- `.longbuilder/state/` - Initialized state system

### 2. Plan First Phase

```bash
# In session:
> Run phase-planning recipe for "Phase 1: Core Components"
```

**Output**:
- `VALIDATION_REPORT.md` - Antagonistic validation results
- `.longbuilder/phases/Phase 1/plan.md` - Detailed phase plan

### 3. Develop Features

```bash
# In session:
> Run feature-cycle recipe for feature F-101 "Bold text formatting"
```

**Output**:
- Feature implemented with tests
- Quality gates validated
- Feature merged and complete

### 4. Integration Checkpoint

```bash
# At end of phase:
> Run integration-checkpoint recipe for IC1 from Phase 1 to Phase 2
```

**Output**:
- Comprehensive validation report
- Evidence collected
- Phase transition approved or blocked

## Project Lifecycle

### Phase 0: Critical Blockers (if any)

If starting with existing codebase:

```bash
# Identify blocking issues
> Use project-planner to analyze critical blockers in the codebase

# Create Phase 0 plan
> Create plan to fix 4 critical blockers before Phase 1
```

### Phase 1: Component Foundation

**Goal**: Validate architecture before building features

```bash
# 1. Plan phase
> Run phase-planning for "Phase 1: Component Foundation"

# 2. Build components independently
> Implement Component 1 (Document Model)
> Implement Component 2 (Editor Surface)
> Implement Component 3 (Backend Store)

# 3. Integration checkpoint
> Run integration-checkpoint IC1: Phase 0 → Phase 1
```

**Success criteria**:
- All components work independently
- Integration tests pass
- Architecture validated

### Phase 2: MVP Feature Set

**Goal**: Prove system with 10-15 core features

```bash
# 1. Select MVP features
> Use project-planner to select 10 core features

# 2. Develop features
> Run feature-cycle for each MVP feature

# 3. Integration checkpoint
> Run integration-checkpoint IC2: Phase 1 → Phase 2
```

**Success criteria**:
- All MVP features work end-to-end
- Full system validated
- Performance benchmarks met

### Phase 3+: Incremental Expansion

**Goal**: Add features in logical groups (20-40 per phase)

```bash
# 1. Plan phase
> Run phase-planning for "Phase 3: Text Formatting"

# 2. Develop feature groups
> Run feature-cycle for features F-101 through F-120

# 3. Integration checkpoint
> Run integration-checkpoint IC3: Phase 2 → Phase 3
```

**Repeat** until all features complete.

## Session Types

The orchestrator provides 6 session patterns:

### 1. Antagonistic Validation

**When**: Starting new phase

**Purpose**: Find gaps before coding

```bash
# Delegate to validation-architect
> Use validation-architect to run antagonistic validation for Phase 3
```

**Process**:
1. Feature extraction & gap analysis (4h)
2. User journey validation (4h)
3. Competitor comparison (3h)
4. Specification quality audit (4h)
5. Red team session (4h)
6. Synthesis & verdict (2h)

**Output**: `VALIDATION_REPORT.md` with gaps identified

### 2. Test Specification

**When**: Before implementing feature

**Purpose**: Write declarative test specs

```bash
> Use validation-architect to write test specification for F-101
```

**Output**: `tests/features/F-101.yaml` with 3 validation layers:
- Behavior (DOM/UI checks)
- State (backend validation)
- Visual (screenshot comparison)

### 3. Test Validation

**When**: After test spec written

**Purpose**: Verify tests catch bugs (mutation testing)

```bash
> Use validation-architect to validate tests for F-101 with mutation testing
```

**Process**: Inject bugs, run tests, verify tests fail

### 4. TDD Implementation

**When**: After tests validated

**Purpose**: Build feature using test-driven development

```bash
> Use deliberate-implementer to implement F-101 using TDD
```

**Cycle**: RED (fail) → GREEN (pass) → REFACTOR (clean)

### 5. Quality Gate Validation

**When**: After feature implemented

**Purpose**: Validate against Level 2 quality gates

```bash
> Use quality-gate-enforcer to validate F-101 against Level 2 gates
```

**Validates**:
- Test coverage ≥90%
- Integration tests pass
- Browser tests (2+ browsers)
- Performance <100ms p95
- Edge cases tested

### 6. Review & Merge

**When**: After quality gates pass

**Purpose**: Final review and integration

```bash
> Use zen-architect to review F-101 code quality
> Use git-ops to merge F-101
```

## State Management

### Understanding Project State

The `.longbuilder/state/` directory maintains project state:

```
.longbuilder/state/
├── current-phase.json       # {"phase": "Phase 2", "phase_goal": "MVP"}
├── feature-status.json      # {"F-101": {"status": "complete"}}
├── session-log.jsonl        # Append-only work log
├── next-action.txt          # "Run integration checkpoint IC2"
└── handoffs/                # Session handoff documents
```

### Using State in Sessions

```bash
# Check current phase
> What phase are we in?
[Uses project_state.get_phase()]

# Check next action
> What should I work on next?
[Uses project_state.get_next_action()]

# Update feature status
> Mark F-101 as complete
[Uses project_state.update_feature()]
```

### Manual State Inspection

```bash
# View current phase
cat .longbuilder/state/current-phase.json

# View all feature statuses
cat .longbuilder/state/feature-status.json | jq

# View recent actions
tail -10 .longbuilder/state/session-log.jsonl

# View next action
cat .longbuilder/state/next-action.txt

# View latest handoff
ls -t .longbuilder/state/handoffs/ | head -1 | xargs cat
```

## Quality Gates

### Level 1: Pre-Implementation

**Blocks**: Cannot start coding

**Gates**:
- Spec completeness
- Test plan approval
- Design review

**Evidence**: Spec docs, test plans, design reviews

### Level 2: Feature-Level

**Blocks**: Cannot merge feature

**Gates**:
- Test coverage ≥90%
- Integration tests pass
- Browser tests (2+ browsers)
- Performance <100ms p95
- Edge cases tested

**Evidence**: Coverage reports, test results, performance benchmarks

### Level 3: Phase-Level

**Blocks**: Cannot advance to next phase

**Gates**:
- 100% features complete
- Cross-feature integration works
- 100% regression suite passes
- Performance benchmarks met
- User acceptance approved

**Evidence**: Feature status, integration checkpoint report, regression results

### Level 4: Pre-Ship

**Blocks**: Cannot deploy to production

**Gates**:
- Full feature coverage
- Load testing (10K words, 5 concurrent users)
- Security review (0 high/critical)
- WCAG 2.1 AA accessibility
- 4 browsers × 2 versions tested
- Complete documentation

**Evidence**: Feature inventory, load test, security scan, a11y audit, browser matrix

### Running Quality Gates

```bash
# Level 2 (feature-level)
> Use quality-gate-enforcer to validate F-101 against Level 2 gates

# Level 3 (phase-level)
> Run integration-checkpoint recipe for IC2

# Level 4 (pre-ship)
> Use quality-gate-enforcer to validate project against Level 4 gates
```

## Browser Integration

The bundle integrates with your browser automation tools for full-stack validation.

### Setup

The bundle automatically includes:
- `amplifier-bundle-browser` - Browser automation
- `amplifier-browser-debugger` - DOM/state inspection
- `amplifier-ux-analyzer` - Visual regression

### Using in Test Specs

Test specifications use browser tools:

```yaml
# tests/features/F-101-bold.yaml
feature:
  id: F-101
  name: Bold text formatting

actions:
  - open: "http://localhost:3000"
  - type: "Hello World"
  - keyboard: "Control+a"
  - click: "#bold-button"

assertions:
  behavior:
    - selector: "#editor strong"
      contains: "Hello World"
  
  state:
    - backend: "document.runs[0].properties.bold"
      equals: true
  
  visual:
    - screenshot: "bold-text.png"
      compare_to: "baselines/bold-text.png"
      threshold: 0.95
```

### Execution

Agents execute test specs using your tools:

```python
# agent-browser executes actions
from agent_browser import open, type, keyboard, click

open("http://localhost:3000")
type("Hello World")
keyboard("Control+a")
click("#bold-button")

# browser-debugger captures state
from browser_debugger import capture

state = capture()
assert state.backend.document.runs[0].properties.bold == True

# ux-analyzer validates visuals
from ux_analyzer import compare

result = compare(
    screenshot="screenshots/bold-text.png",
    baseline="baselines/bold-text.png",
    threshold=0.95
)
assert result.similarity >= 0.95
```

## Customization

### State Directory

Change state location in `~/.amplifier/settings.yaml`:

```yaml
project-orchestrator:
  state_dir: ".project-state"  # Default: .longbuilder/state
```

### Quality Gate Thresholds

Customize in `.longbuilder/quality-gates.yaml`:

```yaml
gates:
  level_2:
    - name: test_coverage
      threshold: 0.95  # Raise to 95%
    
    - name: performance
      threshold: 50    # Lower to 50ms p95
```

### Session Types

Add custom session patterns in `.longbuilder/session-types.yaml`:

```yaml
session_types:
  - name: accessibility-audit
    agent: validation-architect
    recipe: custom-a11y-audit.yaml
```

## Troubleshooting

### State Directory Not Found

```bash
# Check if initialized
ls -la .longbuilder/state/

# Initialize manually
mkdir -p .longbuilder/state/handoffs
echo '{}' > .longbuilder/state/current-phase.json
echo '{}' > .longbuilder/state/feature-status.json
touch .longbuilder/state/session-log.jsonl
echo "Initialize project" > .longbuilder/state/next-action.txt
```

### Quality Gates Failing

```bash
# Check evidence
ls -la evidence/level-2/F-101/

# Re-run validation
> Use quality-gate-enforcer to validate F-101 with evidence collection
```

### Integration Checkpoint Blocked

```bash
# Check specific failures
cat test-results/IC2/CHECKPOINT_REPORT.md

# Fix issues and re-run
> Run integration-checkpoint IC2 again after fixes
```

### Browser Tests Not Working

```bash
# Verify browser tools installed
amplifier bundle list | grep browser

# Test browser connection
> Use agent-browser to open http://localhost:3000 and verify it works
```

## Best Practices

### 1. Component-First Always

✅ Build and test architectural components before adding features
❌ Jump straight to feature development

### 2. MVP Mindset

✅ Select 10-15 core features that prove the system
❌ Try to build all 287 features before validating

### 3. Fresh Sessions

✅ Start new session for each major task with handoff
❌ Continue in 200-turn sessions with accumulated context

### 4. Quality Gates Are Hard Stops

✅ Fix gate failures immediately
❌ "We'll fix it later" or lower thresholds without justification

### 5. Evidence-Based Decisions

✅ "Coverage report shows 92%"
❌ "I think it's well tested"

### 6. Integration Checkpoints Frequently

✅ Run checkpoint after each phase
❌ Build everything, integrate once at the end

## Examples

See the `examples/` directory:
- `word3-case-study/` - 287-feature collaborative editor
- `cli-tool/` - Smaller project example
- `library/` - Library development pattern

## Getting Help

- Check [WORD3_CASE_STUDY.md](WORD3_CASE_STUDY.md) for real-world example
- Review [CUSTOMIZATION.md](CUSTOMIZATION.md) for advanced configuration
- See [BROWSER_INTEGRATION.md](BROWSER_INTEGRATION.md) for browser tool details

## License

MIT License - see [LICENSE](../LICENSE)
