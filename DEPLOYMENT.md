# Production Deployment Guide - Mobile & Desktop Template

## Quick Deploy Options

### Option 1: Railway (Easiest - Backend + Frontend)

**Backend:**
1. Go to https://railway.app
2. New Project → Deploy from GitHub
3. Select your repo → `backend` folder
4. Add environment variables from `.env.production.example`
5. Deploy!

**Frontend:**
1. Same Railway project → New Service
2. Select `frontend` folder
3. Build command: `npm run build`
4. Start command: `npx serve -s build`
5. Deploy!

### Option 2: Vercel (Frontend) + Render (Backend)

**Frontend to Vercel:**
```bash
cd frontend
npm install -g vercel
vercel --prod
```

**Backend to Render:**
1. Go to https://render.com
2. New Web Service
3. Connect GitHub repo
4. Root Directory: `backend`
5. Build: `pip install -r requirements.txt`
6. Start: `gunicorn main_prod:app -w 4 -k uvicorn.workers.UvicornWorker`
7. Add environment variables
8. Deploy!

### Option 3: Docker (Full Control)

```bash
# Build and run
docker-compose up -d

# Or deploy to cloud
docker build -f Dockerfile.backend -t health-api .
docker push health-api
```

## Environment Setup

### Backend Environment Variables

Create `.env.production` in `backend/`:

```bash
ENVIRONMENT=production
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_anon_key
SUPABASE_JWT_SECRET=your_jwt_secret
CORS_ORIGINS=https://yourdomain.com,https://app.yourdomain.com
```

### Frontend Environment Variables

Create `.env.production` in `frontend/`:

```bash
REACT_APP_API_URL=https://api.yourdomain.com
```

## Database Setup

1. Run the SQL schema in Supabase SQL Editor
2. Enable RLS policies (see `supabase_schema.sql`)
3. Add `user_id` columns if using authentication
4. Test connection from production backend

## Mobile App Setup (Future)

When ready to add mobile:

1. **React Native Setup:**
   ```bash
   npx react-native init HealthApp
   cd HealthApp
   npm install @supabase/supabase-js axios
   ```

2. **Use Same API:**
   - Same endpoints: `/api/v1/health-parameters`
   - Same authentication: Supabase Auth
   - Same data models

3. **API Client Example:**
   ```javascript
   import { createClient } from '@supabase/supabase-js';
   
   const supabase = createClient(
     'YOUR_SUPABASE_URL',
     'YOUR_SUPABASE_KEY'
   );
   
   // Use same API endpoints
   const response = await fetch('https://api.yourdomain.com/api/v1/health-parameters', {
     headers: {
       'Authorization': `Bearer ${token}`,
       'Content-Type': 'application/json'
     }
   });
   ```

## Testing Production

1. **Health Check:**
   ```bash
   curl https://api.yourdomain.com/health
   ```

2. **API Test:**
   ```bash
   curl https://api.yourdomain.com/api/v1/health-parameters
   ```

3. **Frontend:**
   - Visit your production URL
   - Test all features
   - Check browser console for errors

## Monitoring

1. **Backend Logs:**
   - Railway/Render dashboard
   - CloudWatch (AWS)
   - Application Insights (Azure)

2. **Frontend:**
   - Vercel Analytics
   - Sentry for error tracking

3. **Database:**
   - Supabase Dashboard
   - Monitor query performance
   - Check connection pool usage

## SSL/HTTPS

- **Vercel/Railway/Render**: Automatic SSL
- **Custom Domain**: Add DNS records, SSL auto-provisioned
- **Mobile**: Uses HTTPS by default

## Scaling

- **Backend**: Auto-scaling on Railway/Render
- **Frontend**: CDN caching (Vercel/Netlify)
- **Database**: Supabase handles scaling

## Security Checklist

- [ ] Environment variables secured
- [ ] CORS configured for production domains only
- [ ] RLS enabled in Supabase
- [ ] Authentication implemented
- [ ] HTTPS enabled
- [ ] Rate limiting enabled
- [ ] Error messages don't expose sensitive info
- [ ] API documentation disabled in production
- [ ] Logging configured
- [ ] Backups enabled

## Rollback Plan

1. **Backend**: Revert to previous deployment in Railway/Render
2. **Frontend**: Revert in Vercel dashboard
3. **Database**: Supabase point-in-time recovery

## Cost Estimates

- **Supabase**: Free tier → $25/month (Pro)
- **Railway**: $5-20/month
- **Vercel**: Free tier → $20/month (Pro)
- **Total**: ~$25-65/month

## Next Steps

1. Choose deployment platform
2. Set up environment variables
3. Deploy backend
4. Deploy frontend
5. Test end-to-end
6. Set up monitoring
7. Add mobile app (when ready)
