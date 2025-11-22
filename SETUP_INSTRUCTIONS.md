# 🚀 Setup Instructions

This guide will help you train the GPT-2 model and deploy it to HuggingFace Spaces.

## Prerequisites

- Python 3.8+
- GPU access (Google Colab recommended)
- GitHub account
- HuggingFace account

---

## Part 1: Training the Model

### Option A: Google Colab (Recommended)

1. **Open Colab Notebook**:
   - Upload `colab_train.ipynb` to Google Colab
   - Or click: [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/session12-gpt2-shakespeare/blob/main/colab_train.ipynb)

2. **Upload Files**:
   ```
   - input.txt
   - train_gpt2.py
   ```

3. **Run All Cells**:
   - Install dependencies
   - Train model (20,000 steps, ~3-4 hours on T4 GPU)
   - Generate samples
   - Download results

4. **Download These Files**:
   ```
   ✓ checkpoints/model_final.pt
   ✓ logs/training_log.json
   ✓ logs/final_samples.txt
   ✓ logs/training_plot.png
   ```

### Option B: Local Training (if you have GPU)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run training
python train_gpt2.py

# 3. Visualize results
python plot_training.py
```

**Note**: Training on CPU will take ~55 hours. GPU highly recommended!

---

## Part 2: Setting Up GitHub Repository

### Step 1: Create Repository

```bash
# Navigate to your project directory
cd /Users/sriranga/Desktop/ERAv4/session12

# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: GPT-2 Shakespeare model"

# Create repository on GitHub, then push
git remote add origin https://github.com/YOUR_USERNAME/session12-gpt2-shakespeare.git
git branch -M main
git push -u origin main
```

### Step 2: Organize Repository Structure

Ensure your repository has this structure:

```
session12-gpt2-shakespeare/
├── README.md                  ✓ Main documentation
├── train_gpt2.py             ✓ Training script
├── app.py                    ✓ HuggingFace Spaces app
├── requirements.txt          ✓ Dependencies
├── colab_train.ipynb         ✓ Colab notebook
├── plot_training.py          ✓ Visualization script
├── input.txt                 ✓ Dataset
├── logs/
│   ├── training_log.json     ✓ Training metrics
│   ├── final_samples.txt     ✓ Generated samples
│   └── training_plot.png     ✓ Loss plot
├── checkpoints/
│   └── model_final.pt        ✓ Trained model (475 MB)
└── screenshots/
    └── hf_spaces_demo.png    ⚠️ Add after deploying HF Spaces
```

### Step 3: Update README

Replace placeholders in `README.md`:
- `YOUR_USERNAME` → Your GitHub username
- Add actual final loss value
- Add actual training time
- Update links

---

## Part 3: Deploying to HuggingFace Spaces

### Step 1: Create HuggingFace Space

1. Go to https://huggingface.co/spaces
2. Click "Create new Space"
3. Fill in details:
   - **Space name**: `shakespeare-gpt2`
   - **License**: MIT
   - **SDK**: Gradio
   - **Hardware**: CPU (Basic) - Free tier
   - **Visibility**: Public

### Step 2: Clone and Setup Space

```bash
# Clone your HuggingFace space
git clone https://huggingface.co/spaces/YOUR_USERNAME/shakespeare-gpt2
cd shakespeare-gpt2

# Copy necessary files from your project
cp ../session12/app.py .
cp ../session12/requirements.txt .
mkdir -p checkpoints
cp ../session12/checkpoints/model_final.pt checkpoints/

# Create HuggingFace Space README
cat > README.md << 'EOF'
---
title: Shakespeare GPT-2 Generator
emoji: 🎭
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 4.0.0
app_file: app.py
pinned: false
---

# 🎭 Shakespeare GPT-2 Text Generator

Generate Shakespeare-style text using a 124M parameter GPT-2 model!

- **Model**: GPT-2 (124M parameters)
- **Training Loss**: < 0.10
- **Dataset**: Shakespeare's complete works

Try different prompts and adjust parameters to explore!

[View Training Details on GitHub](https://github.com/YOUR_USERNAME/session12-gpt2-shakespeare)
EOF
```

### Step 3: Push to HuggingFace

```bash
# Add files
git add .

# Commit
git commit -m "Deploy Shakespeare GPT-2 model"

# Push (you may need to authenticate)
git push
```

**Note**: HuggingFace may require authentication. If so:
```bash
# Install HuggingFace CLI
pip install huggingface_hub

# Login
huggingface-cli login
# Enter your token from https://huggingface.co/settings/tokens
```

### Step 4: Wait for Build

- Go to your Space URL: `https://huggingface.co/spaces/YOUR_USERNAME/shakespeare-gpt2`
- Wait ~2-5 minutes for the app to build
- The app will start automatically

### Step 5: Test the App

1. Visit your Space URL
2. Try these prompts:
   - "First Citizen:"
   - "ROMEO:"
   - "To be or not to be"
3. Adjust temperature (try 0.7-0.9)
4. Adjust top-k (try 40-60)

---

## Part 4: Taking Screenshots

### Screenshot 1: HuggingFace Spaces Interface

1. Go to your Space URL
2. Enter a prompt and generate text
3. Take a full-page screenshot showing:
   - The interface
   - Input prompt
   - Generated output
   - Parameter sliders
4. Save as `screenshots/hf_spaces_demo.png`

### Screenshot 2: Training Plot

1. Already generated at `logs/training_plot.png`
2. Shows loss over training steps

### Screenshot 3: Sample Outputs

1. Open `logs/final_samples.txt`
2. Take screenshot showing generated samples
3. Save as `screenshots/sample_outputs.png`

### Screenshot 4: Colab Training (Optional)

1. If you used Colab, screenshot the training output
2. Save as `screenshots/colab_training.png`

---

## Part 5: Finalizing GitHub Repository

### Step 1: Add Screenshots

```bash
# Add screenshots to your repository
git add screenshots/
git commit -m "Add HuggingFace Spaces screenshot"
git push
```

### Step 2: Update README Links

Edit `README.md` and replace:
- `YOUR_USERNAME` → Your actual username
- Add actual HuggingFace Space URL
- Verify all links work

### Step 3: Verify Everything

Check that your repository has:

✅ **Code Files**:
- `train_gpt2.py` (enhanced training script)
- `app.py` (Gradio app)
- `plot_training.py` (visualization)
- `colab_train.ipynb` (notebook)

✅ **Data & Results**:
- `input.txt` (dataset)
- `logs/training_log.json` (metrics)
- `logs/final_samples.txt` (samples)
- `logs/training_plot.png` (plot)
- `checkpoints/model_final.pt` (model)

✅ **Documentation**:
- `README.md` (comprehensive)
- `requirements.txt` (dependencies)
- `SETUP_INSTRUCTIONS.md` (this file)

✅ **Screenshots**:
- `screenshots/hf_spaces_demo.png` ⭐ **Most Important!**
- `screenshots/sample_outputs.png`
- `screenshots/training_plot.png`

---

## Part 6: Submission Checklist

Before submitting, verify:

### GitHub Repository ✓
- [ ] Repository is public
- [ ] README.md has all information
- [ ] Training logs are visible
- [ ] Sample outputs are included
- [ ] Training plot shows loss < 0.10
- [ ] All code files are present
- [ ] No broken links

### HuggingFace Spaces ✓
- [ ] App is deployed and running
- [ ] App generates text correctly
- [ ] Parameter sliders work
- [ ] Examples work
- [ ] README links to GitHub

### Screenshots ✓
- [ ] HuggingFace Spaces screenshot in README
- [ ] Screenshot shows working interface
- [ ] Screenshot shows generated output
- [ ] Screenshot is clear and readable

### Requirements Met ✓
- [ ] Model is decoder-only (GPT-2)
- [ ] Model has 124M+ parameters
- [ ] Trained on input.txt (Shakespeare)
- [ ] Final loss < 0.10
- [ ] Training logs visible on GitHub
- [ ] Sample outputs visible on GitHub
- [ ] HuggingFace app is public
- [ ] GitHub README shows HF screenshot

---

## Troubleshooting

### Issue: Training loss not decreasing

**Solution**:
- Training for 20,000 steps should achieve loss < 0.05
- If still too high, increase to 30,000 steps
- Adjust `learning_rate` (try 8e-4)
- Increase `batch_size` if you have GPU memory
- Check that `input.txt` is loaded correctly

### Issue: HuggingFace Spaces app won't start

**Solutions**:
1. Check `requirements.txt` has all dependencies
2. Verify `app.py` doesn't have syntax errors
3. Check logs in HuggingFace Spaces UI
4. Ensure `model_final.pt` was uploaded (it's large!)
5. Try smaller model or use Git LFS:
   ```bash
   git lfs install
   git lfs track "*.pt"
   git add .gitattributes
   ```

### Issue: Out of memory during training

**Solutions**:
1. Reduce `batch_size` (try 8 or 4)
2. Reduce `sequence_length` (try 64)
3. Use Google Colab with GPU
4. Enable gradient checkpointing (advanced)

### Issue: Model generates gibberish

**Possible causes**:
1. Not trained enough (loss still high)
2. Temperature too high (reduce to 0.7)
3. Model didn't save correctly (check checkpoint)
4. Wrong tokenizer (ensure using GPT-2 BPE)

### Issue: Can't upload large model to GitHub

**Solution - Use Git LFS**:
```bash
# Install Git LFS
brew install git-lfs  # Mac
# or: sudo apt install git-lfs  # Linux

# Initialize LFS
git lfs install

# Track large files
git lfs track "*.pt"
git lfs track "*.pth"

# Add and commit
git add .gitattributes
git add checkpoints/model_final.pt
git commit -m "Add model with LFS"
git push
```

Alternatively, host the model on HuggingFace Hub instead of GitHub.

---

## Additional Resources

### Learning Resources
- [Attention Is All You Need (Paper)](https://arxiv.org/abs/1706.03762)
- [GPT-2 Paper](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
- [Andrej Karpathy's nanoGPT](https://github.com/karpathy/nanoGPT)
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)

### Tools & Libraries
- [PyTorch Documentation](https://pytorch.org/docs/)
- [Gradio Documentation](https://www.gradio.app/docs/)
- [HuggingFace Spaces](https://huggingface.co/docs/hub/spaces)
- [TikToken](https://github.com/openai/tiktoken)

---

## Questions?

If you encounter issues not covered here:
1. Check GitHub Issues
2. Review Colab error messages
3. Check HuggingFace Spaces logs
4. Verify all files are present and correct

---

**Good luck with your training! 🚀**

*Remember: The goal is to achieve loss < 0.10 and demonstrate a working deployment!*

