# Enhanced GPT-2 Training Script with Logging and Sample Generation
# This script trains a 124M parameter decoder-only transformer model on Shakespeare text
import os
import math
import time
import inspect
import json
from dataclasses import dataclass
import torch
import torch.nn as nn
from torch.nn import functional as F
import tiktoken

# Create logs directory for training outputs
os.makedirs('logs', exist_ok=True)
os.makedirs('checkpoints', exist_ok=True)

class CausalSelfAttention(nn.Module):
    """Multi-head causal self-attention layer"""
    def __init__(self, config):
        super().__init__()
        assert config.n_embd % config.n_head == 0
        # key, query, value projections for all heads, but in a batch
        self.c_attn = nn.Linear(config.n_embd, 3 * config.n_embd)
        # output projection
        self.c_proj = nn.Linear(config.n_embd, config.n_embd)
        self.c_proj.NANOGPT_SCALE_INIT = 1
        # regularization
        self.n_head = config.n_head
        self.n_embd = config.n_embd
        # causal mask to ensure autoregressive property
        self.register_buffer("bias", torch.tril(torch.ones(config.block_size, config.block_size)).view(1, 1, config.block_size, config.block_size))

    def forward(self, x):
        B, T, C = x.size() # batch size, sequence length, embedding dimensionality (n_embd)
        # calculate query, key, values for all heads in batch and move head forward to be the batch dim
        qkv = self.c_attn(x)
        q, k, v = qkv.split(self.n_embd, dim=2)
        k = k.view(B, T, self.n_head, C // self.n_head).transpose(1, 2) # (B, nh, T, hs)
        q = q.view(B, T, self.n_head, C // self.n_head).transpose(1, 2) # (B, nh, T, hs)
        v = v.view(B, T, self.n_head, C // self.n_head).transpose(1, 2) # (B, nh, T, hs)

        # attention with scaled dot-product
        att = (q @ k.transpose(-2, -1)) * (1.0 / math.sqrt(k.size(-1)))
        att = att.masked_fill(self.bias[:, :, :T, :T] == 0, float('-inf'))
        att = F.softmax(att, dim=-1)
        y = att @ v # (B, nh, T, T) x (B, nh, T, hs) -> (B, nh, T, hs)

        y = y.transpose(1, 2).contiguous().view(B, T, C) # re-assemble all head outputs side by side
        # output projection
        y = self.c_proj(y)
        return y


class MLP(nn.Module):
    """Feed-forward network with GELU activation"""
    def __init__(self, config):
        super().__init__()
        self.c_fc    = nn.Linear(config.n_embd, 4 * config.n_embd)
        self.gelu    = nn.GELU(approximate='tanh')
        self.c_proj  = nn.Linear(4 * config.n_embd, config.n_embd)
        self.c_proj.NANOGPT_SCALE_INIT = 1

    def forward(self, x):
        x = self.c_fc(x)
        x = self.gelu(x)
        x = self.c_proj(x)
        return x

class Block(nn.Module):
    """Transformer block with pre-norm architecture"""
    def __init__(self, config):
        super().__init__()
        self.ln_1 = nn.LayerNorm(config.n_embd)
        self.attn = CausalSelfAttention(config)
        self.ln_2 = nn.LayerNorm(config.n_embd)
        self.mlp = MLP(config)

    def forward(self, x):
        # Pre-norm architecture: normalize before attention and MLP
        x = x + self.attn(self.ln_1(x))
        x = x + self.mlp(self.ln_2(x))
        return x


@dataclass
class GPTConfig:
    """GPT-2 124M configuration"""
    block_size: int = 1024  # max sequence length
    vocab_size: int = 50257  # number of tokens: 50,000 BPE merges + 256 bytes tokens + 1 <|endoftext|> token
    n_layer: int = 12  # number of transformer layers
    n_head: int = 12  # number of attention heads
    n_embd: int = 768  # embedding dimension


class GPT(nn.Module):
    """GPT-2 Decoder-only Transformer Model"""
    def __init__(self, config):
        super().__init__()
        self.config = config

        self.transformer = nn.ModuleDict(dict(
            wte = nn.Embedding(config.vocab_size, config.n_embd),  # token embeddings
            wpe = nn.Embedding(config.block_size, config.n_embd),  # position embeddings
            h = nn.ModuleList([Block(config) for _ in range(config.n_layer)]),  # transformer blocks
            ln_f = nn.LayerNorm(config.n_embd),  # final layer norm
        ))
        self.lm_head = nn.Linear(config.n_embd, config.vocab_size, bias=False)

        # weight sharing between token embeddings and output projection
        self.transformer.wte.weight = self.lm_head.weight

        # initialize weights with scaled initialization for deep networks
        self.apply(self._init_weights)

    def _init_weights(self, module):
        """Initialize weights with proper scaling for residual connections"""
        if isinstance(module, nn.Linear):
            std = 0.02
            if hasattr(module, 'NANOGPT_SCALE_INIT'):
                # Scale residual projections by 1/sqrt(2*n_layer) for stability
                std *= (2 * self.config.n_layer) ** -0.5
            torch.nn.init.normal_(module.weight, mean=0.0, std=std)
            if module.bias is not None:
                torch.nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)

    def forward(self, idx, targets=None):
        B, T = idx.size()
        assert T <= self.config.block_size, f"Cannot forward sequence of length {T}, block size is only {self.config.block_size}"
        
        # forward the token and position embeddings
        pos = torch.arange(0, T, dtype=torch.long, device=idx.device)
        pos_emb = self.transformer.wpe(pos)  # position embeddings of shape (T, n_embd)
        tok_emb = self.transformer.wte(idx)  # token embeddings of shape (B, T, n_embd)
        x = tok_emb + pos_emb
        
        # forward the blocks of the transformer
        for block in self.transformer.h:
            x = block(x)
        
        # forward the final layernorm and the classifier
        x = self.transformer.ln_f(x)
        logits = self.lm_head(x)  # (B, T, vocab_size)
        
        # compute loss if targets provided
        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), targets.view(-1))
        return logits, loss

    def generate(self, idx, max_new_tokens, temperature=1.0, top_k=None):
        """
        Generate new tokens autoregressively
        idx: (B, T) array of indices in the current context
        max_new_tokens: number of tokens to generate
        temperature: controls randomness (higher = more random)
        top_k: if set, only sample from top k most likely tokens
        """
        for _ in range(max_new_tokens):
            # crop context if needed
            idx_cond = idx if idx.size(1) <= self.config.block_size else idx[:, -self.config.block_size:]
            # forward the model
            logits, _ = self(idx_cond)
            # pluck the logits at the final step and scale by temperature
            logits = logits[:, -1, :] / temperature
            # optionally crop probabilities to only the top k options
            if top_k is not None:
                v, _ = torch.topk(logits, min(top_k, logits.size(-1)))
                logits[logits < v[:, [-1]]] = -float('Inf')
            # apply softmax to get probabilities
            probs = F.softmax(logits, dim=-1)
            # sample from the distribution
            idx_next = torch.multinomial(probs, num_samples=1)
            # append sampled index to the running sequence
            idx = torch.cat((idx, idx_next), dim=1)
        return idx


class DataLoaderLite:
    """Simple data loader for character-level language modeling"""
    def __init__(self, B, T, data_path='input.txt'):
        self.B = B
        self.T = T

        # load tokens from disk and store them in memory
        with open(data_path, 'r') as f:
            text = f.read()
        enc = tiktoken.get_encoding('gpt2')
        tokens = enc.encode(text)
        self.tokens = torch.tensor(tokens)
        print(f'Loaded {len(self.tokens)} tokens')
        print(f'1 epoch = {len(self.tokens) // (B * T)} batches')

        # initialize state
        self.current_position = 0
    
    def next_batch(self):
        """Get next batch of data"""
        B, T = self.B, self.T
        buf = self.tokens[self.current_position: self.current_position + B * T + 1]
        x = (buf[:-1]).view(B, T)  # inputs
        y = (buf[1:]).view(B, T)   # targets (shifted by 1)
        
        # advance the position in the tensor
        self.current_position += B * T
        
        # if loading the next batch would be out of bounds, reset (loop dataset)
        if self.current_position + (B * T + 1) > len(self.tokens):
            self.current_position = 0
        return x, y


def generate_samples(model, device, enc, num_samples=5, max_length=100, temperature=0.8, top_k=50):
    """Generate sample text from the model"""
    model.eval()
    samples = []
    
    # Different prompts for variety
    prompts = [
        "First Citizen:\n",
        "ROMEO:\n",
        "To be or not to be",
        "Friends, Romans, countrymen,",
        "What light through yonder"
    ]
    
    for i in range(num_samples):
        prompt = prompts[i % len(prompts)]
        tokens = enc.encode(prompt)
        tokens = torch.tensor(tokens, dtype=torch.long, device=device).unsqueeze(0)
        
        with torch.no_grad():
            generated = model.generate(tokens, max_new_tokens=max_length, temperature=temperature, top_k=top_k)
            generated_text = enc.decode(generated[0].tolist())
            samples.append(generated_text)
    
    model.train()
    return samples


def train():
    """Main training function"""
    # Set device
    device = 'cpu'
    if torch.cuda.is_available():
        device = 'cuda'
    elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        device = "mps"
    print(f"Using device: {device}")

    # Set random seed for reproducibility
    torch.manual_seed(1337)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(1337)

    # Hyperparameters
    # Old: B = 4, T = 32, lr = 3e-4, steps = 50
    # New: increased batch size and sequence length for better convergence
    batch_size = 16  # increased from 4
    sequence_length = 128  # increased from 32
    learning_rate = 6e-4  # slightly increased
    max_steps = 20000  # increased from 5000 to 20000 for even better convergence
    eval_interval = 100  # evaluate every N steps
    save_interval = 500  # save checkpoint every N steps
    log_interval = 10  # log every N steps
    warmup_steps = 100  # learning rate warmup

    # Initialize model
    config = GPTConfig()
    model = GPT(config)
    model.to(device)
    
    # Count parameters
    n_params = sum(p.numel() for p in model.parameters())
    print(f"Model parameters: {n_params/1e6:.2f}M")

    # Initialize data loader
    train_loader = DataLoaderLite(B=batch_size, T=sequence_length)

    # Initialize optimizer with weight decay
    # Old: optimizer = torch.optim.AdamW(model.parameters(), lr = 3e-4)
    # New: added weight decay for regularization
    optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate, weight_decay=0.1, betas=(0.9, 0.95))

    # Initialize encoder for text generation
    enc = tiktoken.get_encoding('gpt2')

    # Training loop
    print(f"\nStarting training for {max_steps} steps...")
    print(f"Batch size: {batch_size}, Sequence length: {sequence_length}")
    print(f"Learning rate: {learning_rate}\n")

    training_log = []
    start_time = time.time()
    
    for step in range(max_steps):
        # Learning rate warmup
        if step < warmup_steps:
            lr = learning_rate * (step + 1) / warmup_steps
            for param_group in optimizer.param_groups:
                param_group['lr'] = lr

        # Get batch
        x, y = train_loader.next_batch()
        x, y = x.to(device), y.to(device)

        # Forward pass
        optimizer.zero_grad()
        logits, loss = model(x, y)
        
        # Backward pass
        loss.backward()
        
        # Gradient clipping for stability
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        
        optimizer.step()

        # Logging
        if step % log_interval == 0 or step == max_steps - 1:
            elapsed = time.time() - start_time
            current_lr = optimizer.param_groups[0]['lr']
            print(f'Step {step:4d}/{max_steps} | Loss: {loss.item():.6f} | LR: {current_lr:.6f} | Time: {elapsed:.2f}s')
            
            training_log.append({
                'step': step,
                'loss': loss.item(),
                'lr': current_lr,
                'time': elapsed
            })

        # Generate samples periodically
        if step % eval_interval == 0 or step == max_steps - 1:
            print(f"\n{'='*80}")
            print(f"Generating samples at step {step}:")
            print(f"{'='*80}")
            samples = generate_samples(model, device, enc, num_samples=3, max_length=80)
            for i, sample in enumerate(samples):
                print(f"\nSample {i+1}:")
                print(sample)
            print(f"{'='*80}\n")

        # Save checkpoint periodically
        if step % save_interval == 0 and step > 0:
            checkpoint = {
                'step': step,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'loss': loss.item(),
                'config': config,
            }
            checkpoint_path = f'checkpoints/model_step_{step}.pt'
            torch.save(checkpoint, checkpoint_path)
            print(f"Saved checkpoint to {checkpoint_path}")

    # Save final model
    final_checkpoint = {
        'step': max_steps,
        'model_state_dict': model.state_dict(),
        'optimizer_state_dict': optimizer.state_dict(),
        'loss': loss.item(),
        'config': config,
    }
    torch.save(final_checkpoint, 'checkpoints/model_final.pt')
    print(f"\nSaved final model to checkpoints/model_final.pt")

    # Save training log
    with open('logs/training_log.json', 'w') as f:
        json.dump(training_log, f, indent=2)
    print(f"Saved training log to logs/training_log.json")

    # Final evaluation
    print(f"\n{'='*80}")
    print("TRAINING COMPLETE!")
    print(f"{'='*80}")
    print(f"Final Loss: {loss.item():.6f}")
    print(f"Total training time: {time.time() - start_time:.2f}s")
    print(f"\nGenerating final samples:")
    print(f"{'='*80}\n")
    
    final_samples = generate_samples(model, device, enc, num_samples=5, max_length=150)
    
    with open('logs/final_samples.txt', 'w') as f:
        for i, sample in enumerate(final_samples):
            print(f"\nSample {i+1}:")
            print(sample)
            f.write(f"\n{'='*80}\n")
            f.write(f"Sample {i+1}:\n")
            f.write(f"{'='*80}\n")
            f.write(sample + "\n")
    
    print(f"\n{'='*80}")
    print(f"Saved final samples to logs/final_samples.txt")
    
    return model, training_log


if __name__ == "__main__":
    model, training_log = train()

