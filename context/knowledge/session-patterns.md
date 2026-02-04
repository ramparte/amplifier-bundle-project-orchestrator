# Session Patterns

Six orchestrated session types for different phases of work.

## Pattern 1: Antagonistic Validation

**Purpose**: Find gaps BEFORE coding begins

**When to use**: Starting a new phase

**Process**:
1. Feature Extraction & Gap Analysis (4h)
2. User Journey Validation (4h)
3. Competitor Comparison (3h)
4. Specification Quality Audit (4h) - TESTABLE framework
5. Red Team Session (4h) - 5 adversarial roles
6. Synthesis & Verdict (2h)

**Outputs**:
- VALIDATION_REPORT.md
- VALIDATION_ACTIONS.md (gaps to fix)
- Verdict: PASS / CONDITIONAL PASS / FAIL

**Next session**: Fix gaps, then test specification

## Pattern 2: Test Specification

**Purpose**: Write declarative test specs with 3 validation layers

**When to use**: After spec approved, before implementation

**Process**:
1. Read feature specification
2. Design test cases (behavior, state, visual)
3. Write YAML test specification
4. Review for completeness

**Test spec format**:
```yaml
feature:
  id: feature-id
  depends_on: [dependencies]

actions:
  - open: "url"
  - click: "selector"
  - type: "text"

assertions:
  behavior: [DOM/UI checks]
  state: [backend validation]
  visual: [screenshot comparison]
```

**Outputs**:
- tests/features/{feature-id}.yaml

**Next session**: Test validation (mutation testing)

## Pattern 3: Test Validation

**Purpose**: Verify tests catch bugs (mutation testing)

**When to use**: After test spec written

**Process**:
1. Inject bugs into system
2. Run tests - should FAIL
3. If tests pass with bugs, fix tests
4. Document validation results

**Mutation strategies**:
- Remove functionality
- Apply wrong values
- Break integrations
- Skip validations

**Outputs**:
- validation-results/{feature-id}-mutations.json
- Pass if tests catch ALL injected bugs

**Next session**: TDD implementation

## Pattern 4: TDD Implementation

**Purpose**: Build feature using test-driven development

**When to use**: After tests validated

**Process**:
1. Load test specification
2. RED - Run test, watch it fail
3. GREEN - Write minimal code to pass
4. REFACTOR - Clean up code
5. Repeat for all test cases

**Cycle**:
```
RED → GREEN → REFACTOR → RED → GREEN → REFACTOR → ...
```

**Outputs**:
- Implemented feature
- All tests passing
- Clean, refactored code

**Next session**: Quality gate validation

## Pattern 5: Quality Gate Validation

**Purpose**: Enforce quality standards with evidence

**When to use**: After feature implemented

**Process**:
1. Run test coverage analysis
2. Run integration tests
3. Execute browser tests (2+ browsers)
4. Measure performance
5. Validate edge cases
6. Collect evidence
7. Generate report

**Level 2 Gates**:
- Test coverage ≥90%
- Integration tests pass
- Browser tests in 2+ browsers
- Performance <100ms p95
- Edge cases tested

**Outputs**:
- evidence/level-2/{feature-id}/ (test results, coverage, performance)
- QUALITY_GATE_REPORT.md
- Verdict: PASS / FAIL

**Next session**: Review & merge (if PASS)

## Pattern 6: Review & Merge

**Purpose**: Final review and integration

**When to use**: After quality gates pass

**Process**:
1. Code review (quality, tests, docs)
2. Architecture review (simplicity, patterns)
3. Integration check (no conflicts)
4. Create commit with proper message
5. Merge to main branch
6. Update feature status

**Review criteria**:
- Code quality
- Test quality
- Documentation complete
- No unnecessary complexity
- Proper error handling

**Outputs**:
- Feature merged
- Feature status: complete
- Handoff for next feature

## Session Orchestration

**Decision tree**:
```
Start new phase?
  → Antagonistic Validation

Write tests?
  → Test Specification

Validate tests?
  → Test Validation

Implement feature?
  → TDD Implementation

Check quality?
  → Quality Gate Validation

Review & merge?
  → Review & Merge
```

## Handoff Documents

Each session creates a handoff for the next:

**Format**:
```markdown
# Handoff: {Session Type} → {Next Session Type}

## Completed
- Task 1
- Task 2

## Outputs
- File 1
- File 2

## Next Action
{Specific task for next session}

## Context
{Only what next session needs}
```

## State Updates

Each session updates project state:

```python
# Log action
project_state.log_action({
    "session_type": "test-specification",
    "feature_id": "F-101",
    "status": "complete",
    "outputs": ["tests/features/F-101.yaml"]
})

# Update feature
project_state.update_feature("F-101", {
    "status": "tests_written",
    "next_session": "test-validation"
})

# Set next action
project_state.set_next_action(
    "Run test validation for F-101 (mutation testing)"
)
```

## Pattern Benefits

**Fresh context**: Each session starts clean, better reasoning

**Clear boundaries**: One session = one task type

**State persistence**: Work survives session boundaries

**Evidence-based**: Every session produces artifacts

**Orchestrated**: System routes to appropriate session type
