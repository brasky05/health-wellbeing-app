# Step-by-Step Deployment Guide: Fly.io + Vercel

## Overview

This guide will deploy:
- **Backend (FastAPI)** → Fly.io (Docker)
- **Frontend (React)** → Vercel
- **Database** → Supabase (already configured)

## Prerequisites

- GitHub account (for code hosting)
- Fly.io account (free signup at https://fly.io)
- Vercel account (free signup at https://vercel.com)
- Supabase account (already have)

---

## Part 1: Prepare Your Code

### Step 1.1: Push to GitHub

If not already done, push your code to GitHub:

```bash
# Initialize git if needed
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Production ready"

# Create repo on GitHub, then:
git remote add origin https://github.com/yourusername/SupaBase_Example.git
git branch -M main
git push -u origin main
```

### Step 1.2: Verify Dockerfiles

Make sure these files exist:
- `Dockerfile.backend` ✅
- `Dockerfile.frontend` ✅
- `docker-compose.yml` ✅ (for local testing)

---

## Part 2: Deploy Backend to Fly.io

### Step 2.1: Install Fly.io CLI

**macOS:**
```bash
curl -L https://fly.io/install.sh | sh
```

**Or with Homebrew:**
```bash
brew install flyctl
```

**Verify installation:**
```bash
flyctl version
```

### Step 2.2: Login to Fly.io

```bash
flyctl auth login
```

This will open your browser to authenticate.

### Step 2.3: Create Fly.io App

```bash
cd /Users/Brasky05/SupaBase_Example

# Create app (choose a unique name)
flyctl apps create health-wellbeing-api

# Or let Fly.io generate a name:
# flyctl launch --no-deploy
```

**Note the app name** - you'll need it later.

### Step 2.4: Create fly.toml Configuration

Create `backend/fly.toml`:

```bash
cd backend
flyctl launch --no-deploy
```

This creates a `fly.toml` file. Edit it to match our setup:

```toml
app = "health-wellbeing-api"
primary_region = "iad"  # Choose closest to you: iad, ord, dfw, etc.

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

### Step 2.5: Set Environment Variables

```bash
# Set Supabase credentials
flyctl secrets set SUPABASE_URL=https://mmbyzngxsjgqavuhllgh.supabase.co
flyctl secrets set SUPABASE_KEY=your_supabase_anon_key_here
flyctl secrets set ENVIRONMENT=production

# Verify secrets
flyctl secrets list
```

### Step 2.6: Deploy Backend

```bash
# Make sure you're in the backend directory
cd backend

# Deploy!
flyctl deploy
```

**This will:**
1. Build your Docker image
2. Push to Fly.io registry
3. Deploy and start your app

**Wait for:** `Deploying health-wellbeing-api...` → `Deployed successfully`

### Step 2.7: Get Your Backend URL

```bash
flyctl status
```

Look for: `Hostname: health-wellbeing-api.fly.dev`

**Save this URL** - you'll need it for the frontend!

### Step 2.8: Test Backend

```bash
# Get the full URL
BACKEND_URL=$(flyctl status | grep Hostname | awk '{print "https://"$2}')

# Test health endpoint
curl $BACKEND_URL/health

# Should return: {"status":"healthy",...}
```

---

## Part 3: Deploy Frontend to Vercel

### Step 3.1: Install Vercel CLI

```bash
npm install -g vercel
```

### Step 3.2: Login to Vercel

```bash
vercel login
```

### Step 3.3: Set Frontend Environment Variable

Create `frontend/.env.production`:

```bash
cd frontend
echo "REACT_APP_API_URL=https://health-wellbeing-api.fly.dev" > .env.production
```

**Replace with your actual Fly.io backend URL!**

### Step 3.4: Deploy Frontend

```bash
# Make sure you're in frontend directory
cd frontend

# Deploy
vercel --prod
```

**Follow prompts:**
- Set up and deploy? **Yes**
- Which scope? **Your account**
- Link to existing project? **No** (first time)
- Project name? **health-wellbeing-frontend** (or your choice)
- Directory? **./** (current directory)
- Override settings? **No**

### Step 3.5: Get Your Frontend URL

After deployment, Vercel will show:
```
✅ Production: https://health-wellbeing-frontend.vercel.app
```

**Save this URL!**

### Step 3.6: Test Frontend

1. Open the Vercel URL in your browser
2. Test the Health Parameters form
3. Test the Journal Entry form
4. Check the History tab

---

## Part 4: Configure CORS

### Step 4.1: Update Backend CORS

Your backend needs to allow requests from Vercel domain.

**Option A: Update in code** (if you want to rebuild):
Edit `backend/main_prod.py` and add your Vercel URL to CORS_ORIGINS.

**Option B: Use environment variable** (easier):
```bash
# Add Vercel URL to CORS origins
flyctl secrets set CORS_ORIGINS=https://your-frontend.vercel.app
```

Then update `main_prod.py` to read from environment:
```python
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
```

### Step 4.2: Redeploy Backend

```bash
cd backend
flyctl deploy
```

---

## Part 5: Verify Everything Works

### Step 5.1: Test Production API

```bash
# Replace with your actual URL
curl https://health-wellbeing-api.fly.dev/health
```

### Step 5.2: Test Frontend

1. Visit your Vercel URL
2. Submit a health parameter
3. Submit a journal entry
4. Check history
5. Verify data in Supabase dashboard

### Step 5.3: Check Logs (if issues)

**Backend logs:**
```bash
flyctl logs
```

**Frontend logs:**
- Check Vercel dashboard → Your project → Logs

---

## Part 6: Custom Domain (Optional)

### Backend Custom Domain (Fly.io)

```bash
flyctl certs add api.yourdomain.com
```

Follow DNS instructions.

### Frontend Custom Domain (Vercel)

1. Go to Vercel dashboard
2. Your project → Settings → Domains
3. Add your domain
4. Follow DNS instructions

---

## Troubleshooting

### Backend won't start
```bash
# Check logs
flyctl logs

# Check status
flyctl status

# SSH into machine
flyctl ssh console
```

### Frontend can't connect to backend
- Check CORS settings
- Verify `REACT_APP_API_URL` in Vercel environment variables
- Check browser console for errors

### Database connection issues
- Verify Supabase credentials in Fly.io secrets
- Check Supabase dashboard for connection limits

### Need to update backend
```bash
cd backend
# Make changes
flyctl deploy
```

### Need to update frontend
```bash
cd frontend
# Make changes
git push  # Vercel auto-deploys from GitHub
# Or manually:
vercel --prod
```

---

## Cost Monitoring

### Fly.io
```bash
# Check usage
flyctl dashboard

# View billing
flyctl billing
```

### Vercel
- Dashboard → Settings → Billing

### Supabase
- Dashboard → Settings → Billing

---

## Next Steps

1. ✅ Backend deployed to Fly.io
2. ✅ Frontend deployed to Vercel
3. ✅ Everything working
4. 🔄 Set up monitoring (optional)
5. 🔄 Configure custom domains (optional)
6. 🔄 Set up CI/CD (optional)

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

**View backend logs:**
```bash
flyctl logs
```

**View backend status:**
```bash
flyctl status
```

---

**Congratulations! Your app is now in production! 🚀**
