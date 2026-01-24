# Production Deployment Guide

## Current Architecture

- **Backend**: FastAPI (Python) - REST API server
- **Frontend**: React - Single Page Application
- **Database**: Supabase (PostgreSQL)
- **Current State**: Development/Local

## Production Checklist

### 1. Security & Authentication

#### ✅ Add User Authentication
Currently, the app has no authentication. For production:

**Option A: Supabase Auth (Recommended)**
- Use Supabase's built-in authentication
- Add user_id column to tables
- Implement RLS policies per user

**Option B: JWT Tokens**
- Implement JWT-based authentication
- Add token validation middleware to FastAPI

**Implementation Steps:**
1. Add `user_id UUID` column to both tables
2. Enable Supabase Auth in your project
3. Update FastAPI to validate JWT tokens
4. Update RLS policies to filter by user_id

#### ✅ Secure Environment Variables
- Never commit `.env` files
- Use secrets management (AWS Secrets Manager, Azure Key Vault, etc.)
- Use different keys for dev/staging/production

#### ✅ Enable Row Level Security (RLS)
Update `supabase_schema.sql` to enable proper RLS policies:

```sql
-- Add user_id column
ALTER TABLE health_parameters ADD COLUMN user_id UUID REFERENCES auth.users(id);
ALTER TABLE journal_entries ADD COLUMN user_id UUID REFERENCES auth.users(id);

-- Enable RLS
ALTER TABLE health_parameters ENABLE ROW LEVEL SECURITY;
ALTER TABLE journal_entries ENABLE ROW LEVEL SECURITY;

-- User-specific policies
CREATE POLICY "Users can view own health_parameters" ON health_parameters
    FOR SELECT USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own health_parameters" ON health_parameters
    FOR INSERT WITH CHECK (auth.uid() = user_id);
-- Similar for UPDATE, DELETE, and journal_entries
```

### 2. Backend (FastAPI) Production Setup

#### ✅ Update CORS Configuration
```python
# In main.py, update CORS to only allow your production domain
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://yourdomain.com",
        "https://www.yourdomain.com"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

#### ✅ Add Logging
```python
import logging
from logging.handlers import RotatingFileHandler

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        RotatingFileHandler('app.log', maxBytes=10000000, backupCount=5),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)
```

#### ✅ Add Error Handling Middleware
```python
from fastapi import Request
from fastapi.responses import JSONResponse

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )
```

#### ✅ Add Rate Limiting
```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/api/health-parameters")
@limiter.limit("10/minute")
async def create_health_parameter(...):
    ...
```

#### ✅ Use Production ASGI Server
Instead of `uvicorn --reload`, use:
- **Gunicorn + Uvicorn workers** (recommended)
- **Docker** with proper process management

```bash
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### 3. Frontend Production Setup

#### ✅ Environment Configuration
Update `frontend/.env.production`:
```
REACT_APP_API_URL=https://api.yourdomain.com
```

#### ✅ Build Optimization
```bash
npm run build
```
- Creates optimized production build
- Minifies JavaScript/CSS
- Removes source maps (or keep for debugging)

#### ✅ Add Error Boundaries
```javascript
class ErrorBoundary extends React.Component {
  // Handle React errors gracefully
}
```

#### ✅ Add Loading States & Error Handling
- Already partially implemented
- Add retry logic for failed requests
- Add offline detection

### 4. Database (Supabase) Production

#### ✅ Enable Backups
- Supabase automatically backs up, but verify retention policy
- Consider additional backup strategy for critical data

#### ✅ Database Indexes
Already have indexes on `date` columns. Consider:
- Index on `user_id` (when added)
- Composite indexes for common queries

#### ✅ Connection Pooling
- Use Supabase connection pooling for production
- Configure pool size based on expected load

### 5. Deployment Options

#### Option A: Vercel/Netlify (Frontend) + Railway/Render (Backend)

**Frontend (Vercel):**
```bash
npm install -g vercel
vercel --prod
```

**Backend (Railway):**
1. Connect GitHub repo
2. Set environment variables
3. Deploy automatically

#### Option B: Docker + Cloud Provider

**Dockerfile for Backend:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "main:app", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]
```

**Dockerfile for Frontend:**
```dockerfile
FROM node:18-alpine as build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/build /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

#### Option C: AWS/Azure/GCP
- Use managed services (ECS, App Service, Cloud Run)
- Set up load balancers
- Configure auto-scaling

### 6. Monitoring & Observability

#### ✅ Add Health Checks
Already have `/health` endpoint. Enhance:
```python
@app.get("/health")
async def health_check():
    try:
        # Test database connection
        supabase.table("health_parameters").select("id").limit(1).execute()
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return JSONResponse(
            status_code=503,
            content={"status": "unhealthy", "error": str(e)}
        )
```

#### ✅ Add Application Monitoring
- **Sentry** for error tracking
- **Datadog/New Relic** for APM
- **Supabase Dashboard** for database metrics

#### ✅ Add Logging Aggregation
- **ELK Stack** (Elasticsearch, Logstash, Kibana)
- **CloudWatch** (AWS)
- **Application Insights** (Azure)

### 7. CI/CD Pipeline

#### ✅ GitHub Actions Example
```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Railway
        run: railway up
        env:
          RAILWAY_TOKEN: ${{ secrets.RAILWAY_TOKEN }}

  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Vercel
        run: vercel --prod --token ${{ secrets.VERCEL_TOKEN }}
```

### 8. Performance Optimization

#### ✅ Database Query Optimization
- Add pagination (already implemented)
- Add caching for frequently accessed data
- Use database connection pooling

#### ✅ API Response Caching
```python
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

@app.on_event("startup")
async def startup():
    FastAPICache.init(RedisBackend())
```

#### ✅ Frontend Code Splitting
- Already handled by React
- Consider lazy loading for routes

### 9. Compliance & Legal

#### ✅ GDPR Compliance (if applicable)
- Add data export functionality
- Add data deletion (right to be forgotten)
- Add privacy policy
- Add cookie consent

#### ✅ HIPAA Compliance (if handling medical data)
- Encrypt data at rest and in transit
- Implement audit logging
- Add access controls
- Business Associate Agreement (BAA) with Supabase

### 10. Testing

#### ✅ Add Unit Tests
```python
# tests/test_api.py
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
```

#### ✅ Add Integration Tests
- Test database operations
- Test authentication flows
- Test API endpoints

#### ✅ Add E2E Tests
- Use Playwright or Cypress
- Test user workflows

## Quick Start: Minimal Production Setup

1. **Update CORS** in `main.py` with production domain
2. **Add authentication** (Supabase Auth recommended)
3. **Update RLS policies** in Supabase
4. **Set environment variables** in deployment platform
5. **Build frontend**: `npm run build`
6. **Deploy backend** with Gunicorn
7. **Deploy frontend** to CDN/hosting
8. **Configure domain** and SSL certificates
9. **Set up monitoring** and alerts
10. **Test thoroughly** before going live

## Recommended Tech Stack for Production

- **Frontend Hosting**: Vercel, Netlify, or Cloudflare Pages
- **Backend Hosting**: Railway, Render, Fly.io, or AWS ECS
- **Database**: Supabase (already using)
- **CDN**: Cloudflare or AWS CloudFront
- **Monitoring**: Sentry + Supabase Dashboard
- **CI/CD**: GitHub Actions
- **Domain**: Your preferred registrar with DNS management

## Cost Estimates (Monthly)

- **Supabase**: Free tier (up to 500MB), then ~$25/month
- **Vercel/Netlify**: Free tier, then ~$20/month
- **Railway/Render**: Free tier, then ~$5-20/month
- **Domain**: ~$10-15/year
- **Total**: ~$0-60/month depending on usage

## Next Steps

1. Choose your deployment platform
2. Set up authentication
3. Configure production environment variables
4. Deploy backend
5. Deploy frontend
6. Test end-to-end
7. Set up monitoring
8. Go live! 🚀
