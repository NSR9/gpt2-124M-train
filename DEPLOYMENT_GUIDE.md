# 🚀 Deployment Guide - GitHub & HuggingFace Spaces

This guide will help you deploy your Shakespeare GPT-2 model to GitHub and HuggingFace Spaces.

---

## Part 1: Push to GitHub 📦

### Step 1: Initialize Git Repository (if not already done)

```bash
cd /Users/sriranga/Desktop/ERAv4/session12

# Initialize git
git init

# Add remote
git remote add origin https://github.com/NSR9/gpt2-124M-train.git
```

### Step 2: Configure Git (if first time)

```bash
git config user.name "NSR9"
git config user.email "your-email@example.com"
```

### Step 3: Add Files to Git

```bash
# Add all files
git add .

# Check what will be committed
git status

# Commit
git commit -m "Initial commit: GPT-2 Shakespeare model with training logs"
```

### Step 4: Push to GitHub

```bash
# Push to main branch
git push -u origin main

# If you get an error about branch names, try:
# git branch -M main
# git push -u origin main
```

### Step 5: Verify on GitHub

Visit: https://github.com/NSR9/gpt2-124M-train

You should see:
- ✅ All code files (`train_gpt2.py`, `app.py`, etc.)
- ✅ Training logs (`logs/training_log.json`, `logs/final_samples.txt`)
- ✅ Training plot (`logs/training_plot.png`)
- ✅ Model checkpoints (`checkpoints/model_final.pt`)
- ✅ Beautiful README with badges and documentation

---

## Part 2: Deploy to HuggingFace Spaces 🤗

### Step 1: Create HuggingFace Account

1. Go to https://huggingface.co/
2. Sign up or log in
3. Go to your profile settings and get your **Access Token** (write permission)

### Step 2: Create a New Space

1. Go to https://huggingface.co/spaces
2. Click **"Create new Space"**
3. Configure:
   - **Owner**: NSR9 (your username)
   - **Space name**: `shakespeare-gpt2`
   - **License**: MIT
   - **SDK**: Gradio
   - **Hardware**: CPU (Basic) - Free tier
   - **Visibility**: Public

4. Click **"Create Space"**

### Step 3: Clone Your HuggingFace Space

```bash
# Navigate to a temporary directory
cd ~/Desktop

# Install git-lfs (required for large files)
# On macOS:
brew install git-lfs

# On Ubuntu/Linux:
# sudo apt-get install git-lfs

# Initialize git-lfs
git lfs install

# Clone your space
git clone https://huggingface.co/spaces/NSR9/shakespeare-gpt2
cd shakespeare-gpt2
```

### Step 4: Copy Files from Your Project

```bash
# Copy essential files
cp /Users/sriranga/Desktop/ERAv4/session12/app.py .
cp /Users/sriranga/Desktop/ERAv4/session12/requirements.txt .
cp /Users/sriranga/Desktop/ERAv4/session12/HF_README.md ./README.md
cp /Users/sriranga/Desktop/ERAv4/session12/.gitattributes .

# Create checkpoints directory and copy model
mkdir -p checkpoints
cp /Users/sriranga/Desktop/ERAv4/session12/checkpoints/model_final.pt checkpoints/

# Optional: Copy sample logs for reference
mkdir -p logs
cp /Users/sriranga/Desktop/ERAv4/session12/logs/final_samples.txt logs/
```

### Step 5: Track Large Files with Git LFS

```bash
# Track the model file with Git LFS (it's ~475 MB)
git lfs track "checkpoints/*.pt"

# Verify .gitattributes was created
cat .gitattributes
```

### Step 6: Commit and Push to HuggingFace

```bash
# Add all files
git add .

# Commit
git commit -m "Deploy Shakespeare GPT-2 model"

# Push to HuggingFace (you'll be prompted for username and access token)
git push

# Username: NSR9
# Password: <your HuggingFace access token>
```

### Step 7: Wait for Build

1. Go to https://huggingface.co/spaces/NSR9/shakespeare-gpt2
2. Watch the build logs (usually takes 2-5 minutes)
3. Once built, your app will be live! 🎉

### Step 8: Test Your App

Visit: https://huggingface.co/spaces/NSR9/shakespeare-gpt2

Try these prompts:
- "First Citizen:"
- "ROMEO:"
- "To be or not to be"

---

## Part 3: Add HuggingFace Screenshot to GitHub 📸

### Step 1: Take Screenshots

1. **Open your HuggingFace Space**: https://huggingface.co/spaces/NSR9/shakespeare-gpt2

2. **Take Screenshot 1 - Full Interface**:
   - Make sure the interface shows:
     - The title "Shakespeare GPT-2 Text Generator"
     - Input prompt box
     - Parameter sliders
     - Generate button
   - Take a screenshot (Cmd+Shift+4 on Mac, Win+Shift+S on Windows)
   - Save as `hf_spaces_demo.png`

3. **Take Screenshot 2 - Generation Example**:
   - Enter a prompt like "ROMEO:"
   - Generate text
   - Take a screenshot showing the output
   - Save as `hf_generation_example.png`

4. **Optional - Take Screenshot 3 - Training Plot**:
   - Already exists: `/Users/sriranga/Desktop/ERAv4/session12/logs/training_plot.png`

### Step 2: Add Screenshots to GitHub

```bash
cd /Users/sriranga/Desktop/ERAv4/session12

# Create screenshots directory (if it doesn't exist)
mkdir -p screenshots

# Copy your screenshots here
# Move your downloaded screenshots to this folder
# mv ~/Downloads/hf_spaces_demo.png screenshots/
# mv ~/Downloads/hf_generation_example.png screenshots/

# Add to git
git add screenshots/
git commit -m "Add HuggingFace Spaces screenshots"
git push
```

### Step 3: Verify on GitHub

Visit: https://github.com/NSR9/gpt2-124M-train

Scroll down in README.md - you should see:
- ✅ Training plot image
- ✅ HuggingFace Spaces screenshot
- ✅ All badges and links working

---

## Part 4: Final Verification Checklist ✅

### GitHub Repository Checklist

- [ ] Repository is public and accessible
- [ ] README.md displays correctly with all sections
- [ ] Training logs visible: `logs/training_log.json`
- [ ] Sample outputs visible: `logs/final_samples.txt`
- [ ] Training plot visible: `logs/training_plot.png`
- [ ] All code files present: `train_gpt2.py`, `app.py`, etc.
- [ ] Screenshots folder exists with HuggingFace screenshot
- [ ] Badges at top of README work (Python, PyTorch, HF Spaces)

### HuggingFace Spaces Checklist

- [ ] Space is public and accessible
- [ ] App loads without errors
- [ ] Model generates text when prompted
- [ ] All sliders work (temperature, top-k, max length)
- [ ] Example prompts are clickable and work
- [ ] README displays properly on HF Spaces
- [ ] Link to GitHub repository works

### Links to Share

Your project is now live at these URLs:

📦 **GitHub Repository**: https://github.com/NSR9/gpt2-124M-train
🤗 **HuggingFace Spaces**: https://huggingface.co/spaces/NSR9/shakespeare-gpt2

📊 **Direct Links to Artifacts**:
- Training Logs: https://github.com/NSR9/gpt2-124M-train/blob/main/logs/training_log.json
- Sample Outputs: https://github.com/NSR9/gpt2-124M-train/blob/main/logs/final_samples.txt
- Training Plot: https://github.com/NSR9/gpt2-124M-train/blob/main/logs/training_plot.png

---

## Troubleshooting 🔧

### Issue: Model file too large for Git

**Solution**: Use Git LFS (Large File Storage)

```bash
# Install git-lfs
brew install git-lfs  # macOS
# sudo apt-get install git-lfs  # Linux

# Initialize
git lfs install

# Track large files
git lfs track "*.pt"
git add .gitattributes
git commit -m "Track model files with Git LFS"
```

### Issue: HuggingFace build fails

**Possible causes**:
1. **Missing dependencies** - Check `requirements.txt`
2. **Wrong file paths** - Make sure `app.py` references `checkpoints/model_final.pt`
3. **Python version** - HF uses Python 3.10+ by default

**Solution**: Check build logs on HuggingFace Spaces page

### Issue: App runs but model doesn't load

**Possible causes**:
1. Model file not uploaded correctly
2. Path mismatch in `app.py`

**Solution**: 
```python
# In app.py, check this line:
checkpoint = torch.load('checkpoints/model_final.pt', map_location=device)
```

### Issue: Images not showing in README

**Possible causes**:
1. Image path incorrect
2. Images not committed to git

**Solution**:
```bash
# Check if images exist
ls -la screenshots/
ls -la logs/training_plot.png

# If missing, add them
git add screenshots/ logs/
git commit -m "Add missing images"
git push
```

---

## Optional Enhancements 🎨

### 1. Add GitHub Actions for CI/CD

Create `.github/workflows/test.yml` for automated testing

### 2. Add More Examples

Update `app.py` with more example prompts

### 3. Add Model Card

Create a detailed model card on HuggingFace

### 4. Enable GPU on HuggingFace Spaces

Upgrade to GPU hardware for faster inference (requires HF Pro)

---

## Need Help? 🆘

- **GitHub Issues**: https://github.com/NSR9/gpt2-124M-train/issues
- **HuggingFace Discussions**: https://huggingface.co/spaces/NSR9/shakespeare-gpt2/discussions
- **Documentation**: Check README.md in the repository

---

**Congratulations! Your Shakespeare GPT-2 model is now deployed! 🎉**

Share your links:
- GitHub: https://github.com/NSR9/gpt2-124M-train
- HuggingFace: https://huggingface.co/spaces/NSR9/shakespeare-gpt2

