---
bundle:
  name: project-orchestrator
  version: 1.0.0
  description: Multi-phase project orchestration for complex applications with 100+ features
  author: ramparte
  repository: https://github.com/ramparte/amplifier-bundle-project-orchestrator
  license: MIT

includes:
  # Foundation base capabilities
  - bundle: git+https://github.com/microsoft/amplifier-foundation@main
  
  # Browser automation tools
  - bundle: git+https://github.com/ramparte/amplifier-bundle-browser@main
  - module: git+https://github.com/ramparte/amplifier-browser-debugger@main
  - module: git+https://github.com/ramparte/amplifier-ux-analyzer@main
  
  # Development methodology
  - bundle: git+https://github.com/microsoft/amplifier-bundle-deliberate-development@main
  
  # Recipe execution system
  - bundle: git+https://github.com/microsoft/amplifier-bundle-recipes@main
  
  # Project orchestrator behavior (tools + agents + context)
  - behavior: project-orchestrator:behaviors/project-orchestrator
---

# Project Orchestrator

**Multi-phase project management for large-scale application development (100-300+ features)**

## What This Provides

This bundle orchestrates complex software projects with:

- **Phase-based roadmaps** with integration checkpoints
- **Session orchestration** - 6 session patterns for different work types
- **Persistent state** across multiple sessions
- **Quality gates** at multiple levels (pre-implementation, feature, phase, pre-ship)
- **Component-first validation** - test architecture before features
- **MVP strategy** - prove system with 10 features, then expand incrementally
- **Antagonistic validation** - catch gaps before coding
- **Browser automation integration** - full-stack validation with UI testing

## When to Use

Perfect for:
- Building applications with 100-300+ features
- Multi-month development timelines (3-12 months)
- Component-based architectures needing integration validation
- Projects requiring state persistence across many sessions
- Full-stack applications with browser UI validation
- Teams needing quality gate enforcement

## Quick Start

```bash
# 1. Initial project setup
amplifier tool invoke recipes operation=execute \
  recipe_path=@project-orchestrator:recipes/project-kickoff.yaml \
  context='{"project_name": "my-app", "target_features": 150}'

# 2. Phase planning with validation
amplifier tool invoke recipes operation=execute \
  recipe_path=@project-orchestrator:recipes/phase-planning.yaml \
  context='{"phase_name": "Phase 1: Core Features"}'

# 3. Feature development
amplifier tool invoke recipes operation=execute \
  recipe_path=@project-orchestrator:recipes/feature-cycle.yaml \
  context='{"feature_id": "F-101", "feature_name": "Bold formatting"}'
```

## Dependencies

```yaml
includes:
  # Browser automation tools
  - bundle: git+https://github.com/ramparte/amplifier-bundle-browser@main
  - module: git+https://github.com/ramparte/amplifier-browser-debugger@main
  - module: git+https://github.com/ramparte/amplifier-ux-analyzer@main
  
  # Development methodology
  - bundle: git+https://github.com/microsoft/amplifier-bundle-deliberate-development@main
  
  # Foundation agents
  - bundle: git+https://github.com/microsoft/amplifier-foundation@main
  
  # Recipe system
  - bundle: git+https://github.com/microsoft/amplifier-bundle-recipes@main

  # Project orchestrator behavior
  - behavior: project-orchestrator:behaviors/project-orchestrator
```

## Documentation

- [USAGE_GUIDE.md](docs/USAGE_GUIDE.md) - Complete usage guide
- [WORD3_CASE_STUDY.md](docs/WORD3_CASE_STUDY.md) - Reference implementation
- [CUSTOMIZATION.md](docs/CUSTOMIZATION.md) - Customization guide

## License

MIT License - see [LICENSE](LICENSE)

---

**Built from real-world experience developing Word3, a 287-feature collaborative editor.**
