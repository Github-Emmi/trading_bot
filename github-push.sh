#!/bin/bash

# Trading Bot - GitHub Push Script
# Usage: bash github-push.sh

set -e  # Exit on error

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  Trading Bot - GitHub Repository Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Step 1: Check if git is installed
echo "📋 Step 1: Checking prerequisites..."
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi
echo "✅ Git is installed"
echo ""

# Step 2: Check git configuration
echo "📋 Step 2: Checking Git configuration..."
git_user=$(git config --global user.name)
git_email=$(git config --global user.email)

if [ -z "$git_user" ] || [ -z "$git_email" ]; then
    echo "⚠️  Git user not configured"
    read -p "Enter your name: " git_user
    read -p "Enter your email: " git_email
    git config --global user.name "$git_user"
    git config --global user.email "$git_email"
fi
echo "✅ Git configured as: $git_user <$git_email>"
echo ""

# Step 3: Initialize git (if needed)
echo "📋 Step 3: Initializing Git repository..."
if [ ! -d ".git" ]; then
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Repository already initialized"
fi
echo ""

# Step 4: Verify .gitignore
echo "📋 Step 4: Verifying .gitignore..."
if [ ! -f ".gitignore" ]; then
    echo "⚠️  .gitignore not found, creating one..."
    cat > .gitignore << 'EOF'
.env
.env.local
.env.*.local
venv/
node_modules/
__pycache__/
.pytest_cache/
logs/
.DS_Store
.idea/
.vscode/
*.pyc
.coverage
build/
dist/
.next/
out/
EOF
    echo "✅ .gitignore created"
else
    echo "✅ .gitignore already exists"
fi
echo ""

# Step 5: Check if there are unstaged changes
echo "📋 Step 5: Checking repository status..."
if git diff-index --quiet HEAD --; then
    echo "✅ No unstaged changes (all files tracked)"
else
    echo "⚠️  Found unstaged changes. Staging all files..."
    git add .
    echo "✅ All files staged"
fi
echo ""

# Step 6: Create initial commit if needed
echo "📋 Step 6: Checking commits..."
if ! git rev-parse --verify HEAD > /dev/null 2>&1; then
    echo "⚠️  No commits found. Creating initial commit..."
    git commit -m "Initial commit: Production-ready Binance Futures Trading Bot

- Backend: FastAPI + async architecture
- Frontend: Next.js + TypeScript
- Infrastructure: Docker + MongoDB
- Features: Order management, account monitoring
- Deployment: Render + Vercel ready
- Database: MongoDB integration
- Security: Environment-based secrets management"
    echo "✅ Initial commit created"
else
    echo "✅ Commits already exist"
fi
echo ""

# Step 7: Ask for GitHub info
echo "📋 Step 7: GitHub Repository Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
read -p "Enter your GitHub username: " github_user
read -p "Enter repository name (default: trading-bot): " repo_name
repo_name=${repo_name:-trading-bot}
echo ""

# Determine if using HTTPS or SSH
echo "Authentication method:"
echo "1) HTTPS (requires personal access token)"
echo "2) SSH (recommended, requires SSH key)"
read -p "Choose (1 or 2) [2]: " auth_method
auth_method=${auth_method:-2}
echo ""

if [ "$auth_method" == "1" ]; then
    remote_url="https://github.com/${github_user}/${repo_name}.git"
    echo "⚠️  Generate a Personal Access Token:"
    echo "   1. Go to https://github.com/settings/tokens"
    echo "   2. Click 'Generate new token'"
    echo "   3. Grant 'repo' permissions"
    echo "   4. Copy the token for authentication"
else
    remote_url="git@github.com:${github_user}/${repo_name}.git"
    echo "ℹ️  Using SSH authentication"
    echo "   Make sure your SSH key is added to GitHub:"
    echo "   https://github.com/settings/keys"
fi
echo ""

# Step 8: Check if remote already exists
echo "📋 Step 8: Configuring remote..."
if git remote get-url origin > /dev/null 2>&1; then
    echo "ℹ️  Remote already exists. Updating..."
    git remote set-url origin "$remote_url"
else
    echo "ℹ️  Adding new remote..."
    git remote add origin "$remote_url"
fi
echo "✅ Remote configured: $remote_url"
echo ""

# Step 9: Rename branch to main if needed
echo "📋 Step 9: Configuring main branch..."
current_branch=$(git rev-parse --abbrev-ref HEAD)
if [ "$current_branch" != "main" ]; then
    echo "⚠️  Current branch is '$current_branch'. Renaming to 'main'..."
    git branch -M main
fi
echo "✅ Main branch configured"
echo ""

# Step 10: Push to GitHub
echo "📋 Step 10: Pushing to GitHub..."
echo "⏳ Pushing to origin/main..."
git push -u origin main
echo "✅ Successfully pushed to GitHub!"
echo ""

# Step 11: Create develop branch
echo "📋 Step 11: Creating develop branch..."
git checkout -b develop 2>/dev/null || git checkout develop
git push -u origin develop 2>/dev/null || true
git checkout main
echo "✅ Develop branch created"
echo ""

# Step 12: Display summary
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  ✅ Setup Complete!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📊 Repository Summary:"
echo "   URL: $remote_url"
echo "   User: $github_user"
echo "   Repository: $repo_name"
echo "   Main Branch: main"
echo "   Develop Branch: develop"
echo ""
echo "🔗 Repository Link:"
echo "   https://github.com/${github_user}/${repo_name}"
echo ""
echo "📝 Next Steps:"
echo "   1. Visit: https://github.com/${github_user}/${repo_name}/settings"
echo "   2. Configure branch protection rules"
echo "   3. Add repository secrets for CI/CD"
echo "   4. Set up GitHub Actions workflows"
echo "   5. Invite collaborators if needed"
echo ""
echo "📚 Documentation:"
echo "   ✅ README.md - Overview & setup"
echo "   ✅ GETTING_STARTED.md - Quick start guide"
echo "   ✅ API_SPEC.md - API documentation"
echo "   ✅ ARCHITECTURE.md - System design"
echo "   ✅ GITHUB_SETUP.md - Detailed setup guide"
echo ""
echo "🎉 Your trading bot is now on GitHub!"
echo ""
