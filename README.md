# Research Project Template

## Overview
This is a generalized template for autonomous and self-improving research projects, inspired by the autoresearch structure but adaptable to any domain.

## Structure

```
{PROJECT_NAME}/
├── README.md           # Project overview and context
├── program.md          # Agent instructions and research methodology
├── prepare.py          # Fixed utilities, data prep, evaluation metrics
├── experiment.py       # Main experimental code (agent modifies this)
├── results.tsv         # Experiment tracking
├── config/
│   ├── constants.py    # Fixed constants and configurations
│   └── metrics.py      # Evaluation metrics definitions
├── data/
│   └── .gitkeep        # Data directory
└── experiments/
    └── .gitkeep        # Experiment logs and outputs
```

## Quick Start

1. Copy this template to start a new research project
2. Run `./init_research.sh` to scaffold a new project
3. Customize the domain-specific elements
4. Configure your agent with `program.md`
5. Begin autonomous experimentation

## Core Principles

### Fixed vs Variable Components
- **Fixed**: Data preparation, evaluation metrics, core utilities
- **Variable**: Experimental code, hyperparameters, architectures

### Time-Boxed Experiments
- Each experiment runs for a fixed time budget
- Results are directly comparable regardless of changes
- Enables autonomous overnight research

### Single Source of Truth
- One file for modifications (`experiment.py`)
- Clear metric for success
- Atomic commits for each experiment

### Autonomous Operation
- Agent runs experiments continuously
- Keeps successful changes, discards failures
- Logs all attempts for analysis

## Customization Guide

### 1. Define Your Domain
Replace placeholder values in files:
- `{RESEARCH_DOMAIN}`: Your research area (e.g., "protein folding", "market prediction")
- `{PRIMARY_METRIC}`: Main success metric (e.g., "accuracy", "RMSE", "F1 score")
- `{TIME_BUDGET}`: Experiment duration (e.g., "5 minutes", "1 hour")
- `{DATA_TYPE}`: Type of data (e.g., "sequences", "images", "time series")

### 2. Set Up Evaluation
Modify `config/metrics.py` to define:
- Primary evaluation metric
- Secondary metrics
- Validation methodology

### 3. Configure Constraints
Edit `config/constants.py` to set:
- Resource limits (memory, compute)
- Time budgets
- Data specifications

### 4. Design Agent Instructions
Customize `program.md` with:
- Experimentation guidelines
- Domain-specific knowledge
- Search strategies

## Workflow

1. **Initialize**: Set up branch, verify data, create results tracking
2. **Experiment**: Modify code, run experiment, measure results
3. **Evaluate**: Compare against baseline, decide keep/discard
4. **Iterate**: Continue with new hypotheses based on results
5. **Analyze**: Review experiment log for patterns and insights

## Best Practices

- Start with a strong baseline
- Make one change at a time
- Log everything
- Prefer simplicity over complexity
- Let the agent run overnight for 100+ experiments
- Review patterns in failed experiments

## Extension Points

- Add multiple agents for different research strategies
- Implement meta-learning from experiment history
- Create domain-specific analysis tools
- Build visualization for experiment trajectories