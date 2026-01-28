# Push to GitHub - Manual Steps

## Issue with PAT

The PAT might need different permissions. Let's verify and push manually.

## Option 1: Verify PAT Permissions

Your PAT needs these scopes:
- ✅ `repo` (full control of private repositories)
- ✅ `workflow` (if using GitHub Actions)

**To check/update:**
1. Go to: https://github.com/settings/tokens
2. Find your token
3. Make sure `repo` and `workflow` are checked
4. If not, create a new token with these permissions

## Option 2: Push Manually

### Step 1: Verify Repository Exists

Go to: https://github.com/brasky05/health-wellbeing-app

Make sure the repository exists and you have access.

### Step 2: Push Using PAT

**In your terminal, run:**

```bash
cd /Users/Brasky05/SupaBase_Example

# Remove old remote
git remote remove origin

# Add with PAT (replace YOUR_PAT)
git remote add origin https://YOUR_PAT@github.com/brasky05/health-wellbeing-app.git

# Push
git push -u origin main
```

**Or use this format:**
```bash
git remote add origin https://brasky05:YOUR_PAT@github.com/brasky05/health-wellbeing-app.git
git push -u origin main
```

## Option 3: Use GitHub CLI (Easier)

```bash
# Install GitHub CLI
brew install gh

# Login
gh auth login

# Push
git push -u origin main
```

## Option 4: Use SSH (Most Secure)

```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to GitHub
# Copy public key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys

# Update remote
git remote set-url origin git@github.com:brasky05/health-wellbeing-app.git

# Push
git push -u origin main
```

## Quick Test

Try this first - it might work if the repository is public:

```bash
cd /Users/Brasky05/SupaBase_Example
git remote set-url origin https://github.com/brasky05/health-wellbeing-app.git
git push -u origin main
```

(It will prompt for username and password/token)

---

**Which option would you like to try?**
