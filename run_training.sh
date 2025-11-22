#!/bin/bash
# Training script for GPT-2 on Shakespeare

echo "========================================="
echo "GPT-2 Shakespeare Training Script"
echo "========================================="
echo ""

# Create necessary directories
mkdir -p logs checkpoints

# Check if input.txt exists
if [ ! -f "input.txt" ]; then
    echo "ERROR: input.txt not found!"
    echo "Please ensure the Shakespeare text file is in the current directory."
    exit 1
fi

# Check Python and dependencies
echo "Checking dependencies..."
python3 -c "import torch; import tiktoken; print('Dependencies OK')" || {
    echo "Installing dependencies..."
    pip install -r requirements.txt
}

echo ""
echo "Starting training..."
echo "This will train for 20,000 steps to achieve loss < 0.05"
echo ""

# Run training
python3 train_gpt2.py

# Plot results if training completed
if [ -f "logs/training_log.json" ]; then
    echo ""
    echo "Generating training visualizations..."
    python3 plot_training.py
fi

echo ""
echo "========================================="
echo "Training Complete!"
echo "========================================="
echo "Check logs/ directory for:"
echo "  - training_log.json: Full training metrics"
echo "  - final_samples.txt: Generated text samples"
echo "  - training_plot.png: Loss visualization"
echo ""
echo "Check checkpoints/ directory for saved models"
echo "========================================="

