#!/usr/bin/env python3
# ABOUTME: Evaluation metrics definitions for research experiments
# ABOUTME: Defines primary and secondary metrics for measuring success

"""
Metrics Configuration
DO NOT MODIFY DURING EXPERIMENTS
This file defines how experiments are evaluated.
"""

from typing import Any, Dict, List, Tuple, Optional
import numpy as np

# ==============================================================================
# PRIMARY METRIC CONFIGURATION
# ==============================================================================

# The main metric that determines experiment success
# Lower is better by convention (use negative if maximizing)
PRIMARY_METRIC = "loss"  # Change to your domain's primary metric

# Metric optimization direction
METRIC_MINIMIZE = True  # True = lower is better, False = higher is better

# Metric bounds (for sanity checking)
METRIC_MIN_VALID = 0.0  # Minimum valid metric value
METRIC_MAX_VALID = 100.0  # Maximum valid metric value

# ==============================================================================
# METRIC IMPLEMENTATIONS
# ==============================================================================

def compute_loss(predictions: Any, targets: Any, **kwargs) -> float:
    """
    Compute the primary loss/metric.
    
    Args:
        predictions: Model predictions
        targets: Ground truth targets
        **kwargs: Additional arguments
    
    Returns:
        Loss value (lower is better)
    """
    # TODO: Implement your primary metric
    # This is a placeholder - replace with actual implementation
    
    # Example for MSE:
    # return np.mean((predictions - targets) ** 2)
    
    # Example for cross-entropy:
    # return -np.mean(targets * np.log(predictions + 1e-8))
    
    # Example for custom metric:
    # return your_custom_metric(predictions, targets)
    
    return 0.0


def compute_accuracy(predictions: Any, targets: Any) -> float:
    """
    Compute accuracy metric.
    
    Args:
        predictions: Model predictions
        targets: Ground truth targets
    
    Returns:
        Accuracy value (0 to 1)
    """
    # TODO: Implement accuracy for your domain
    # Example for classification:
    # pred_classes = np.argmax(predictions, axis=-1)
    # target_classes = np.argmax(targets, axis=-1)
    # return np.mean(pred_classes == target_classes)
    
    return 0.0


def compute_precision_recall(predictions: Any, targets: Any) -> Tuple[float, float]:
    """
    Compute precision and recall.
    
    Args:
        predictions: Model predictions
        targets: Ground truth targets
    
    Returns:
        Tuple of (precision, recall)
    """
    # TODO: Implement for your domain
    return 0.0, 0.0


def compute_f1_score(predictions: Any, targets: Any) -> float:
    """
    Compute F1 score.
    
    Args:
        predictions: Model predictions
        targets: Ground truth targets
    
    Returns:
        F1 score value
    """
    precision, recall = compute_precision_recall(predictions, targets)
    if precision + recall == 0:
        return 0.0
    return 2 * (precision * recall) / (precision + recall)


def compute_perplexity(loss: float) -> float:
    """
    Compute perplexity from loss (for language models).
    
    Args:
        loss: Cross-entropy loss
    
    Returns:
        Perplexity value
    """
    return np.exp(loss)


def compute_mse(predictions: Any, targets: Any) -> float:
    """
    Compute mean squared error.
    
    Args:
        predictions: Model predictions
        targets: Ground truth targets
    
    Returns:
        MSE value
    """
    return np.mean((predictions - targets) ** 2)


def compute_mae(predictions: Any, targets: Any) -> float:
    """
    Compute mean absolute error.
    
    Args:
        predictions: Model predictions
        targets: Ground truth targets
    
    Returns:
        MAE value
    """
    return np.mean(np.abs(predictions - targets))


def compute_rmse(predictions: Any, targets: Any) -> float:
    """
    Compute root mean squared error.
    
    Args:
        predictions: Model predictions
        targets: Ground truth targets
    
    Returns:
        RMSE value
    """
    return np.sqrt(compute_mse(predictions, targets))

# ==============================================================================
# COMPOSITE METRICS
# ==============================================================================

def compute_all_metrics(predictions: Any, targets: Any, 
                       loss: Optional[float] = None) -> Dict[str, float]:
    """
    Compute all relevant metrics for the experiment.
    
    Args:
        predictions: Model predictions
        targets: Ground truth targets
        loss: Pre-computed loss (optional)
    
    Returns:
        Dictionary of metric names and values
    """
    metrics = {}
    
    # Primary metric
    if loss is not None:
        metrics[PRIMARY_METRIC] = loss
    else:
        metrics[PRIMARY_METRIC] = compute_loss(predictions, targets)
    
    # Add secondary metrics based on your domain
    # Uncomment/modify as needed:
    
    # For classification tasks
    # metrics["accuracy"] = compute_accuracy(predictions, targets)
    # metrics["f1_score"] = compute_f1_score(predictions, targets)
    # precision, recall = compute_precision_recall(predictions, targets)
    # metrics["precision"] = precision
    # metrics["recall"] = recall
    
    # For regression tasks
    # metrics["mse"] = compute_mse(predictions, targets)
    # metrics["mae"] = compute_mae(predictions, targets)
    # metrics["rmse"] = compute_rmse(predictions, targets)
    
    # For language modeling
    # metrics["perplexity"] = compute_perplexity(metrics[PRIMARY_METRIC])
    
    return metrics

# ==============================================================================
# METRIC UTILITIES
# ==============================================================================

def is_better_metric(new_value: float, old_value: float) -> bool:
    """
    Check if new metric value is better than old value.
    
    Args:
        new_value: New metric value
        old_value: Previous best metric value
    
    Returns:
        True if new value is better
    """
    if METRIC_MINIMIZE:
        return new_value < old_value
    else:
        return new_value > old_value


def is_valid_metric(value: float) -> bool:
    """
    Check if metric value is within valid range.
    
    Args:
        value: Metric value to check
    
    Returns:
        True if value is valid
    """
    return METRIC_MIN_VALID <= value <= METRIC_MAX_VALID


def format_metric(value: float, name: str = PRIMARY_METRIC) -> str:
    """
    Format metric value for display.
    
    Args:
        value: Metric value
        name: Metric name
    
    Returns:
        Formatted string
    """
    if name in ["accuracy", "f1_score", "precision", "recall"]:
        return f"{value:.4%}"  # Show as percentage
    elif name in ["loss", "mse", "mae", "rmse"]:
        return f"{value:.6f}"
    elif name == "perplexity":
        return f"{value:.2f}"
    else:
        return f"{value:.6f}"


def aggregate_metrics(metrics_list: List[Dict[str, float]]) -> Dict[str, float]:
    """
    Aggregate metrics across multiple batches.
    
    Args:
        metrics_list: List of metric dictionaries from different batches
    
    Returns:
        Aggregated metrics dictionary
    """
    if not metrics_list:
        return {}
    
    aggregated = {}
    all_keys = set()
    for m in metrics_list:
        all_keys.update(m.keys())
    
    for key in all_keys:
        values = [m[key] for m in metrics_list if key in m]
        if values:
            aggregated[key] = np.mean(values)
            aggregated[f"{key}_std"] = np.std(values)
    
    return aggregated

# ==============================================================================
# SPECIALIZED METRICS (Domain-Specific)
# ==============================================================================

# Add your domain-specific metrics here
# Examples:

def compute_bleu_score(predictions: List[str], targets: List[str]) -> float:
    """BLEU score for text generation tasks"""
    # TODO: Implement BLEU score
    return 0.0


def compute_iou(predictions: Any, targets: Any) -> float:
    """Intersection over Union for segmentation tasks"""
    # TODO: Implement IoU
    return 0.0


def compute_auc_roc(predictions: Any, targets: Any) -> float:
    """Area Under ROC Curve for binary classification"""
    # TODO: Implement AUC-ROC
    return 0.0


def compute_map(predictions: Any, targets: Any) -> float:
    """Mean Average Precision for object detection"""
    # TODO: Implement mAP
    return 0.0