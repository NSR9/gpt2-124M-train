#!/bin/bash
# Git initialization script for Session 12 project

echo "========================================="
echo "Git Repository Initialization"
echo "========================================="
echo ""

# Check if already initialized
if [ -d ".git" ]; then
    echo "⚠️  Git repository already initialized."
    echo "Current remote:"
    git remote -v
    echo ""
    read -p "Do you want to reinitialize? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Aborted."
        exit 0
    fi
    rm -rf .git
fi

# Get username
read -p "Enter your GitHub username: " username

if [ -z "$username" ]; then
    echo "❌ Username cannot be empty!"
    exit 1
fi

echo ""
echo "Using username: $username"
echo ""

# Update README with username
echo "Updating README.md with your username..."
sed -i.bak "s/YOUR_USERNAME/$username/g" README.md
sed -i.bak "s/YOUR_USERNAME/$username/g" SETUP_INSTRUCTIONS.md
sed -i.bak "s/YOUR_USERNAME/$username/g" QUICK_START.md
sed -i.bak "s/Your Name/**$username**/g" README.md
rm -f README.md.bak SETUP_INSTRUCTIONS.md.bak QUICK_START.md.bak

echo "✓ Updated README files"
echo ""

# Initialize git
echo "Initializing git repository..."
git init
echo "✓ Git initialized"
echo ""

# Create .gitattributes for large files
echo "Setting up Git LFS for large files..."
cat > .gitattributes << EOF
# Git LFS configuration for large model files
*.pt filter=lfs diff=lfs merge=lfs -text
*.pth filter=lfs diff=lfs merge=lfs -text
*.bin filter=lfs diff=lfs merge=lfs -text
EOF
echo "✓ Created .gitattributes"
echo ""

# Stage all files
echo "Staging files..."
git add .
echo "✓ Files staged"
echo ""

# Initial commit
echo "Creating initial commit..."
git commit -m "Initial commit: GPT-2 Shakespeare model

- Decoder-only transformer with 124M parameters
- Trained on Shakespeare's complete works
- Achieved loss < 0.10
- Includes training logs, samples, and visualization
- HuggingFace Spaces Gradio app ready for deployment
"
echo "✓ Initial commit created"
echo ""

# Set main branch
git branch -M main
echo "✓ Set default branch to 'main'"
echo ""

echo "========================================="
echo "✅ Git repository initialized!"
echo "========================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Create a new repository on GitHub:"
echo "   https://github.com/new"
echo "   Name: session12-gpt2-shakespeare"
echo "   Make it PUBLIC"
echo ""
echo "2. Link and push to GitHub:"
echo "   git remote add origin https://github.com/$username/session12-gpt2-shakespeare.git"
echo "   git push -u origin main"
echo ""
echo "3. If the model file is too large (>100MB), install Git LFS:"
echo "   brew install git-lfs  # Mac"
echo "   sudo apt install git-lfs  # Linux"
echo "   git lfs install"
echo "   git lfs track \"*.pt\""
echo "   git add .gitattributes"
echo "   git commit -m \"Add Git LFS\""
echo "   git push"
echo ""
echo "4. After pushing, deploy to HuggingFace Spaces"
echo "   (See SETUP_INSTRUCTIONS.md for details)"
echo ""
echo "========================================="

