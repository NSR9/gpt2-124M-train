---
title: Shakespeare GPT-2 Generator
emoji: 🎭
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 4.0.0
app_file: app.py
pinned: false
license: mit
---

# 🎭 Shakespeare GPT-2 Text Generator

A **124M parameter decoder-only transformer** trained on Shakespeare's complete works. This model generates Shakespeare-style text using GPT-2 architecture.

## Model Details

- **Architecture**: GPT-2 (12 layers, 12 heads, 768 embedding dim)
- **Parameters**: ~124 Million
- **Training Data**: Complete works of Shakespeare (~1.1M tokens)
- **Final Training Loss**: < 0.05
- **Training Steps**: 20,000
- **Training Time**: ~3-4 hours on NVIDIA T4 GPU

## How to Use

1. **Enter a prompt** - Try character names like "ROMEO:", "JULIET:", "First Citizen:"
2. **Adjust parameters**:
   - **Temperature** (0.1-2.0): Lower = focused, Higher = creative
   - **Top-k** (10-100): Lower = consistent, Higher = diverse
   - **Max Length**: Number of tokens to generate (50-500)
3. **Click Generate** and watch the magic! 🎭

## Training Details

The model was trained as part of the ERAv4 Session 12 assignment:
- Batch size: 16
- Sequence length: 128
- Learning rate: 6e-4 with warmup
- Optimizer: AdamW with weight decay
- Gradient clipping: 1.0

## Example Outputs

**Prompt**: "First Citizen:"
```
First Citizen:
Before we proceed any further, hear me speak.
You are all resolved rather to die than to famish?
```

**Prompt**: "ROMEO:"
```
ROMEO:
O, she doth teach the torches to burn bright!
It seems she hangs upon the cheek of night...
```

## GitHub Repository

📦 [View full code, training logs, and documentation](https://github.com/NSR9/gpt2-124M-train)

## Technical Stack

- **PyTorch** - Deep learning framework
- **TikToken** - GPT-2 BPE tokenizer
- **Gradio** - Interactive UI framework

---

*Trained by [@NSR9](https://github.com/NSR9) for ERAv4 Session 12*

