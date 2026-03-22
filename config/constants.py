#!/usr/bin/env python3
# ABOUTME: Fixed constants and configuration values for experiments
# ABOUTME: These values remain constant across all experiments

"""
Fixed Constants Configuration
DO NOT MODIFY DURING EXPERIMENTS
These constants define the boundaries and constraints of the research.
"""

# ==============================================================================
# TIME AND RESOURCE CONSTRAINTS
# ==============================================================================

# Experiment time limits
TIME_BUDGET_SECONDS = 300  # Total wall-clock time for each experiment
STARTUP_OVERHEAD_SECONDS = 30  # Expected startup/compilation time
MAX_EXPERIMENT_TIME = 600  # Kill experiment if it exceeds this

# Resource constraints  
MAX_MEMORY_GB = 16.0  # Maximum memory usage
MAX_GPU_MEMORY_GB = 48.0  # Maximum GPU memory (if applicable)
CPU_CORES = 8  # Number of CPU cores available

# ==============================================================================
# DATA SPECIFICATIONS
# ==============================================================================

# Data dimensions
MAX_SEQUENCE_LENGTH = 1024  # Maximum sequence/sample length
VOCAB_SIZE = 32000  # Vocabulary size for text data
INPUT_DIMENSIONS = 512  # Input feature dimensions
OUTPUT_CLASSES = 100  # Number of output classes/targets

# Data splits
TRAIN_SPLIT_RATIO = 0.8
VAL_SPLIT_RATIO = 0.1  
TEST_SPLIT_RATIO = 0.1

# Batching constraints
MIN_BATCH_SIZE = 1
MAX_BATCH_SIZE = 512
DEFAULT_BATCH_SIZE = 32

# ==============================================================================
# MODEL CONSTRAINTS
# ==============================================================================

# Architecture limits
MAX_MODEL_PARAMETERS = 1e9  # Maximum number of parameters
MAX_LAYERS = 100  # Maximum depth
MAX_HIDDEN_DIM = 4096  # Maximum hidden dimension

# Training constraints
MAX_LEARNING_RATE = 1.0
MIN_LEARNING_RATE = 1e-8
MAX_GRADIENT_NORM = 10.0

# ==============================================================================
# EVALUATION SETTINGS
# ==============================================================================

# Evaluation frequency
EVAL_EVERY_N_STEPS = 100  # Run validation every N training steps
CHECKPOINT_EVERY_N_STEPS = 500  # Save checkpoint every N steps
LOG_EVERY_N_STEPS = 10  # Log metrics every N steps

# Evaluation data
EVAL_NUM_BATCHES = 50  # Number of validation batches to evaluate
EVAL_DETERMINISTIC = True  # Use deterministic evaluation

# Early stopping
EARLY_STOPPING_PATIENCE = 20  # Stop if no improvement for N evals
EARLY_STOPPING_MIN_DELTA = 1e-6  # Minimum improvement to reset patience

# ==============================================================================
# EXPERIMENT TRACKING
# ==============================================================================

# File paths
RESULTS_FILE = "results.tsv"
EXPERIMENT_LOG_DIR = "experiments/"
CHECKPOINT_DIR = "checkpoints/"
TENSORBOARD_DIR = "tensorboard/"

# Git settings
GIT_BRANCH_PREFIX = "research/"
COMMIT_MESSAGE_TEMPLATE = "Experiment: {description} | Metric: {metric:.6f}"

# Logging settings
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s | %(levelname)s | %(message)s"
VERBOSE_LOGGING = False

# ==============================================================================
# DOMAIN-SPECIFIC CONSTANTS
# ==============================================================================

# Add your domain-specific constants here
# Examples:

# For NLP tasks
# MAX_TOKEN_LENGTH = 512
# SPECIAL_TOKENS = ["<PAD>", "<UNK>", "<BOS>", "<EOS>"]

# For computer vision
# IMAGE_SIZE = (224, 224)
# NUM_CHANNELS = 3
# NORMALIZATION_MEAN = [0.485, 0.456, 0.406]
# NORMALIZATION_STD = [0.229, 0.224, 0.225]

# For time series
# WINDOW_SIZE = 100
# PREDICTION_HORIZON = 10
# SAMPLING_RATE = 1.0

# For reinforcement learning
# MAX_EPISODE_LENGTH = 1000
# DISCOUNT_FACTOR = 0.99
# EXPLORATION_EPSILON = 0.1

# ==============================================================================
# HARDWARE SETTINGS
# ==============================================================================

# Device configuration
DEVICE_TYPE = "cuda"  # "cuda", "cpu", "mps", etc.
DEVICE_ID = 0  # GPU device ID
MIXED_PRECISION = True  # Use mixed precision training
COMPILE_MODEL = True  # Use torch.compile or similar

# Performance settings
NUM_WORKERS = 4  # Data loading workers
PIN_MEMORY = True  # Pin memory for faster GPU transfer
PERSISTENT_WORKERS = True  # Keep workers alive between epochs

# ==============================================================================
# REPRODUCIBILITY
# ==============================================================================

RANDOM_SEED = 42
DETERMINISTIC_ALGORITHMS = True
DISABLE_CUDNN_BENCHMARKING = True

# ==============================================================================
# VALIDATION FUNCTIONS
# ==============================================================================

def validate_config():
    """Validate that all constants are within reasonable ranges"""
    assert TRAIN_SPLIT_RATIO + VAL_SPLIT_RATIO + TEST_SPLIT_RATIO == 1.0
    assert MIN_BATCH_SIZE <= DEFAULT_BATCH_SIZE <= MAX_BATCH_SIZE
    assert MIN_LEARNING_RATE < MAX_LEARNING_RATE
    assert TIME_BUDGET_SECONDS > STARTUP_OVERHEAD_SECONDS
    assert MAX_MEMORY_GB > 0
    assert MAX_MODEL_PARAMETERS > 0
    return True

# Validate on import
validate_config()