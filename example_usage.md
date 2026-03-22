# Example Usage Guide

## Quick Examples for Different Research Domains

### 1. Machine Learning Classification Research

```bash
./init_research.sh

# Inputs:
# Project name: image_classifier
# Research domain: computer vision classification  
# Primary metric: accuracy
# Time budget: 10 minutes
# Data type: images
```

Then customize:
- Update `prepare.py` to load image datasets (CIFAR-10, ImageNet, etc.)
- Modify `experiment.py` with CNN architectures
- Agent will experiment with different architectures, optimizers, augmentations

### 2. Time Series Forecasting Research

```bash
./init_research.sh

# Inputs:
# Project name: stock_predictor
# Research domain: time series forecasting
# Primary metric: mse
# Time budget: 5 minutes  
# Data type: time series
```

Then customize:
- Update `prepare.py` to load time series data
- Modify `experiment.py` with LSTM/GRU/Transformer models
- Agent will experiment with window sizes, architectures, features

### 3. Natural Language Processing Research

```bash
./init_research.sh

# Inputs:
# Project name: sentiment_analysis
# Research domain: text classification
# Primary metric: f1_score
# Time budget: 15 minutes
# Data type: text
```

Then customize:
- Update `prepare.py` to load text datasets and tokenize
- Modify `experiment.py` with transformer models
- Agent will experiment with embeddings, architectures, fine-tuning

### 4. Reinforcement Learning Research

```bash
./init_research.sh

# Inputs:
# Project name: game_agent
# Research domain: reinforcement learning
# Primary metric: reward
# Time budget: 30 minutes
# Data type: game states
```

Then customize:
- Update `prepare.py` to create environment interface
- Modify `experiment.py` with RL algorithms (DQN, PPO, etc.)
- Agent will experiment with network architectures, hyperparameters

### 5. Scientific Computing Research

```bash
./init_research.sh

# Inputs:
# Project name: molecule_optimizer
# Research domain: computational chemistry
# Primary metric: binding_affinity
# Time budget: 1 hour
# Data type: molecular structures
```

Then customize:
- Update `prepare.py` to load molecular data (SMILES, graphs)
- Modify `experiment.py` with graph neural networks
- Agent will experiment with architectures, features, objectives

## Agent Prompt Examples

After setting up your project, here are example prompts for your AI agent:

### Starting Research
```
Look at program.md and let's begin autonomous research. First, read all the files to understand the setup, then run the baseline experiment.
```

### Continuing Research
```
Continue the research loop. Check the results.tsv for previous experiments and try new approaches based on what worked.
```

### Focused Research
```
Focus on improving the model architecture. Try different layer configurations, activation functions, and connectivity patterns.
```

### Analysis Mode
```
Analyze the results.tsv file and identify patterns. What approaches consistently work? What should we try next?
```

## Customization Tips

### 1. Domain-Specific Metrics
Edit `config/metrics.py` to add your domain metrics:
```python
def compute_domain_metric(predictions, targets):
    # Your custom metric logic
    return metric_value
```

### 2. Data Preprocessing
Modify `prepare.py` data loading:
```python
def load_data(split):
    # Your data loading logic
    if split == "train":
        return load_train_data()
    elif split == "validation":
        return load_val_data()
```

### 3. Model Architecture
Update `experiment.py` model class:
```python
class ExperimentalModel:
    def __init__(self, config):
        # Your model initialization
        self.layers = build_architecture(config)
```

### 4. Training Strategy
Customize the training loop:
```python
def run_experiment():
    # Your training logic
    for epoch in range(num_epochs):
        train_one_epoch()
        validate()
```

## Monitoring Progress

### Check Experiment Results
```bash
# View all experiments
cat results.tsv | column -t -s $'\t'

# View successful experiments only
grep "keep" results.tsv | column -t -s $'\t'

# Plot metric over time (requires matplotlib)
python -c "
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('results.tsv', sep='\t')
df['metric'].plot()
plt.xlabel('Experiment')
plt.ylabel('Metric')
plt.show()
"
```

### Monitor Live Training
```bash
# Watch latest experiment log
tail -f experiments/exp_*.log

# Check GPU usage (NVIDIA)
watch nvidia-smi

# Check system resources
htop
```

## Best Practices

1. **Start Simple**: Begin with a minimal baseline that works
2. **Log Everything**: Ensure all experiments are tracked in results.tsv
3. **Version Control**: Commit successful experiments to git
4. **Resource Monitoring**: Keep an eye on memory and compute usage
5. **Patience**: Let the agent run overnight for best results
6. **Review Patterns**: Periodically analyze what works and why
7. **Iterate on program.md**: Improve agent instructions based on results

## Troubleshooting

### Common Issues and Solutions

**Issue**: Experiments crash immediately
- Check data paths in prepare.py
- Verify dependencies are installed
- Reduce batch size or model size

**Issue**: No improvement over many experiments  
- Review failed experiments for patterns
- Expand search space in program.md
- Try more radical changes

**Issue**: Resource exhaustion
- Reduce model size or batch size
- Adjust TIME_BUDGET in constants.py
- Add memory cleanup between experiments

**Issue**: Agent gets stuck
- Add more specific guidance to program.md
- Provide example successful configurations
- Reset to baseline and try different approach