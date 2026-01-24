# Deployment Steps - Follow Along

## ✅ Prerequisites Complete
- ✅ Fly.io CLI installed
- ✅ Vercel CLI installed
- ✅ Dockerfiles ready
- ✅ Production code ready

---

## Step 1: Push to GitHub (5 minutes)

### 1.1: Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `health-wellbeing-app`
3. Make it **Private**
4. **Don't** check "Initialize with README"
5. Click **"Create repository"**

### 1.2: Push Your Code

**Copy and run these commands** (replace YOUR_USERNAME):

```bash
cd /Users/Brasky05/SupaBase_Example

# Add your GitHub repo (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/health-wellbeing-app.git
git branch -M main
git push -u origin main
```

**Enter your GitHub username and password/token when prompted**

---

## Step 2: Deploy Backend to Fly.io (10 minutes)

### 2.1: Login to Fly.io

```bash
export FLYCTL_INSTALL="/Users/Brasky05/.fly"
export PATH="$FLYCTL_INSTALL/bin:$PATH"

flyctl auth login
```

**This opens your browser - sign in or create account**

### 2.2: Create Fly.io App

```bash
cd /Users/Brasky05/SupaBase_Example/backend

flyctl launch --no-deploy
```

**Answer prompts:**
- App name: `health-wellbeing-api` (or press Enter for auto-name)
- Region: Choose closest (e.g., `iad` for US East, `ord` for US Central)
- PostgreSQL: **n** (we use Supabase)
- Redis: **n** (optional)

### 2.3: Update fly.toml

Edit `backend/fly.toml` - find the `[build]` section and update:

```toml
[build]
  dockerfile = "../Dockerfile.backend"
  context = ".."
```

Also add/update:

```toml
[http_service]
  internal_port = 8000
  force_https = true
```

### 2.4: Set Secrets (Environment Variables)

```bash
# Set your Supabase credentials
flyctl secrets set SUPABASE_URL=https://mmbyzngxsjgqavuhllgh.supabase.co
flyctl secrets set SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im1tYnl6bmd4c2pncWF2dWhsbGdoIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Njg3MDY1MTcsImV4cCI6MjA4NDI4MjUxN30.Y5fW7xgnNa1cUHjTdWBajNZ7DSHzBnPO88VVqbm9EzM
flyctl secrets set ENVIRONMENT=production

# Verify
flyctl secrets list
```

### 2.5: Deploy!

```bash
flyctl deploy
```

**Wait 2-3 minutes for build and deployment**

### 2.6: Get Your Backend URL

```bash
flyctl status
```

**Look for:** `Hostname: https://health-wellbeing-api.fly.dev`

**SAVE THIS URL!** (e.g., `https://health-wellbeing-api.fly.dev`)

### 2.7: Test Backend

```bash
# Replace with your actual URL
curl https://health-wellbeing-api.fly.dev/health
```

**Should return:** `{"status":"healthy",...}`

---

## Step 3: Deploy Frontend to Vercel (5 minutes)

### 3.1: Login to Vercel

```bash
vercel login
```

**Follow browser prompts to authenticate**

### 3.2: Set Environment Variable

```bash
cd /Users/Brasky05/SupaBase_Example/frontend

# Replace with YOUR actual Fly.io backend URL from Step 2.6
echo "REACT_APP_API_URL=https://health-wellbeing-api.fly.dev" > .env.production

# Verify
cat .env.production
```

### 3.3: Deploy Frontend

```bash
cd /Users/Brasky05/SupaBase_Example/frontend
vercel --prod
```

**Answer prompts:**
- Set up and deploy? **Yes** (y)
- Which scope? **Your account** (press Enter)
- Link to existing project? **No** (n)
- Project name: **health-wellbeing-frontend** (or press Enter)
- Directory: **./** (press Enter)
- Override settings? **No** (n)

**Wait 1-2 minutes for deployment**

### 3.4: Get Your Frontend URL

After deployment, Vercel shows:
```
✅ Production: https://health-wellbeing-frontend.vercel.app
```

**SAVE THIS URL!**

---

## Step 4: Update CORS (2 minutes)

Your backend needs to allow requests from your Vercel frontend.

```bash
cd /Users/Brasky05/SupaBase_Example/backend

# Replace with YOUR actual Vercel URL from Step 3.4
flyctl secrets set CORS_ORIGINS=https://health-wellbeing-frontend.vercel.app

# Redeploy
flyctl deploy
```

---

## Step 5: Test Everything! (2 minutes)

1. **Visit your Vercel URL** in browser
2. **Test Health Parameters** - fill form, submit
3. **Test Journal Entry** - fill form, submit  
4. **Check History** - should show your entries
5. **Verify in Supabase** - check Table Editor

---

## 🎉 You're Live!

**Backend:** `https://health-wellbeing-api.fly.dev`
**Frontend:** `https://health-wellbeing-frontend.vercel.app`

---

## Quick Commands Reference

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

## Troubleshooting

**Backend not working?**
```bash
flyctl logs
flyctl status
```

**Frontend can't connect?**
- Check `REACT_APP_API_URL` in Vercel dashboard → Settings → Environment Variables
- Check CORS settings
- Check browser console for errors

**Need help?** Check `DEPLOY_FLY_VERCEL.md` for detailed troubleshooting.

---

**Ready? Start with Step 1!** 🚀
