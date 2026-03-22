#!/bin/bash
# Research Project Initialization Script
# Creates a new research project from the template with proper structure

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# ==============================================================================
# CONFIGURATION
# ==============================================================================

TEMPLATE_DIR="$(dirname "$0")"
DEFAULT_PARENT_DIR="../"

# ==============================================================================
# FUNCTIONS
# ==============================================================================

print_header() {
    echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${BLUE}║         Autonomous Research Project Initialization         ║${NC}"
    echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
    echo
}

print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

print_info() {
    echo -e "${YELLOW}→${NC} $1"
}

prompt_input() {
    local prompt="$1"
    local default="$2"
    local result
    
    if [ -n "$default" ]; then
        read -p "$(echo -e "${BLUE}?${NC} $prompt [$default]: ")" result
        result="${result:-$default}"
    else
        read -p "$(echo -e "${BLUE}?${NC} $prompt: ")" result
    fi
    
    echo "$result"
}

create_project_structure() {
    local project_path="$1"
    
    # Create directory structure
    mkdir -p "$project_path"
    mkdir -p "$project_path/data"
    mkdir -p "$project_path/experiments"
    mkdir -p "$project_path/checkpoints"
    mkdir -p "$project_path/config"
    
    # Copy template files
    cp "$TEMPLATE_DIR/README.md" "$project_path/"
    cp "$TEMPLATE_DIR/program.md" "$project_path/"
    cp "$TEMPLATE_DIR/prepare.py" "$project_path/"
    cp "$TEMPLATE_DIR/experiment.py" "$project_path/"
    cp -r "$TEMPLATE_DIR/config/"* "$project_path/config/"
    
    # Create .gitignore
    cat > "$project_path/.gitignore" << 'EOF'
# Data and cache
data/
*.cache
*.pkl
*.npy
*.npz

# Experiments and logs
experiments/
*.log
results.tsv

# Checkpoints and models
checkpoints/
*.pt
*.pth
*.ckpt
*.h5
*.pb

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.env
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
.DS_Store

# Jupyter
.ipynb_checkpoints/
*.ipynb

# Temporary files
*.tmp
*.bak
*~
EOF
    
    # Create initial results.tsv with header
    echo -e "commit\tmetric\tresource_gb\tstatus\tdescription" > "$project_path/results.tsv"
}

customize_project() {
    local project_path="$1"
    local project_name="$2"
    local domain="$3"
    local metric="$4"
    local time_budget="$5"
    local data_type="$6"
    
    # Update README.md
    sed -i.bak "s/{PROJECT_NAME}/$project_name/g" "$project_path/README.md"
    sed -i.bak "s/{RESEARCH_DOMAIN}/$domain/g" "$project_path/README.md"
    sed -i.bak "s/{PRIMARY_METRIC}/$metric/g" "$project_path/README.md"
    sed -i.bak "s/{TIME_BUDGET}/$time_budget/g" "$project_path/README.md"
    sed -i.bak "s/{DATA_TYPE}/$data_type/g" "$project_path/README.md"
    
    # Update program.md
    sed -i.bak "s/{RESEARCH_DOMAIN}/$domain/g" "$project_path/program.md"
    sed -i.bak "s/{PRIMARY_METRIC}/$metric/g" "$project_path/program.md"
    sed -i.bak "s/{TIME_BUDGET}/$time_budget/g" "$project_path/program.md"
    sed -i.bak "s/{DATA_TYPE}/$data_type/g" "$project_path/program.md"
    sed -i.bak "s/{RESOURCE_LIMIT}/16GB memory/g" "$project_path/program.md"
    sed -i.bak "s/{EXPERIMENTS_PER_HOUR}/12/g" "$project_path/program.md"
    sed -i.bak "s/{OVERNIGHT_EXPERIMENTS}/100/g" "$project_path/program.md"
    
    # Add placeholder domain-specific instructions
    sed -i.bak "s/{DOMAIN_SPECIFIC_INSTRUCTIONS}/Instructions specific to $domain research/g" "$project_path/program.md"
    sed -i.bak "s/{CONSIDERATION_1}/Consider data quality and preprocessing/g" "$project_path/program.md"
    sed -i.bak "s/{CONSIDERATION_2}/Balance exploration vs exploitation/g" "$project_path/program.md"
    sed -i.bak "s/{CONSIDERATION_3}/Monitor for overfitting/g" "$project_path/program.md"
    sed -i.bak "s/{PITFALL_1}/Avoid premature optimization/g" "$project_path/program.md"
    sed -i.bak "s/{PITFALL_2}/Don't ignore failed experiments/g" "$project_path/program.md"
    sed -i.bak "s/{PITFALL_3}/Maintain reproducibility/g" "$project_path/program.md"
    
    # Update config/metrics.py
    sed -i.bak "s/PRIMARY_METRIC = \"loss\"/PRIMARY_METRIC = \"$metric\"/g" "$project_path/config/metrics.py"
    
    # Remove backup files
    rm -f "$project_path"/*.bak "$project_path"/config/*.bak
}

initialize_git() {
    local project_path="$1"
    local project_name="$2"
    
    cd "$project_path"
    
    # Initialize git repository
    git init
    
    # Make initial commit
    git add .
    git commit -m "Initialize $project_name research project from template"
    
    # Create research branch
    local branch_name="research/$(date +%Y%m%d)_init"
    git checkout -b "$branch_name"
    
    print_success "Git repository initialized with branch: $branch_name"
}

create_requirements() {
    local project_path="$1"
    
    cat > "$project_path/requirements.txt" << 'EOF'
# Core dependencies
numpy>=1.21.0
scipy>=1.7.0
pandas>=1.3.0
scikit-learn>=1.0.0

# Deep learning (uncomment as needed)
# torch>=2.0.0
# tensorflow>=2.10.0
# jax>=0.4.0

# Visualization
matplotlib>=3.4.0
seaborn>=0.11.0

# Utilities
tqdm>=4.62.0
pyyaml>=5.4.0
jsonlines>=2.0.0

# Development
pytest>=6.2.0
black>=21.6b0
isort>=5.9.0
EOF
    
    # Create pyproject.toml for modern Python projects
    cat > "$project_path/pyproject.toml" << 'EOF'
[project]
name = "research-project"
version = "0.1.0"
description = "Autonomous research project"
requires-python = ">=3.8"

[tool.black]
line-length = 88
target-version = ['py38', 'py39', 'py310', 'py311']

[tool.isort]
profile = "black"
line_length = 88

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = "test_*.py"
EOF
}

# ==============================================================================
# MAIN SCRIPT
# ==============================================================================

main() {
    print_header
    
    # Get project configuration from user
    echo -e "${GREEN}Let's set up your new research project!${NC}\n"
    
    PROJECT_NAME=$(prompt_input "Project name" "my_research")
    RESEARCH_DOMAIN=$(prompt_input "Research domain (e.g., 'protein folding', 'time series prediction')" "machine learning")
    PRIMARY_METRIC=$(prompt_input "Primary metric (e.g., 'accuracy', 'mse', 'f1_score')" "loss")
    TIME_BUDGET=$(prompt_input "Time budget per experiment (e.g., '5 minutes', '1 hour')" "5 minutes")
    DATA_TYPE=$(prompt_input "Data type (e.g., 'images', 'text', 'tabular')" "numerical")
    PARENT_DIR=$(prompt_input "Parent directory for project" "$DEFAULT_PARENT_DIR")
    
    # Construct project path
    PROJECT_PATH="$PARENT_DIR/$PROJECT_NAME"
    
    # Check if directory already exists
    if [ -d "$PROJECT_PATH" ]; then
        print_error "Directory $PROJECT_PATH already exists!"
        read -p "$(echo -e "${YELLOW}?${NC} Overwrite? (y/N): ")" -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            print_info "Aborting..."
            exit 1
        fi
        rm -rf "$PROJECT_PATH"
    fi
    
    # Create project
    echo -e "\n${GREEN}Creating project structure...${NC}"
    create_project_structure "$PROJECT_PATH"
    print_success "Project structure created"
    
    # Customize with user inputs
    echo -e "\n${GREEN}Customizing project files...${NC}"
    customize_project "$PROJECT_PATH" "$PROJECT_NAME" "$RESEARCH_DOMAIN" "$PRIMARY_METRIC" "$TIME_BUDGET" "$DATA_TYPE"
    print_success "Project files customized"
    
    # Create requirements file
    echo -e "\n${GREEN}Creating requirements file...${NC}"
    create_requirements "$PROJECT_PATH"
    print_success "Requirements file created"
    
    # Initialize git repository
    echo -e "\n${GREEN}Initializing git repository...${NC}"
    read -p "$(echo -e "${BLUE}?${NC} Initialize git repository? (Y/n): ")" -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Nn]$ ]]; then
        initialize_git "$PROJECT_PATH" "$PROJECT_NAME"
    fi
    
    # Final summary
    echo -e "\n${GREEN}════════════════════════════════════════════════════════════${NC}"
    echo -e "${GREEN}✓ Project successfully created!${NC}"
    echo -e "${GREEN}════════════════════════════════════════════════════════════${NC}\n"
    
    print_info "Project location: $PROJECT_PATH"
    print_info "Research domain: $RESEARCH_DOMAIN"
    print_info "Primary metric: $PRIMARY_METRIC"
    print_info "Time budget: $TIME_BUDGET"
    
    echo -e "\n${YELLOW}Next steps:${NC}"
    echo "1. cd $PROJECT_PATH"
    echo "2. Customize prepare.py with your data loading logic"
    echo "3. Implement your baseline model in experiment.py"
    echo "4. Run: python prepare.py  # To prepare data"
    echo "5. Run: python experiment.py  # To test baseline"
    echo "6. Configure your AI agent with program.md"
    echo "7. Let the agent run experiments autonomously!"
    
    echo -e "\n${BLUE}Happy researching! 🚀${NC}"
}

# Run main function
main "$@"