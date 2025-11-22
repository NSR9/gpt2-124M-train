# Script to visualize training progress
import json
import matplotlib.pyplot as plt
import os

def plot_training_logs():
    """Plot training loss over time"""
    # Load training log
    with open('logs/training_log.json', 'r') as f:
        training_log = json.load(f)
    
    steps = [entry['step'] for entry in training_log]
    losses = [entry['loss'] for entry in training_log]
    lrs = [entry['lr'] for entry in training_log]
    
    # Create figure with subplots
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    
    # Plot loss
    ax1.plot(steps, losses, 'b-', linewidth=2, label='Training Loss')
    ax1.axhline(y=0.1, color='r', linestyle='--', label='Target Loss (0.1)')
    ax1.set_xlabel('Training Step', fontsize=12)
    ax1.set_ylabel('Loss', fontsize=12)
    ax1.set_title('GPT-2 Training Loss on Shakespeare', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=10)
    
    # Add min loss annotation
    min_loss = min(losses)
    min_step = steps[losses.index(min_loss)]
    ax1.annotate(f'Min Loss: {min_loss:.6f}',
                xy=(min_step, min_loss),
                xytext=(min_step + len(steps)*0.1, min_loss + 0.5),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=10,
                bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))
    
    # Plot learning rate
    ax2.plot(steps, lrs, 'g-', linewidth=2, label='Learning Rate')
    ax2.set_xlabel('Training Step', fontsize=12)
    ax2.set_ylabel('Learning Rate', fontsize=12)
    ax2.set_title('Learning Rate Schedule', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=10)
    
    plt.tight_layout()
    
    # Save figure
    os.makedirs('logs', exist_ok=True)
    plt.savefig('logs/training_plot.png', dpi=150, bbox_inches='tight')
    print(f"Saved training plot to logs/training_plot.png")
    
    # Print statistics
    print(f"\n{'='*60}")
    print("TRAINING STATISTICS")
    print(f"{'='*60}")
    print(f"Total steps: {max(steps)}")
    print(f"Final loss: {losses[-1]:.6f}")
    print(f"Minimum loss: {min_loss:.6f} (at step {min_step})")
    print(f"Initial loss: {losses[0]:.6f}")
    print(f"Loss reduction: {losses[0] - losses[-1]:.6f}")
    print(f"Target achieved: {'YES ✓' if losses[-1] < 0.1 else 'NO ✗'}")
    print(f"{'='*60}\n")
    
    plt.show()

if __name__ == "__main__":
    if os.path.exists('logs/training_log.json'):
        plot_training_logs()
    else:
        print("Training log not found. Please run train_gpt2.py first.")

