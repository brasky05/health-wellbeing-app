# Quick Deployment Guide - Let's Deploy!

## Prerequisites Check

✅ Dockerfiles exist
✅ Production code ready (main_prod.py)
⏳ Need to: Initialize Git and push to GitHub

---

## Step 1: Initialize Git & Push to GitHub

### 1.1: Initialize Git

```bash
cd /Users/Brasky05/SupaBase_Example
git init
git add .
git commit -m "Initial commit - Production ready"
```

### 1.2: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `health-wellbeing-app` (or your choice)
3. Make it **Private** (for now)
4. Don't initialize with README
5. Click "Create repository"

### 1.3: Push to GitHub

```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/health-wellbeing-app.git
git branch -M main
git push -u origin main
```

**Enter your GitHub credentials when prompted**

---

## Step 2: Deploy Backend to Fly.io

### 2.1: Install Fly.io CLI

**macOS:**
```bash
curl -L https://fly.io/install.sh | sh
```

**Or with Homebrew:**
```bash
brew install flyctl
```

**Verify:**
```bash
flyctl version
```

### 2.2: Login to Fly.io

```bash
flyctl auth login
```

This opens your browser - sign in or create account.

### 2.3: Create Fly.io App

```bash
cd /Users/Brasky05/SupaBase_Example/backend

# Create app (Fly.io will suggest a name)
flyctl launch --no-deploy
```

**When prompted:**
- App name: `health-wellbeing-api` (or let Fly.io generate one)
- Region: Choose closest to you (e.g., `iad` for US East)
- PostgreSQL: **No** (we're using Supabase)
- Redis: **No** (optional, can add later)

### 2.4: Update fly.toml

Edit `backend/fly.toml` to match our setup:

```toml
app = "health-wellbeing-api"  # Your app name from above
primary_region = "iad"  # Your chosen region

[build]
  dockerfile = "../Dockerfile.backend"
  context = ".."

[env]
  ENVIRONMENT = "production"

[http_service]
  internal_port = 8000
  force_https = true
  auto_stop_machines = true
  auto_start_machines = true
  min_machines_running = 0
  processes = ["app"]

[[vm]]
  memory_mb = 512
  cpu_kind = "shared"
  cpus = 1
```

### 2.5: Set Environment Variables

```bash
# Set your Supabase credentials (replace with your actual values)
flyctl secrets set SUPABASE_URL=https://mmbyzngxsjgqavuhllgh.supabase.co
flyctl secrets set SUPABASE_KEY=your_supabase_anon_key_here
flyctl secrets set ENVIRONMENT=production

# Verify
flyctl secrets list
```

### 2.6: Deploy!

```bash
flyctl deploy
```

**This will:**
1. Build Docker image
2. Push to Fly.io
3. Deploy your app

**Wait for:** `Deploying...` → `Deployed successfully`

### 2.7: Get Your Backend URL

```bash
flyctl status
```

Look for: `Hostname: https://health-wellbeing-api.fly.dev`

**SAVE THIS URL!** You'll need it for the frontend.

### 2.8: Test Backend

```bash
# Get the URL
BACKEND_URL=$(flyctl status | grep Hostname | awk '{print $2}')

# Test
curl $BACKEND_URL/health
```

Should return: `{"status":"healthy",...}`

---

## Step 3: Deploy Frontend to Vercel

### 3.1: Install Vercel CLI

```bash
npm install -g vercel
```

### 3.2: Login to Vercel

```bash
vercel login
```

### 3.3: Set Environment Variable

Create `frontend/.env.production`:

```bash
cd /Users/Brasky05/SupaBase_Example/frontend

# Replace with your actual Fly.io backend URL
echo "REACT_APP_API_URL=https://health-wellbeing-api.fly.dev" > .env.production
```

### 3.4: Deploy Frontend

```bash
cd frontend
vercel --prod
```

**Follow prompts:**
- Set up and deploy? **Yes**
- Which scope? **Your account**
- Link to existing project? **No**
- Project name? **health-wellbeing-frontend**
- Directory? **./** (press Enter)
- Override settings? **No**

### 3.5: Get Your Frontend URL

After deployment, Vercel shows:
```
✅ Production: https://health-wellbeing-frontend.vercel.app
```

**SAVE THIS URL!**

---

## Step 4: Update CORS

Your backend needs to allow requests from Vercel.

### Option A: Quick Fix (Environment Variable)

Update `backend/main_prod.py` to read CORS from environment:

Find this line (around line 30):
```python
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",") if os.getenv("CORS_ORIGINS") else ["http://localhost:3000"]
```

Then set the secret:
```bash
cd backend
flyctl secrets set CORS_ORIGINS=https://your-frontend.vercel.app
flyctl deploy
```

### Option B: Update Code (More Permanent)

Edit `backend/main_prod.py` and add your Vercel URL to the CORS_ORIGINS list, then redeploy.

---

## Step 5: Test Everything

1. **Visit your Vercel URL**
2. **Test Health Parameters form** - submit data
3. **Test Journal Entry form** - submit data
4. **Check History tab** - should show your entries
5. **Verify in Supabase** - check Table Editor

---

## Troubleshooting

### Backend won't start
```bash
flyctl logs
flyctl status
```

### Frontend can't connect
- Check `REACT_APP_API_URL` in Vercel dashboard
- Check CORS settings
- Check browser console

### Need to update
```bash
# Backend
cd backend && flyctl deploy

# Frontend
cd frontend && vercel --prod
```

---

## Quick Reference

**Backend URL:** `https://health-wellbeing-api.fly.dev`
**Frontend URL:** `https://health-wellbeing-frontend.vercel.app`

**Update backend:**
```bash
cd backend && flyctl deploy
```

**Update frontend:**
```bash
cd frontend && vercel --prod
```

---

**Ready? Let's start with Step 1!** 🚀
