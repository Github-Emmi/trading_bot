# GitHub Push Guide - Trading Bot Repository

## Prerequisites
- ✅ Git installed (`git --version`)
- ✅ GitHub account active
- ✅ SSH key configured (recommended) or personal access token
- ✅ All files committed locally

---

## Step 1: Initialize Git Repository (If Needed)

```bash
cd /Users/emmidev/Desktop/Trading_Bot/Bot

# Check if git is already initialized
git status

# If not initialized, initialize it
git init
```

**Output:**
```
Initialized empty Git repository in /Users/emmidev/Desktop/Trading_Bot/Bot/.git/
```

---

## Step 2: Configure Git User (First Time Only)

```bash
# Set global user configuration (if not set)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Verify configuration
git config --global user.name
git config --global user.email
```

---

## Step 3: Create Comprehensive .gitignore

✅ Already created at root level. Verify it includes:

```bash
# View current .gitignore
cat .gitignore
```

Expected content:
```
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
```

---

## Step 4: Stage All Files

```bash
# Check status first
git status

# Stage all files
git add .

# Review staged changes
git status
```

**Expected Output:**
```
On branch master

No commits yet

Changes to be committed:
  new file:   Dockerfile
  new file:   README.md
  new file:   backend/app/__init__.py
  new file:   backend/app/config/settings.py
  ...
```

---

## Step 5: Create Initial Commit

```bash
# Create meaningful commit message
git commit -m "Initial commit: Production-ready Binance Futures Trading Bot

- Backend: FastAPI + async architecture
- Frontend: Next.js + TypeScript
- Infrastructure: Docker + MongoDB
- Features: Order management, account monitoring
- Deployment: Render + Vercel ready"
```

**Best Practices:**
- Use present tense ("Add feature" not "Added feature")
- Include summary line (50 chars max)
- Add detailed explanation after blank line
- Reference issues if applicable

---

## Step 6: Create GitHub Repository

### Option A: Using GitHub Web UI

1. **Go to GitHub**: https://github.com/new
2. **Repository Settings**:
   - **Name**: `trading-bot` (or `Trading_Bot`)
   - **Description**: "Production-ready Binance Futures trading platform with FastAPI backend and Next.js frontend"
   - **Visibility**: `Private` (recommended) or `Public`
   - **Initialize repo**: ❌ DO NOT check (we already have files)
   - **.gitignore**: ❌ Skip (we have one)
   - **License**: Select `MIT` (recommended)
3. **Click**: "Create repository"

### Option B: Using GitHub CLI

```bash
# Install GitHub CLI if not present
brew install gh

# Authenticate
gh auth login
# Follow prompts to authenticate

# Create repository
gh repo create trading-bot \
  --description "Production-ready Binance Futures trading platform" \
  --private \
  --source=. \
  --remote=origin \
  --push
```

---

## Step 7: Add Remote and Push (Web UI Method)

After creating repo on GitHub, GitHub will show instructions. Follow these:

```bash
# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/trading-bot.git

# Verify remote
git remote -v
```

**Expected Output:**
```
origin  https://github.com/YOUR_USERNAME/trading-bot.git (fetch)
origin  https://github.com/YOUR_USERNAME/trading-bot.git (push)
```

---

## Step 8: Push to GitHub

### Using HTTPS (Requires Personal Access Token)

```bash
# Push main branch
git branch -M main
git push -u origin main
```

### Using SSH (Recommended)

```bash
# If SSH is configured, use SSH URL
git remote set-url origin git@github.com:YOUR_USERNAME/trading-bot.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Expected Output:**
```
Enumerating objects: 127, done.
Counting objects: 100% (127/127), done.
Delta compression using up to 8 threads
Compressing objects: 100% (98/98), done.
Writing objects: 100% (127/127), 245.67 KiB | 2.45 MiB/s, done.
Total 127 (delta 23), reused 0 (delta 0), received 0 (delta 0)
remote: Resolving deltas: 100% (23/23), done.
To github.com:YOUR_USERNAME/trading-bot.git
 * [new branch]      main -> main
Branch 'main' is set up to track remote branch 'main' from 'origin'.
```

---

## Step 9: Configure GitHub Repository Settings

### General Settings

```bash
# Set default branch (should be main)
# GitHub UI → Settings → Default branch → Select "main"
```

### Branch Protection Rules

1. **Go to**: Settings → Branches
2. **Add rule** for `main`:
   - ✅ Require pull request reviews before merging (at least 1)
   - ✅ Dismiss stale pull request approvals
   - ✅ Require code review from codeowners
   - ✅ Require status checks to pass
   - ✅ Require branches to be up to date
   - ✅ Include administrators
3. **Save changes**

### Secrets Configuration

1. **Go to**: Settings → Secrets and variables → Actions
2. **Add secrets** (for GitHub Actions CI/CD):
   - `BINANCE_API_KEY_TESTNET`
   - `BINANCE_SECRET_KEY_TESTNET`
   - `DOCKER_REGISTRY_USERNAME`
   - `DOCKER_REGISTRY_TOKEN`

---

## Step 10: Create GitHub Workflow Files (CI/CD)

```bash
mkdir -p .github/workflows

# Create Python tests workflow
cat > .github/workflows/backend-tests.yml << 'EOF'
name: Backend Tests

on:
  push:
    branches: [ main, develop ]
    paths: [ 'backend/**' ]
  pull_request:
    branches: [ main ]
    paths: [ 'backend/**' ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.10', '3.11']
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install -r backend/requirements.txt
      - run: cd backend && python -m pytest tests/ -v
EOF

# Create Node tests workflow
cat > .github/workflows/frontend-tests.yml << 'EOF'
name: Frontend Tests

on:
  push:
    branches: [ main, develop ]
    paths: [ 'frontend/**' ]
  pull_request:
    branches: [ main ]
    paths: [ 'frontend/**' ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: ['18.x', '20.x']
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: ${{ matrix.node-version }}
      - run: cd frontend && npm ci
      - run: cd frontend && npm run type-check
      - run: cd frontend && npm run lint
EOF
```

**Commit workflow files**:
```bash
git add .github/workflows/
git commit -m "Add: GitHub Actions CI/CD workflows"
git push
```

---

## Step 11: Create Contributing Guidelines

```bash
cat > CONTRIBUTING.md << 'EOF'
# Contributing to Trading Bot

## Development Setup

```bash
# Backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

## Branch Naming Convention

- `feature/*` - New features
- `bugfix/*` - Bug fixes
- `hotfix/*` - Production hotfixes
- `docs/*` - Documentation updates

Example: `feature/stop-loss-orders`

## Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types: feat, fix, docs, style, refactor, test, chore

## Pull Request Process

1. Create feature branch from `develop`
2. Make changes and commit
3. Push to origin
4. Create pull request to `main`
5. Request review
6. Merge after approval

## Code Standards

- Backend: PEP 8 style guide
- Frontend: ESLint + Prettier

## Testing

- Backend: `pytest tests/`
- Frontend: `npm test`

EOF

git add CONTRIBUTING.md
git commit -m "Add: Contributing guidelines"
git push
```

---

## Step 12: Create Issue Templates

```bash
mkdir -p .github/ISSUE_TEMPLATE

cat > .github/ISSUE_TEMPLATE/bug_report.md << 'EOF'
---
name: Bug Report
about: Report a bug
---

## Describe the bug
<!-- Description -->

## Steps to reproduce
1. 
2. 
3. 

## Expected behavior
<!-- What should happen -->

## Actual behavior
<!-- What actually happens -->

## Environment
- OS: 
- Python/Node version:
- Branch:

## Logs
<!-- Include error logs if available -->

EOF

cat > .github/ISSUE_TEMPLATE/feature_request.md << 'EOF'
---
name: Feature Request
about: Request a new feature
---

## Description
<!-- Clear description of feature -->

## Motivation
<!-- Why is this needed? -->

## Implementation
<!-- Suggested implementation if any -->

EOF

git add .github/ISSUE_TEMPLATE/
git commit -m "Add: Issue templates"
git push
```

---

## Step 13: Add Code Owners File

```bash
cat > .github/CODEOWNERS << 'EOF'
# Ownership rules
* @YOUR_USERNAME

# Backend specific
/backend/ @YOUR_USERNAME
/backend/tests/ @YOUR_USERNAME

# Frontend specific
/frontend/ @YOUR_USERNAME

# Documentation
*.md @YOUR_USERNAME
docs/ @YOUR_USERNAME

EOF

git add .github/CODEOWNERS
git commit -m "Add: CODEOWNERS file"
git push
```

---

## Step 14: Create Release Notes Template

```bash
cat > .github/release-template.md << 'EOF'
## What's Changed

### Features
- 

### Bug Fixes
- 

### Documentation
- 

### Breaking Changes
- 

## Contributors

EOF

# Upload to GitHub (via web UI)
# Settings → Releases → Set release template
```

---

## Step 15: Verify Repository Status

```bash
# Check remote
git remote -v

# Check branch status
git branch -a

# View recent commits
git log --oneline -10

# View repository URL
git config --get remote.origin.url
```

---

## Step 16: Create Additional Branches

```bash
# Create develop branch
git checkout -b develop
git push -u origin develop

# Switch back to main
git checkout main
```

---

## Step 17: Documentation for Team

Create a `DEPLOYMENT.md` for team members:

```bash
cat > DEPLOYMENT.md << 'EOF'
# Deployment Guide

## Development Environment
1. Clone: `git clone <repo-url>`
2. Follow: See GETTING_STARTED.md

## Staging Deployment
```bash
git checkout develop
git pull
docker-compose -f docker-compose.staging.yml up
```

## Production Deployment

### Render (Backend)
1. Connect GitHub repository
2. Branch: `main`
3. See: README.md for setup

### Vercel (Frontend)
1. Import project
2. Branch: `main`
3. Environment variables in Vercel dashboard

## Rollback Procedure
```bash
git revert <commit-hash>
git push origin main
```

EOF

git add DEPLOYMENT.md
git commit -m "Add: Deployment guide"
git push
```

---

## Verification Checklist

- ✅ Repository created on GitHub
- ✅ Local repo connected to remote
- ✅ All files pushed to main
- ✅ Branch protection rules enabled
- ✅ CI/CD workflows running
- ✅ Issue & PR templates created
- ✅ CODEOWNERS configured
- ✅ Contributing guidelines added
- ✅ Secrets configured
- ✅ README visible and correct
- ✅ develop branch created
- ✅ .gitignore working (check no .env in repo)

---

## Common Git Commands for Daily Work

```bash
# Pull latest changes
git pull origin main

# Create feature branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "feat: add new feature"

# Push branch
git push -u origin feature/new-feature

# Create pull request (GitHub UI)

# After merge, update local
git checkout main
git pull origin main

# Delete local feature branch
git branch -d feature/new-feature
```

---

## Troubleshooting

### "fatal: not a git repository"
```bash
cd /Users/emmidev/Desktop/Trading_Bot/Bot
git init
```

### "Permission denied (publickey)"
```bash
# Check SSH key
ssh -T git@github.com

# Add SSH key if needed
ssh-keygen -t ed25519 -C "your.email@example.com"
```

### "Updates were rejected"
```bash
# Pull latest version
git pull origin main
# Resolve conflicts
git add .
git commit -m "Merge: resolve conflicts"
git push
```

### "Large files error"
```bash
# Use .gitignore to exclude large files
echo "*.psd" >> .gitignore
git add .gitignore
git commit -m "Fix: exclude large files"
git push
```

---

## Repository URL
**Your Repository**: `https://github.com/YOUR_USERNAME/trading-bot`

---

**Status**: ✅ Ready for production collaboration!
