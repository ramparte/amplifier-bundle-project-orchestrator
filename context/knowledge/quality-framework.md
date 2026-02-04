# Quality Gate Framework

Evidence-based quality enforcement at 4 levels.

## Philosophy

**Quality gates are HARD STOPS based on EVIDENCE, not opinions.**

Traditional approach:
- "Looks good to me" ✗
- "I think it's tested" ✗
- "Feels fast enough" ✗

Project Orchestrator approach:
- Coverage report shows 92% ✓
- Performance benchmark shows 87ms p95 ✓
- Browser tests show 15/15 passing ✓

## The 4 Levels

### Level 1: Pre-Implementation Gates

**Purpose**: Block coding until specs are complete

**When**: Before ANY code is written

**Gates**:
1. **Spec Completeness** - Acceptance criteria defined
2. **Test Plan Approval** - Tests reviewed and validated
3. **Design Review** - Architecture approved

**Evidence Required**:
- Spec document with TESTABLE framework criteria met
- Test plan YAML files with reviewer approval
- Design review document with approver signature

**Enforcement**: Cannot start implementation without all 3 approvals

---

### Level 2: Feature-Level Gates

**Purpose**: Ensure individual features meet quality standards

**When**: After feature implementation, before merge

**Gates**:
1. **Test Coverage** - ≥90% code coverage
2. **Integration Tests** - All integration tests pass
3. **Browser Testing** - Manual tests in ≥2 browsers
4. **Performance** - <100ms p95 latency
5. **Edge Cases** - All edge cases tested

**Evidence Required**:
- `coverage-report.html` showing ≥90%
- `integration-test-results.xml` showing 100% pass
- Browser test checklists (Chrome, Firefox minimum)
- Performance report with p95 latency measurement
- Edge case test results

**Enforcement**: Cannot merge feature without passing all 5 gates

---

### Level 3: Phase-Level Gates

**Purpose**: Validate phase completion before advancing

**When**: End of each phase, at integration checkpoints

**Gates**:
1. **Feature Completion** - 100% of phase features complete
2. **Cross-Feature Integration** - Features work together
3. **Regression Suite** - 100% pass rate
4. **Performance Benchmarks** - All benchmarks met
5. **User Acceptance** - Stakeholder approval

**Evidence Required**:
- Feature status report (all marked "complete")
- Integration checkpoint report (all tests passing)
- Regression suite results (100% pass)
- Performance benchmark dashboard
- User acceptance document (signed)

**Enforcement**: Cannot start next phase without passing all 5 gates

---

### Level 4: Pre-Ship Gates

**Purpose**: Final validation before production deployment

**When**: Before ANY production release

**Gates**:
1. **Feature Coverage** - All planned features implemented
2. **Load Testing** - System handles production load
3. **Security Review** - 0 high/critical vulnerabilities
4. **Accessibility** - WCAG 2.1 AA compliant
5. **Browser Matrix** - 4 browsers × 2 versions tested
6. **Documentation** - Complete and accurate

**Evidence Required**:
- Feature inventory with 100% implementation
- Load test report (10K words, 5 concurrent users)
- Security scan results (0 high/critical issues)
- Accessibility audit report (WCAG 2.1 AA)
- Browser compatibility matrix (all passing)
- Documentation checklist (100% complete)

**Enforcement**: Cannot deploy to production without passing all 6 gates

---

## Evidence Collection Standards

### Storage Structure

```
evidence/
├── level-1/              # Pre-implementation
│   ├── {feature-id}/
│   │   ├── spec.md
│   │   ├── test-plan.yaml
│   │   └── design-review.md
├── level-2/              # Feature-level
│   ├── {feature-id}/
│   │   ├── coverage-report.html
│   │   ├── integration-tests.xml
│   │   ├── browser-tests/
│   │   │   ├── chrome.md
│   │   │   └── firefox.md
│   │   ├── performance-report.json
│   │   └── edge-cases.json
├── level-3/              # Phase-level
│   ├── {phase-id}/
│   │   ├── feature-status.json
│   │   ├── integration-checkpoint.md
│   │   ├── regression-results.xml
│   │   ├── performance-benchmarks.json
│   │   └── user-acceptance.pdf
└── level-4/              # Pre-ship
    ├── feature-inventory.csv
    ├── load-test-results.json
    ├── security-scan.pdf
    ├── accessibility-audit.html
    ├── browser-matrix/
    │   ├── chrome-latest.json
    │   ├── chrome-previous.json
    │   ├── firefox-latest.json
    │   └── [8 total: 4 browsers × 2 versions]
    └── documentation-checklist.md
```

### Evidence Formats

**Test Results**: JUnit XML or JSON
**Coverage**: HTML report + JSON summary
**Performance**: JSON with metrics + charts
**Browser Tests**: Markdown checklist + screenshots
**Security**: PDF report from scanner
**Accessibility**: HTML report from audit tool

### Evidence Retention

- Keep evidence for ALL releases
- Archive after 1 year
- Never delete pre-ship evidence

---

## Gate Validation Process

### 1. Execute Tests/Checks

Run automated validation:
```bash
# Level 2 example
npm test -- --coverage
npm run test:integration
python validation-system/run-browser-tests.py
python validation-system/run-performance-tests.py
```

### 2. Collect Evidence

Save results to evidence directory:
```python
collect_evidence(
    level=2,
    target_id="F-101",
    results={
        "coverage": coverage_report,
        "integration": integration_results,
        "browser": browser_test_results,
        "performance": performance_metrics,
        "edge_cases": edge_case_results
    }
)
```

### 3. Validate Gates

Check each gate passes:
```python
def validate_gates(level, target_id):
    gates = get_gates(level)
    results = []
    
    for gate in gates:
        evidence = load_evidence(level, target_id, gate.name)
        passed = gate.validate(evidence)
        results.append({
            "gate": gate.name,
            "passed": passed,
            "evidence": evidence.path
        })
    
    return all(r["passed"] for r in results), results
```

### 4. Generate Report

Create verdict document:
```markdown
# Quality Gate Report: Level {level} - {target_id}

**Date**: {timestamp}
**Status**: PASS / FAIL

## Gate Results

### Gate 1: {name}
- **Status**: PASS ✓ / FAIL ✗
- **Result**: {measurement} ({threshold})
- **Evidence**: {path}

[Repeat for all gates]

## Overall Verdict

**{PASS/FAIL}** - {summary}

## Next Action
{what to do next}
```

### 5. Enforce Decision

```python
if not all_gates_passed:
    # BLOCK progress
    project_state.set_status(target_id, "blocked")
    project_state.set_next_action(f"Fix {failed_count} gate failures")
    raise GateFailure(failures)
else:
    # ALLOW progress
    project_state.set_status(target_id, "approved")
    record_gate_passage(level, target_id, evidence_path)
```

---

## Browser Tool Integration

### Level 2 Gate: Browser Testing

Use your browser automation tools:

```python
from agent_browser import open, click, type, keyboard
from browser_debugger import capture
from ux_analyzer import compare

# Execute user flow
open("http://localhost:3000")
click("#bold-button")

# Capture state
state = capture()
assert state.backend.document.bold == True

# Visual validation
screenshot = capture_screenshot()
result = compare(screenshot, baseline)
assert result.similarity >= 0.95
```

**Evidence**:
- Execution logs
- State snapshots
- Screenshots
- Comparison reports

### Level 3 Gate: Integration Checkpoint

Full-stack validation using all 3 tools:

```python
# Coordinate browser automation
from amplifier_bundle_browser import execute_workflow

# Run comprehensive test suite
workflow_results = execute_workflow("integration-checkpoint-IC2")

# Collect evidence
evidence = {
    "browser_automation": workflow_results.logs,
    "state_captures": workflow_results.states,
    "visual_regression": workflow_results.screenshots,
    "performance": workflow_results.metrics
}
```

---

## TESTABLE Framework

Specifications must meet 8 criteria to pass Level 1 gates:

- **T**estable - Can write automated test
- **E**xhaustive - All edge cases covered
- **S**pecific - No ambiguity
- **T**raceable - Maps to code and tests
- **A**cceptance-defined - Clear "done" criteria
- **B**ounded - Scope is clear
- **L**inked - Dependencies identified
- **E**rror-handled - Failure modes specified

**Validation**:
```python
def validate_testable(spec):
    checks = {
        "testable": has_test_cases(spec),
        "exhaustive": has_edge_cases(spec),
        "specific": no_ambiguous_language(spec),
        "traceable": has_traceability_matrix(spec),
        "acceptance_defined": has_acceptance_criteria(spec),
        "bounded": has_scope_definition(spec),
        "linked": has_dependency_list(spec),
        "error_handled": has_error_scenarios(spec)
    }
    return all(checks.values()), checks
```

---

## Customization

### Adjusting Thresholds

Edit `.longbuilder/quality-gates.yaml`:

```yaml
gates:
  level_2:
    - name: test_coverage
      threshold: 0.90  # Default 90%, adjust as needed
      
    - name: performance
      threshold: 100   # p95 latency in ms
      
    - name: visual_similarity
      threshold: 0.95  # 95% similarity
```

### Adding Custom Gates

```yaml
gates:
  level_2:
    - name: custom_security_check
      validator: custom_validators.security_check
      threshold: 0
      evidence_path: evidence/level-2/{id}/security.json
```

### Disabling Gates (Not Recommended)

```yaml
gates:
  level_2:
    - name: browser_testing
      enabled: false  # Disable gate (USE WITH CAUTION)
```

---

## Common Questions

**Q: Can we skip gates for "quick fixes"?**
A: No. Gates exist to prevent "quick fixes" from breaking things.

**Q: What if a gate is blocking urgent work?**
A: Fix the issue causing the gate failure. If the gate is wrong, change the threshold.

**Q: Can we lower thresholds temporarily?**
A: Yes, but document WHY and WHEN you'll restore them.

**Q: What if we can't collect evidence automatically?**
A: Manual evidence is acceptable if documented and repeatable.

**Q: Can we add more gates?**
A: Yes! Add domain-specific gates as needed.

---

## Remember

> "The gates are not obstacles. They are safety rails that prevent shipping broken features."

Quality gates enforce standards when pressure mounts. They prevent:
- Shipping untested code
- Merging features that break integration
- Advancing phases with incomplete work
- Deploying to production with known issues

**Gates are non-negotiable.** Failed gates BLOCK progress. No exceptions.
