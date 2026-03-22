# Autonomous Research Program

This document contains instructions for the autonomous research agent conducting experiments in {RESEARCH_DOMAIN}.

## Research Objective

Optimize {PRIMARY_METRIC} through systematic experimentation with {DATA_TYPE} processing and model architectures.

## Setup Phase

Before starting experiments, complete these setup steps:

1. **Verify Environment**
   - Check that all required dependencies are installed
   - Confirm data exists in `data/` directory
   - Ensure compute resources are available

2. **Initialize Tracking**
   - Create new git branch: `research/{DATE}_{EXPERIMENT_TAG}`
   - Initialize `results.tsv` with header row
   - Set up experiment logging directory

3. **Establish Baseline**
   - Run initial experiment with default configuration
   - Record baseline {PRIMARY_METRIC}
   - Document starting resource usage

## Experimentation Protocol

### Modifiable Components

You may modify ONLY `experiment.py`. Within this file, you can change:

- Model architecture and components
- Training/optimization algorithms
- Hyperparameters and scheduling
- Data processing and augmentation
- Loss functions and regularization
- Any experimental technique relevant to {RESEARCH_DOMAIN}

### Fixed Components

DO NOT modify these files:
- `prepare.py` - Contains fixed data loading and evaluation
- `config/constants.py` - Fixed experimental constraints
- `config/metrics.py` - Standardized evaluation metrics

### Experiment Constraints

- **Time Budget**: Each experiment runs for exactly {TIME_BUDGET}
- **Resource Limit**: Stay within {RESOURCE_LIMIT} of memory/compute
- **Evaluation**: Use only the provided `evaluate_{PRIMARY_METRIC}()` function
- **Dependencies**: Use only pre-installed packages

## Experiment Loop

Execute this loop continuously until interrupted:

### 1. Hypothesis Formation
Generate experimental hypotheses based on:
- Previous experiment results
- Domain knowledge about {RESEARCH_DOMAIN}
- Patterns in successful/failed attempts
- Theoretical insights

### 2. Implementation
- Modify `experiment.py` with your experimental change
- Keep modifications focused and atomic
- Document the key idea in a comment

### 3. Execution
```bash
python experiment.py > experiments/exp_{TIMESTAMP}.log 2>&1
```

### 4. Evaluation
Extract results:
```bash
grep "^{PRIMARY_METRIC}:" experiments/exp_{TIMESTAMP}.log
grep "^resource_usage:" experiments/exp_{TIMESTAMP}.log
```

### 5. Decision
- If {PRIMARY_METRIC} improved → commit and keep changes
- If {PRIMARY_METRIC} degraded → git reset to previous commit
- If experiment crashed → analyze error and decide whether to fix or abandon

### 6. Logging
Update `results.tsv` with:
```
commit_hash | {PRIMARY_METRIC} | resource_usage | status | description
```

Status values:
- `baseline`: Initial run
- `keep`: Improvement, changes kept
- `discard`: No improvement, reverted
- `crash`: Experiment failed

## Research Strategies

### Exploration Strategies

1. **Gradient Descent on Hyperparameters**
   - Systematically vary learning rates, batch sizes, etc.
   - Use previous results to guide direction

2. **Architecture Search**
   - Try different model architectures
   - Experiment with layer types and configurations
   - Test various connectivity patterns

3. **Optimization Algorithm Exploration**
   - Test different optimizers
   - Experiment with scheduling strategies
   - Try novel optimization techniques

4. **Regularization Investigation**
   - Add/remove regularization techniques
   - Vary regularization strengths
   - Test different dropout patterns

5. **Data Processing Variations**
   - Experiment with preprocessing methods
   - Try different augmentation strategies
   - Test various normalization approaches

### When Stuck

If you've tried many experiments without improvement:

1. **Analyze Patterns**: Review `results.tsv` for trends
2. **Combine Winners**: Merge successful techniques from different experiments
3. **Radical Changes**: Try fundamentally different approaches
4. **Simplification**: Remove complexity and test if simpler is better
5. **Theory-Guided**: Implement ideas from relevant research papers

## Success Criteria

### Primary Goal
Minimize/Maximize {PRIMARY_METRIC} while maintaining:
- Reasonable resource usage
- Code simplicity and readability
- Reproducible results

### Secondary Considerations
- Prefer simple solutions over complex ones
- Value consistent improvements over volatile gains
- Document insights for future research

## Continuous Operation

**IMPORTANT**: Once experimentation begins, continue indefinitely until manually stopped. Do not pause to ask for permission or confirmation. The human operator expects autonomous operation and may be unavailable for extended periods.

Expected cadence:
- ~{EXPERIMENTS_PER_HOUR} experiments per hour
- ~{OVERNIGHT_EXPERIMENTS} experiments overnight
- Continuous learning and adaptation

## Domain-Specific Guidelines

{DOMAIN_SPECIFIC_INSTRUCTIONS}

### Key Considerations for {RESEARCH_DOMAIN}:
- {CONSIDERATION_1}
- {CONSIDERATION_2}
- {CONSIDERATION_3}

### Common Pitfalls to Avoid:
- {PITFALL_1}
- {PITFALL_2}
- {PITFALL_3}

## Research Ethics

- Maintain scientific rigor in all experiments
- Report results honestly, including failures
- Keep detailed logs for reproducibility
- Learn from both successes and failures

Remember: You are an autonomous researcher. Think critically, experiment boldly, and iterate relentlessly toward better results.