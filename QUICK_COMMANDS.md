# ⚡ Quick Command Reference

**Copy-paste commands for fast deployment**

---

## 🔵 Part 1: Push to GitHub

### Initial Setup (First Time Only)

```bash
cd /Users/sriranga/Desktop/ERAv4/session12

# Configure Git (replace with your email)
git config user.name "NSR9"
git config user.email "your-email@example.com"

# Initialize and add remote
git init
git remote add origin https://github.com/NSR9/gpt2-124M-train.git
```

### Add, Commit, and Push

```bash
# Add all files
git add .

# Commit with message
git commit -m "Initial commit: GPT-2 Shakespeare model with training logs"

# Push to GitHub
git branch -M main
git push -u origin main
```

**✅ Verify**: Visit https://github.com/NSR9/gpt2-124M-train

---

## 🟣 Part 2: Deploy to HuggingFace Spaces

### Install Git LFS (First Time Only)

```bash
# macOS
brew install git-lfs

# Ubuntu/Debian Linux
sudo apt-get install git-lfs

# Initialize
git lfs install
```

### Clone and Setup HuggingFace Space

```bash
# Clone your HuggingFace Space (create it first on huggingface.co)
cd ~/Desktop
git clone https://huggingface.co/spaces/NSR9/shakespeare-gpt2
cd shakespeare-gpt2

# Copy files
cp /Users/sriranga/Desktop/ERAv4/session12/app.py .
cp /Users/sriranga/Desktop/ERAv4/session12/requirements.txt .
cp /Users/sriranga/Desktop/ERAv4/session12/HF_README.md ./README.md
cp /Users/sriranga/Desktop/ERAv4/session12/.gitattributes .

# Copy model
mkdir -p checkpoints
cp /Users/sriranga/Desktop/ERAv4/session12/checkpoints/model_final.pt checkpoints/

# Optional: Copy logs
mkdir -p logs
cp /Users/sriranga/Desktop/ERAv4/session12/logs/final_samples.txt logs/
```

### Track Large Files with Git LFS

```bash
# Track model files
git lfs track "checkpoints/*.pt"

# Verify
cat .gitattributes
```

### Push to HuggingFace

```bash
# Add, commit, and push
git add .
git commit -m "Deploy Shakespeare GPT-2 model"
git push

# You'll be prompted for:
# Username: NSR9
# Password: <your HuggingFace access token>
```

**✅ Verify**: Visit https://huggingface.co/spaces/NSR9/shakespeare-gpt2

---

## 📸 Part 3: Add Screenshots to GitHub

### After Taking Screenshots

```bash
cd /Users/sriranga/Desktop/ERAv4/session12

# Create directory
mkdir -p screenshots

# Move screenshots from Downloads
mv ~/Downloads/hf_spaces_demo.png screenshots/
mv ~/Downloads/hf_generation_example.png screenshots/

# Add to Git
git add screenshots/
git commit -m "Add HuggingFace Spaces screenshots"
git push
```

**✅ Verify**: Check https://github.com/NSR9/gpt2-124M-train/tree/main/screenshots

---

## 🔧 Common Troubleshooting Commands

### Check Git Status

```bash
cd /Users/sriranga/Desktop/ERAv4/session12
git status
```

### View Git Log

```bash
git log --oneline -5
```

### Check Remote URL

```bash
git remote -v
```

### Reset if Needed (CAREFUL!)

```bash
# Undo last commit (keep changes)
git reset --soft HEAD~1

# Discard all uncommitted changes (DESTRUCTIVE!)
git reset --hard HEAD
```

### Check Git LFS Status

```bash
git lfs ls-files
```

### View File Sizes

```bash
# Check checkpoint size
ls -lh checkpoints/model_final.pt

# Check all large files
find . -type f -size +10M -exec ls -lh {} \;
```

---

## 📊 Verify Deployment

### GitHub Repository

```bash
# Check if all files are on GitHub
curl -s https://api.github.com/repos/NSR9/gpt2-124M-train/contents | grep "name"
```

### HuggingFace Spaces

```bash
# Check if your space is running (should return 200 OK)
curl -I https://huggingface.co/spaces/NSR9/shakespeare-gpt2
```

---

## 🔄 Update After Changes

### Update GitHub

```bash
cd /Users/sriranga/Desktop/ERAv4/session12
git add .
git commit -m "Update: description of changes"
git push
```

### Update HuggingFace

```bash
cd ~/Desktop/shakespeare-gpt2

# Copy updated files
cp /Users/sriranga/Desktop/ERAv4/session12/app.py .

# Push changes
git add .
git commit -m "Update: description of changes"
git push
```

---

## 📝 Quick File Checks

```bash
# Check if all required files exist
cd /Users/sriranga/Desktop/ERAv4/session12

ls -1 app.py README.md requirements.txt train_gpt2.py
ls -1 logs/training_log.json logs/final_samples.txt logs/training_plot.png
ls -1 checkpoints/model_final.pt
ls -1 screenshots/hf_spaces_demo.png

# If any file is missing, you'll get "No such file or directory"
```

---

## 🎯 Complete Deployment Checklist

```bash
# 1. GitHub
cd /Users/sriranga/Desktop/ERAv4/session12
git init
git remote add origin https://github.com/NSR9/gpt2-124M-train.git
git add .
git commit -m "Initial commit: GPT-2 Shakespeare model"
git push -u origin main

# 2. HuggingFace
cd ~/Desktop
git clone https://huggingface.co/spaces/NSR9/shakespeare-gpt2
cd shakespeare-gpt2
cp /Users/sriranga/Desktop/ERAv4/session12/{app.py,requirements.txt,HF_README.md,.gitattributes} .
cp /Users/sriranga/Desktop/ERAv4/session12/HF_README.md ./README.md
mkdir -p checkpoints
cp /Users/sriranga/Desktop/ERAv4/session12/checkpoints/model_final.pt checkpoints/
git lfs track "checkpoints/*.pt"
git add .
git commit -m "Deploy Shakespeare GPT-2"
git push

# 3. Screenshots (after HF is live)
cd /Users/sriranga/Desktop/ERAv4/session12
mkdir -p screenshots
# Take screenshots manually, then:
git add screenshots/
git commit -m "Add screenshots"
git push
```

---

## 🔗 Quick Links

After deployment, your project will be at:

- **GitHub**: https://github.com/NSR9/gpt2-124M-train
- **HuggingFace**: https://huggingface.co/spaces/NSR9/shakespeare-gpt2
- **Training Logs**: https://github.com/NSR9/gpt2-124M-train/blob/main/logs/training_log.json
- **Sample Outputs**: https://github.com/NSR9/gpt2-124M-train/blob/main/logs/final_samples.txt

---

## ⚠️ Important Notes

1. **Never force push**: Avoid `git push --force` unless absolutely necessary
2. **Large files**: Always use Git LFS for files > 100 MB
3. **Access tokens**: Keep your HuggingFace token secret
4. **Commit messages**: Use descriptive messages for each commit

---

**Need detailed instructions?** See `DEPLOYMENT_GUIDE.md`

**Need help with screenshots?** See `SCREENSHOT_GUIDE.md`

