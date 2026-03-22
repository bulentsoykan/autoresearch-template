#!/usr/bin/env python3
# ABOUTME: Main experimental code that the agent modifies during research
# ABOUTME: Contains model architecture, training loop, and optimization logic

"""
Autonomous Research Experiment File
This is the ONLY file modified by the research agent.
All experimental changes happen here.
"""

import time
import os
import sys
from dataclasses import dataclass
from typing import Dict, Any, Optional

# Fixed imports from non-modifiable files
from prepare import (
    load_data,
    create_dataloader,
    evaluate_metric,
    get_time_budget,
    get_resource_limit
)
from config.constants import *
from config.metrics import *

# ==============================================================================
# EXPERIMENTAL ZONE - Everything below can be modified
# ==============================================================================

@dataclass
class ExperimentConfig:
    """Configuration for the current experiment"""
    # Architecture parameters
    model_type: str = "baseline"
    hidden_dim: int = 256
    num_layers: int = 4
    dropout_rate: float = 0.1
    
    # Training parameters  
    learning_rate: float = 0.001
    batch_size: int = 32
    optimizer: str = "adam"
    scheduler: str = "cosine"
    
    # Regularization
    weight_decay: float = 0.01
    gradient_clip: float = 1.0
    
    # Data processing
    augmentation: bool = False
    preprocessing: str = "standard"


class ExperimentalModel:
    """
    Main model class for experiments.
    Modify architecture, forward pass, loss computation, etc.
    """
    
    def __init__(self, config: ExperimentConfig):
        self.config = config
        self._build_model()
        
    def _build_model(self):
        """Construct the model architecture"""
        # TODO: Implement model architecture based on config
        # This is where you define layers, connections, etc.
        pass
        
    def forward(self, inputs: Any) -> Any:
        """Forward pass through the model"""
        # TODO: Implement forward pass
        pass
        
    def compute_loss(self, predictions: Any, targets: Any) -> float:
        """Compute loss for training"""
        # TODO: Implement loss computation
        pass
        
    def optimize_step(self, loss: float):
        """Perform optimization step"""
        # TODO: Implement optimization logic
        pass


def run_experiment():
    """
    Main experimental loop.
    This function orchestrates the entire experiment.
    """
    
    # Initialize configuration
    config = ExperimentConfig()
    
    # Track experiment metrics
    metrics = {
        "start_time": time.time(),
        "steps": 0,
        "best_metric": float('inf'),
    }
    
    # Load data
    print("Loading data...")
    train_data = load_data("train")
    val_data = load_data("validation")
    
    # Create data loaders
    train_loader = create_dataloader(train_data, config.batch_size, shuffle=True)
    val_loader = create_dataloader(val_data, config.batch_size, shuffle=False)
    
    # Initialize model
    print("Initializing model...")
    model = ExperimentalModel(config)
    
    # Training loop
    print("Starting training...")
    time_budget = get_time_budget()
    start_time = time.time()
    
    while (time.time() - start_time) < time_budget:
        # Training epoch
        for batch in train_loader:
            # Forward pass
            predictions = model.forward(batch['input'])
            
            # Compute loss
            loss = model.compute_loss(predictions, batch['target'])
            
            # Optimization step
            model.optimize_step(loss)
            
            metrics['steps'] += 1
            
            # Check time budget
            if (time.time() - start_time) >= time_budget:
                break
        
        # Validation
        val_metric = validate(model, val_loader)
        
        # Track best performance
        if val_metric < metrics['best_metric']:
            metrics['best_metric'] = val_metric
            save_checkpoint(model, metrics)
        
        # Log progress
        elapsed = time.time() - start_time
        print(f"Time: {elapsed:.1f}s | Steps: {metrics['steps']} | "
              f"Val {PRIMARY_METRIC}: {val_metric:.6f}")
    
    # Final evaluation
    print("\n" + "="*50)
    print("EXPERIMENT COMPLETE")
    print("="*50)
    
    final_metric = evaluate_metric(model, val_loader)
    resource_usage = get_resource_usage()
    
    # Print results in parseable format
    print(f"{PRIMARY_METRIC}: {final_metric:.6f}")
    print(f"resource_usage: {resource_usage:.1f}")
    print(f"training_seconds: {time.time() - start_time:.1f}")
    print(f"total_steps: {metrics['steps']}")
    
    return final_metric


def validate(model: ExperimentalModel, dataloader: Any) -> float:
    """Validation loop"""
    total_metric = 0
    num_batches = 0
    
    for batch in dataloader:
        predictions = model.forward(batch['input'])
        batch_metric = compute_metric(predictions, batch['target'])
        total_metric += batch_metric
        num_batches += 1
    
    return total_metric / max(num_batches, 1)


def save_checkpoint(model: ExperimentalModel, metrics: Dict):
    """Save model checkpoint"""
    # TODO: Implement checkpoint saving if needed
    pass


def get_resource_usage() -> float:
    """Get current resource usage (memory/compute)"""
    # TODO: Implement resource tracking
    return 0.0


def compute_metric(predictions: Any, targets: Any) -> float:
    """Compute evaluation metric"""
    # TODO: Implement metric computation
    return 0.0


# ==============================================================================
# MAIN ENTRY POINT
# ==============================================================================

if __name__ == "__main__":
    try:
        result = run_experiment()
        sys.exit(0)
    except KeyboardInterrupt:
        print("\nExperiment interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nExperiment failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)