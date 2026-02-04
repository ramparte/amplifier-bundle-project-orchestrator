# Project Orchestrator Philosophy

Core principles for managing large-scale software projects (100-300+ features).

## The Problem

Traditional project management fails for complex applications because:
- **Plans become stale** - Detailed upfront planning wastes effort
- **Context accumulation** - Long sessions degrade reasoning quality
- **Integration failures** - Testing features individually misses system issues
- **Quality erosion** - Without hard gates, quality slips under pressure
- **Premature optimization** - Building all features before validating architecture

## The Solution

### 1. Component-First Architecture Validation

**Test architectural layers BEFORE building features.**

Traditional approach:
```
Build Feature 1 → Test
Build Feature 2 → Test
...
Build Feature 100 → Test
Integrate all → FAILS (expensive to fix)
```

Project Orchestrator approach:
```
Build Component 1 (isolated) → Test
Build Component 2 (isolated) → Test
Build Component 3 (isolated) → Test
Integration Checkpoint 1 → Validate
   ↓ (architecture proven)
Add features incrementally → Test after each
```

**Why**: Architectural failures are 10x more expensive than feature bugs. Catch them early.

### 2. MVP Strategy

**Prove the system works with 10-15 features, not 100-300.**

Don't build:
- All 287 features
- Then test integration
- Then discover architecture problems

Instead:
- Select 10 core features that exercise the full system
- Build end-to-end
- Validate architecture works
- Then add features incrementally

**Why**: You want to discover architectural problems when you have 10 features, not 287.

### 3. Fresh Session Strategy

**Better reasoning in isolated contexts.**

Problem: Long sessions accumulate irrelevant context
- Old features
- Past bugs
- Abandoned approaches
- Degraded reasoning quality

Solution: Session-based workflow
- Each session = ONE well-defined task
- Handoff document = ONLY what next session needs
- State files = persistent progress
- Fresh context = better reasoning

**Why**: Context is expensive - use it surgically, not accumulatively.

### 4. Persistent State Across Sessions

**Large projects can't fit in one session.**

System:
```
.longbuilder/state/
├── current-phase.json       # Where are we?
├── feature-status.json      # What's done/pending?
├── session-log.jsonl        # Complete work history
├── next-action.txt          # Human-readable next step
└── handoffs/                # Context for next session
```

**Why**: Projects span days/weeks/months. Need durable state that survives session boundaries.

### 5. Antagonistic Validation

**Validate BEFORE coding, not after.**

Traditional:
```
Write spec → Code → Test → Discover spec was incomplete
```

Project Orchestrator:
```
Write spec → Antagonistic validation → Find gaps → Fix spec → THEN code
```

Antagonistic validation asks:
- Is the feature list complete?
- Are specs testable?
- What edge cases are missing?
- What dependencies are unclear?
- What will break?

**Why**: Finding spec gaps before coding is 100x cheaper than after.

### 6. Quality Gates (Evidence-Based)

**Hard stops based on evidence, not opinions.**

4 levels:
- **Level 1: Pre-Implementation** - Blocks coding without complete spec
- **Level 2: Feature-Level** - Blocks feature completion (coverage, tests, performance)
- **Level 3: Phase-Level** - Blocks phase advancement (integration, regression)
- **Level 4: Pre-Ship** - Blocks production (load testing, security, accessibility)

Each gate requires EVIDENCE:
- Test coverage report (not "I think it's tested")
- Performance benchmarks (not "feels fast")
- Browser test results (not "looks good to me")

**Why**: Quality erosion happens gradually. Gates enforce standards.

### 7. Placeholder Expansion (Just-in-Time Planning)

**Don't over-plan. Plan when you need it.**

Problem: Detailed plans for future work become stale

Solution: Placeholders with expansion instructions
```markdown
### PLACEHOLDER: Implement Tables (Phase 4)
**When you reach this**: 
1. Extract table features from inventory
2. Run antagonistic validation
3. Create test specifications
4. Expand into detailed tasks
```

Balance: Have a roadmap, but defer detailed planning.

**Why**: Requirements change. Plans written 3 months ago are often wrong.

### 8. Integration Checkpoints

**Validate integration frequently, not just at the end.**

Traditional waterfall:
```
Build everything → Integration test → FAILS
```

Project Orchestrator:
```
Phase 1 complete → Integration Checkpoint 1 → Validate
Phase 2 complete → Integration Checkpoint 2 → Validate
Phase N complete → Integration Checkpoint N → Validate
```

Each checkpoint:
- Unit tests (components work independently)
- Integration tests (components work together)
- Browser automation (end-to-end flows)
- Visual regression (UI consistency)
- Performance benchmarks
- Regression suite

**Why**: Integration problems compound. Catch them after each phase, not at the end.

## The Full Workflow

```
1. PROJECT KICKOFF
   - Extract feature inventory
   - Create component-first roadmap
   - Initialize state system

2. PHASE PLANNING (repeat for each phase)
   - Antagonistic validation (find gaps)
   - Fix gaps
   - Create phase plan
   
3. FEATURE DEVELOPMENT (repeat for each feature)
   - Write test specification (3 validation layers)
   - Validate tests (mutation testing)
   - Design review
   - TDD implementation
   - Quality gate validation (Level 2)
   - Code review
   - Merge

4. INTEGRATION CHECKPOINT (after each phase)
   - Unit tests
   - Integration tests
   - Browser automation
   - Visual regression
   - Performance benchmarks
   - Regression suite
   - Verdict: PASS/FAIL (blocks if FAIL)

5. PHASE TRANSITION
   - Mark phase complete
   - Update state
   - Create handoff
   - Start next phase

6. REPEAT 2-5 until all phases complete

7. PRE-SHIP VALIDATION (Level 4 gates)
   - Full feature coverage
   - Load testing
   - Security review
   - Accessibility audit
   - Browser matrix (4 browsers × 2 versions)
   - Documentation complete
   - Verdict: SHIP / NO-SHIP
```

## Key Metrics

Track these throughout the project:

**Velocity**
- Features completed per week
- Time per feature (should decrease over time)
- Integration checkpoint pass rate

**Quality**
- Test coverage (target: ≥90%)
- Quality gate pass rate
- Regression rate (should approach 0%)
- Bug escape rate (found after merge)

**Health**
- Technical debt backlog size
- Documentation coverage
- Performance trend (should improve or stay flat)

## Anti-Patterns to Avoid

### 1. Waterfall Thinking
❌ "Build all 287 features, then test integration"
✅ "Prove architecture with 10 features, then expand"

### 2. Skipping Validation
❌ "The spec looks good, let's code"
✅ "Run antagonistic validation first"

### 3. Long Sessions
❌ "Continue working in this 200-turn session"
✅ "Start fresh session with handoff"

### 4. Ignoring Gates
❌ "We'll fix test coverage later"
✅ "Block merge until coverage ≥90%"

### 5. Over-Planning
❌ "Detailed plan for all 287 features upfront"
✅ "Roadmap with placeholders, expand just-in-time"

### 6. Integration at the End
❌ "Build everything, integrate once"
✅ "Integration checkpoints after each phase"

## Success Indicators

You're succeeding when:

✅ Architecture validated early (Phase 1)
✅ MVP proves system works (Phase 2)
✅ Features added incrementally without breaking system
✅ Integration checkpoints pass consistently
✅ Quality gates enforced (no exceptions)
✅ Velocity increases over time (learning curve)
✅ Bug escape rate near zero
✅ Technical debt stays manageable
✅ Documentation stays current

## Remember

> "The goal is not to follow a process. The goal is to ship high-quality software. The process exists to prevent quality erosion."

The project orchestrator is a framework, not a straightjacket. Adapt it to your project's needs. But don't skip the core principles:
- Component-first validation
- MVP strategy
- Quality gates (evidence-based)
- Integration checkpoints
- Fresh session strategy

These principles prevent the most common large project failures.
