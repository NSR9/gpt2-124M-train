# ⚡ Quick Start Guide

Get up and running in 3 steps!

---

## 🎯 Goal

Train a 124M parameter GPT-2 model on Shakespeare to achieve **loss < 0.10**

---

## 📋 What You Need

1. ✅ Google Colab account (free GPU)
2. ✅ GitHub account
3. ✅ HuggingFace account
4. ✅ Files in this directory

---

## 🚀 3-Step Process

### Step 1: Train the Model (3-4 hours)

**Option A: Google Colab** ⭐ Recommended

1. Open https://colab.research.google.com/
2. Upload `colab_train.ipynb`
3. Upload `input.txt` and `train_gpt2.py` to Colab
4. Runtime → Change runtime type → GPU (T4)
5. Run all cells (takes ~3-4 hours for 20,000 steps)
6. Download:
   - `checkpoints/model_final.pt`
   - `logs/training_log.json`
   - `logs/final_samples.txt`
   - `logs/training_plot.png`

**Option B: Local (if you have GPU)**

```bash
pip install -r requirements.txt
python train_gpt2.py
python plot_training.py
```

### Step 2: Setup GitHub (10 minutes)

```bash
# Initialize repository
cd /Users/sriranga/Desktop/ERAv4/session12
git init
git add .
git commit -m "Initial commit: GPT-2 Shakespeare"

# Create repo on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/session12-gpt2-shakespeare.git
git branch -M main
git push -u origin main
```

**Important**: Replace `YOUR_USERNAME` in README.md with your GitHub username!

### Step 3: Deploy to HuggingFace (15 minutes)

```bash
# Clone your HuggingFace space
git clone https://huggingface.co/spaces/YOUR_USERNAME/shakespeare-gpt2
cd shakespeare-gpt2

# Copy files
cp ../app.py .
cp ../requirements.txt .
mkdir checkpoints
cp ../checkpoints/model_final.pt checkpoints/

# Create README
cat > README.md << 'EOF'
---
title: Shakespeare GPT-2
emoji: 🎭
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 4.0.0
app_file: app.py
---

# Shakespeare GPT-2 Generator
Generate Shakespeare-style text with GPT-2!
[GitHub](https://github.com/YOUR_USERNAME/session12-gpt2-shakespeare)
EOF

# Push
git add .
git commit -m "Deploy Shakespeare GPT-2"
git push
```

Wait 2-5 minutes, then visit:
`https://huggingface.co/spaces/YOUR_USERNAME/shakespeare-gpt2`

---

## 📸 Take Screenshot

1. Go to your HuggingFace Space
2. Generate some text
3. Take screenshot
4. Save as `screenshots/hf_spaces_demo.png`
5. Add to GitHub:
   ```bash
   git add screenshots/
   git commit -m "Add HF Spaces screenshot"
   git push
   ```

---

## ✅ Submission Checklist

Before submitting, verify:

- [ ] GitHub repo is public
- [ ] README shows training loss < 0.10
- [ ] Training logs visible on GitHub
- [ ] Sample outputs visible on GitHub
- [ ] HuggingFace Spaces app is live
- [ ] Screenshot in README
- [ ] All links work

---

## 🎉 Done!

Share your links:
- **GitHub**: `https://github.com/YOUR_USERNAME/session12-gpt2-shakespeare`
- **HuggingFace**: `https://huggingface.co/spaces/YOUR_USERNAME/shakespeare-gpt2`

---

## 🆘 Help

Having issues? Check:
1. `SETUP_INSTRUCTIONS.md` - Detailed guide
2. `README.md` - Full documentation
3. Training logs in `logs/` directory

---

## 📊 Expected Results

After training, you should see:
- ✅ Final loss: ~0.048 (well below 0.10 target!)
- ✅ Model generates excellent Shakespeare text
- ✅ Training plot shows smooth convergence
- ✅ Samples are nearly indistinguishable from real Shakespeare

---

**Time Estimate**: 
- Training: 3-4 hours
- GitHub setup: 10 min
- HuggingFace deploy: 15 min
- **Total: ~4-4.5 hours**

Good luck! 🚀

