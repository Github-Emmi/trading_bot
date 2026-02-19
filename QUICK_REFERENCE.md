# Quick Reference - GitHub Push Commands

## One-Command Setup (Recommended)

```bash
cd /Users/emmidev/Desktop/Trading_Bot/Bot
bash github-push.sh
```

---

## Manual Step-by-Step (If Script Doesn't Work)

### 1. Initialize Git (One Time)
```bash
cd /Users/emmidev/Desktop/Trading_Bot/Bot
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### 2. Stage and Commit
```bash
git add .
git commit -m "Initial commit: Production-ready Binance Futures Trading Bot"
```

### 3. Create GitHub Repository
- Go to https://github.com/new
- Name: `trading-bot`
- Visibility: Private (recommended)
- LICENSE: MIT
- Click "Create repository"

### 4. Add Remote
```bash
# Using HTTPS
git remote add origin https://github.com/YOUR_USERNAME/trading-bot.git

# Or using SSH (recommended)
git remote add origin git@github.com:YOUR_USERNAME/trading-bot.git
```

### 5. Push to GitHub
```bash
git branch -M main
git push -u origin main
```

### 6. Create Develop Branch
```bash
git checkout -b develop
git push -u origin develop
git checkout main
```

---

## Daily Development Workflow

### Start New Feature
```bash
git checkout -b feature/feature-name
# Make changes
git add .
git commit -m "feat: add feature description"
git push -u origin feature/feature-name
```

### Pull Latest Changes
```bash
git pull origin main
```

### Merge Feature (After PR approval)
```bash
git checkout main
git pull origin main
git merge feature/feature-name
git push origin main
git branch -d feature/feature-name
```

### Check Status
```bash
git status
git log --oneline -5
```

---

## GitHub Settings (Web UI)

### After Pushing, Configure:

1. **Branch Protection** (Settings → Branches)
   - Require pull request reviews
   - Require status checks to pass
   - Include administrators

2. **Secrets** (Settings → Secrets)
   - Add CI/CD secrets if needed

3. **Collaborators** (Settings → Collaborators)
   - Invite team members if needed

---

## Verification Commands

```bash
# Check remote is configured
git remote -v

# Check current branch
git branch

# Check commit history
git log -5 --oneline

# Check if .env is excluded
git ls-files | grep ".env"  # Should return nothing

# Check uncommitted changes
git status
```

---

## Emergency Fixes

### Oops! Committed Sensitive Data
```bash
# Remove last commit (only if not pushed)
git reset --soft HEAD~1
git reset HEAD .env
git commit -m "Initial commit (without .env)"

# Or remove from history (after push)
git filter-branch --tree-filter 'rm -f .env' HEAD
git push origin main --force
```

### Undo Last Commit
```bash
# Keep changes in working directory
git reset --soft HEAD~1

# Discard changes completely
git reset --hard HEAD~1
```

### Change Remote URL
```bash
# View current
git remote -v

# Change
git remote set-url origin https://github.com/NEW_USER/new-repo.git

# Verify
git remote -v
```

---

## Useful Git Aliases

```bash
# Add these to make commands shorter
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.lo "log --oneline"

# Now use shorter commands:
git st
git co main
git br
git ci -m "message"
git lo -5
```

---

## Environment Setup One-Liner

```bash
# Set everything up at once
git init && \
git add . && \
git commit -m "Initial commit: Trading Bot" && \
git branch -M main && \
echo "✅ Setup complete! Now run:" && \
echo "git remote add origin https://github.com/USERNAME/trading-bot.git" && \
echo "git push -u origin main"
```

---

## SSH vs HTTPS Quick Comparison

| Aspect | HTTPS | SSH |
|--------|-------|-----|
| Setup | Easier (requires token) | More complex (requires key) |
| Speed | Slightly slower | Slightly faster |
| Security | Good (token can expire) | Better (permanent key) |
| Recommended | Beginners | Production |

### Setup SSH (Mac)
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your.email@example.com"

# View public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: https://github.com/settings/keys

# Test
ssh -T git@github.com
```

---

## Troubleshooting Quick Fixes

**"Public key" error**
```bash
ssh-add ~/.ssh/id_ed25519
ssh -T git@github.com
```

**"fatal: not a git repository"**
```bash
cd /Users/emmidev/Desktop/Trading_Bot/Bot
git init
```

**"rejected ... Updates were rejected"**
```bash
git pull origin main
git push origin main
```

**"repository already exists"**
```bash
git remote remove origin
git remote add origin NEW_URL
git push -u origin main
```

**"Permission denied (publickey)"**
```bash
# Check keys
ls -la ~/.ssh/

# Add SSH key to agent
ssh-add ~/.ssh/id_ed25519
```

---

## Files to Review Before Push

```bash
# Check these files exist and are correct
cat .gitignore          # Should exclude .env
cat backend/.env.example   # Should have all vars (no secrets)
cat README.md           # Should be complete
git log --oneline -5    # Should have commits
git remote -v           # Should show origin
```

---

## Repository URL After Push

```
https://github.com/YOUR_USERNAME/trading-bot
```

---

## Success Indicators ✅

- [ ] Repository created on GitHub
- [ ] All files visible in GitHub web UI
- [ ] No `.env` files in repository
- [ ] All commits visible in history
- [ ] Main branch is default
- [ ] Develop branch exists
- [ ] README displays correctly
- [ ] Can clone with: `git clone <repo-url>`

---

**If using the script**: Just run `bash github-push.sh`  
**If manual**: Follow steps in order with actual username  
**Questions?**: See GITHUB_SETUP.md for detailed instructions

---

**Quick Reference Version**: 1.0  
**Last Updated**: February 2024
