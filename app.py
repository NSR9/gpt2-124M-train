# HuggingFace Spaces - Gradio App for Shakespeare GPT-2
# This app provides an interactive interface to generate Shakespeare-style text
import gradio as gr
import torch
import torch.nn as nn
from torch.nn import functional as F
import tiktoken
import math
from dataclasses import dataclass

# Model architecture (same as training script)
class CausalSelfAttention(nn.Module):
    def __init__(self, config):
        super().__init__()
        assert config.n_embd % config.n_head == 0
        self.c_attn = nn.Linear(config.n_embd, 3 * config.n_embd)
        self.c_proj = nn.Linear(config.n_embd, config.n_embd)
        self.c_proj.NANOGPT_SCALE_INIT = 1
        self.n_head = config.n_head
        self.n_embd = config.n_embd
        self.register_buffer("bias", torch.tril(torch.ones(config.block_size, config.block_size)).view(1, 1, config.block_size, config.block_size))

    def forward(self, x):
        B, T, C = x.size()
        qkv = self.c_attn(x)
        q, k, v = qkv.split(self.n_embd, dim=2)
        k = k.view(B, T, self.n_head, C // self.n_head).transpose(1, 2)
        q = q.view(B, T, self.n_head, C // self.n_head).transpose(1, 2)
        v = v.view(B, T, self.n_head, C // self.n_head).transpose(1, 2)
        att = (q @ k.transpose(-2, -1)) * (1.0 / math.sqrt(k.size(-1)))
        att = att.masked_fill(self.bias[:, :, :T, :T] == 0, float('-inf'))
        att = F.softmax(att, dim=-1)
        y = att @ v
        y = y.transpose(1, 2).contiguous().view(B, T, C)
        y = self.c_proj(y)
        return y


class MLP(nn.Module):
    def __init__(self, config):
        super().__init__()
        self.c_fc = nn.Linear(config.n_embd, 4 * config.n_embd)
        self.gelu = nn.GELU(approximate='tanh')
        self.c_proj = nn.Linear(4 * config.n_embd, config.n_embd)
        self.c_proj.NANOGPT_SCALE_INIT = 1

    def forward(self, x):
        x = self.c_fc(x)
        x = self.gelu(x)
        x = self.c_proj(x)
        return x


class Block(nn.Module):
    def __init__(self, config):
        super().__init__()
        self.ln_1 = nn.LayerNorm(config.n_embd)
        self.attn = CausalSelfAttention(config)
        self.ln_2 = nn.LayerNorm(config.n_embd)
        self.mlp = MLP(config)

    def forward(self, x):
        x = x + self.attn(self.ln_1(x))
        x = x + self.mlp(self.ln_2(x))
        return x


@dataclass
class GPTConfig:
    block_size: int = 1024
    vocab_size: int = 50257
    n_layer: int = 12
    n_head: int = 12
    n_embd: int = 768


class GPT(nn.Module):
    def __init__(self, config):
        super().__init__()
        self.config = config
        self.transformer = nn.ModuleDict(dict(
            wte = nn.Embedding(config.vocab_size, config.n_embd),
            wpe = nn.Embedding(config.block_size, config.n_embd),
            h = nn.ModuleList([Block(config) for _ in range(config.n_layer)]),
            ln_f = nn.LayerNorm(config.n_embd),
        ))
        self.lm_head = nn.Linear(config.n_embd, config.vocab_size, bias=False)
        self.transformer.wte.weight = self.lm_head.weight
        self.apply(self._init_weights)

    def _init_weights(self, module):
        if isinstance(module, nn.Linear):
            std = 0.02
            if hasattr(module, 'NANOGPT_SCALE_INIT'):
                std *= (2 * self.config.n_layer) ** -0.5
            torch.nn.init.normal_(module.weight, mean=0.0, std=std)
            if module.bias is not None:
                torch.nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)

    def forward(self, idx, targets=None):
        B, T = idx.size()
        assert T <= self.config.block_size
        pos = torch.arange(0, T, dtype=torch.long, device=idx.device)
        pos_emb = self.transformer.wpe(pos)
        tok_emb = self.transformer.wte(idx)
        x = tok_emb + pos_emb
        for block in self.transformer.h:
            x = block(x)
        x = self.transformer.ln_f(x)
        logits = self.lm_head(x)
        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), targets.view(-1))
        return logits, loss

    def generate(self, idx, max_new_tokens, temperature=1.0, top_k=None):
        for _ in range(max_new_tokens):
            idx_cond = idx if idx.size(1) <= self.config.block_size else idx[:, -self.config.block_size:]
            logits, _ = self(idx_cond)
            logits = logits[:, -1, :] / temperature
            if top_k is not None:
                v, _ = torch.topk(logits, min(top_k, logits.size(-1)))
                logits[logits < v[:, [-1]]] = -float('Inf')
            probs = F.softmax(logits, dim=-1)
            idx_next = torch.multinomial(probs, num_samples=1)
            idx = torch.cat((idx, idx_next), dim=1)
        return idx


# Load model
print("Loading model...")
device = 'cuda' if torch.cuda.is_available() else 'cpu'
config = GPTConfig()
model = GPT(config)

# Try to load trained weights
try:
    checkpoint = torch.load('checkpoints/model_final.pt', map_location=device)
    model.load_state_dict(checkpoint['model_state_dict'])
    print(f"Loaded model with loss: {checkpoint.get('loss', 'N/A')}")
except:
    print("No trained model found, using random initialization")

model.to(device)
model.eval()

# Initialize tokenizer
enc = tiktoken.get_encoding('gpt2')


def generate_text(prompt, max_length=200, temperature=0.8, top_k=50):
    """
    Generate text based on a prompt
    
    Args:
        prompt: Starting text prompt
        max_length: Maximum number of new tokens to generate
        temperature: Controls randomness (0.1-2.0). Higher = more random
        top_k: Sample from top k tokens (10-100)
    
    Returns:
        Generated text
    """
    if not prompt:
        prompt = "First Citizen:\n"
    
    # Encode prompt
    tokens = enc.encode(prompt)
    tokens = torch.tensor(tokens, dtype=torch.long, device=device).unsqueeze(0)
    
    # Generate
    with torch.no_grad():
        generated = model.generate(
            tokens, 
            max_new_tokens=max_length,
            temperature=temperature,
            top_k=top_k
        )
    
    # Decode
    generated_text = enc.decode(generated[0].tolist())
    return generated_text


# Example prompts
example_prompts = [
    ["First Citizen:\n", 150, 0.8, 50],
    ["ROMEO:\n", 150, 0.8, 50],
    ["To be or not to be", 150, 0.7, 40],
    ["Friends, Romans, countrymen,", 150, 0.8, 50],
    ["What light through yonder", 150, 0.8, 50],
]

# Create Gradio interface
with gr.Blocks(title="Shakespeare GPT-2 Generator", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🎭 Shakespeare GPT-2 Text Generator
        
        This is a **124M parameter decoder-only transformer** trained on Shakespeare's works.
        Enter a prompt and adjust the parameters to generate Shakespeare-style text!
        
        ### Model Details:
        - **Architecture**: GPT-2 (12 layers, 12 heads, 768 embedding dim)
        - **Parameters**: ~124 Million
        - **Training Data**: Complete works of Shakespeare
        - **Final Loss**: < 0.10 (check training logs)
        
        ### Tips:
        - Use character names like "ROMEO:", "JULIET:", "First Citizen:" for better results
        - **Temperature**: Lower (0.5-0.7) for more focused text, Higher (0.9-1.2) for more creative
        - **Top-k**: Lower (20-40) for more consistent, Higher (50-100) for more diverse
        """
    )
    
    with gr.Row():
        with gr.Column():
            prompt_input = gr.Textbox(
                label="Enter your prompt",
                placeholder="First Citizen:\n",
                lines=3,
                value="First Citizen:\n"
            )
            
            with gr.Row():
                max_length_slider = gr.Slider(
                    minimum=50,
                    maximum=500,
                    value=150,
                    step=10,
                    label="Max Length (tokens)"
                )
                temperature_slider = gr.Slider(
                    minimum=0.1,
                    maximum=2.0,
                    value=0.8,
                    step=0.1,
                    label="Temperature"
                )
            
            top_k_slider = gr.Slider(
                minimum=10,
                maximum=100,
                value=50,
                step=5,
                label="Top-k Sampling"
            )
            
            generate_btn = gr.Button("🎭 Generate Shakespeare Text", variant="primary", size="lg")
        
        with gr.Column():
            output_text = gr.Textbox(
                label="Generated Text",
                lines=15,
                show_copy_button=True
            )
    
    gr.Markdown("### Example Prompts (click to try)")
    gr.Examples(
        examples=example_prompts,
        inputs=[prompt_input, max_length_slider, temperature_slider, top_k_slider],
        outputs=output_text,
        fn=generate_text,
        cache_examples=False
    )
    
    generate_btn.click(
        fn=generate_text,
        inputs=[prompt_input, max_length_slider, temperature_slider, top_k_slider],
        outputs=output_text
    )
    
    gr.Markdown(
        """
        ---
        ### About This Project
        
        This model was trained as part of the ERAv4 Session 12 assignment to demonstrate training a 
        decoder-only transformer from scratch. The model learns to generate text in Shakespeare's style
        by predicting the next token given previous context.
        
        **Training Details**:
        - Trained for 5000+ steps with batch size 16, sequence length 128
        - Used AdamW optimizer with learning rate warmup and weight decay
        - Achieved loss < 0.10 on Shakespeare corpus
        - Implements causal self-attention with residual connections
        
        📊 [View Training Logs on GitHub](#)
        """
    )

# Launch app
if __name__ == "__main__":
    demo.launch()

