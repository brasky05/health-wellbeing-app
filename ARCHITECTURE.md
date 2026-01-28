# Production Architecture - Mobile & Desktop Template

## Architecture Overview

### High-Level Architecture

```
┌─────────────────┐     ┌─────────────────┐
│   Mobile App    │     │  Desktop Web    │
│   (iOS/React    │     │  (React Web)    │
│    Native)      │     │                 │
└────────┬────────┘     └────────┬────────┘
         │                       │
         │                       │
         │              ┌────────▼────────────┐
         │              │   Vercel (CDN)      │
         │              │   - React Frontend  │
         │              │   - Global CDN      │
         │              │   - Auto-deploy     │
         │              └────────┬────────────┘
         │                       │
         └───────────┬───────────┘
                     │
                     │  HTTPS/REST API
                     │
         ┌───────────▼───────────┐
         │   Fly.io (Backend)     │
         │   - FastAPI (Docker)    │
         │   - Auto-scaling        │
         │   - Global edge         │
         └───────────┬───────────┘
                     │
                     │  Database Queries
                     │
         ┌───────────▼───────────┐
         │   Supabase            │
         │   (PostgreSQL + Auth) │
         │   - Managed DB         │
         │   - Authentication     │
         └───────────────────────┘
```

### Deployment Infrastructure

```
┌─────────────────────────────────────────────────────────┐
│                    USER LAYER                            │
├─────────────────────┬───────────────────────────────────┤
│   Mobile App        │      Web Browser                  │
│   (Future)          │      (Current)                     │
└──────────┬──────────┴──────────┬────────────────────────┘
           │                     │
           │                     │ HTTPS
           │                     │
           │         ┌────────────▼──────────────┐
           │         │   Vercel                 │
           │         │   - React App (CDN)      │
           │         │   - Global Distribution  │
           │         │   - Auto SSL             │
           │         └────────────┬──────────────┘
           │                      │
           │                      │ API Requests
           │                      │ (HTTPS)
           │                      │
           └──────────┬───────────┘
                      │
        ┌─────────────▼─────────────┐
        │   Fly.io                  │
        │   - Docker Container      │
        │   - FastAPI Backend       │
        │   - Auto-scaling          │
        │   - Edge Computing        │
        └─────────────┬─────────────┘
                      │
                      │ SQL Queries
                      │ (HTTPS)
                      │
        ┌─────────────▼─────────────┐
        │   Supabase               │
        │   - PostgreSQL Database   │
        │   - Authentication        │
        │   - Row Level Security    │
        │   - Managed Backups       │
        └───────────────────────────┘
```

## Technology Stack

### Backend (API Layer)
- **FastAPI** - RESTful API server
- **Supabase** - Database + Authentication
- **JWT** - Token-based authentication
- **Pydantic** - Data validation

### Frontend Options
- **Web**: React (current implementation)
- **Mobile**: React Native (iOS/Android compatible)
- **Shared**: Same API endpoints, same authentication

### Infrastructure (Production Deployment)

**Current Production Setup:**
- **Backend Hosting**: **Fly.io** (Docker containers, auto-scaling)
- **Frontend Web**: **Vercel** (Global CDN, optimized for React)
- **Database**: **Supabase** (Managed PostgreSQL)
- **Mobile**: App Store / TestFlight (iOS) - *Ready for deployment*

**Why This Stack:**
- **Fly.io**: Docker-native, portable, cost-effective, scales automatically
- **Vercel**: Optimized for React, global CDN, automatic deployments
- **Supabase**: Managed database, built-in auth, real-time capabilities

**Alternative Options:**
- Backend: Railway, Render, AWS ECS, Azure Container Instances
- Frontend: Netlify, Cloudflare Pages, AWS CloudFront
- Database: AWS RDS, Azure Database, Google Cloud SQL (but Supabase is recommended)

## Key Design Decisions

1. **API-First Architecture**: Backend serves both web and mobile
2. **Docker-Based Backend**: Portable, can migrate to any cloud provider
3. **CDN for Frontend**: Vercel provides global distribution for fast loading
4. **Supabase Auth**: Works seamlessly for web and mobile
5. **JWT Tokens**: Standard authentication for all clients
6. **RESTful API**: Simple, predictable endpoints
7. **CORS Configuration**: API configured for production domains
8. **Managed Services**: Reduces operational overhead

## Deployment Flow

### Request Flow (Production)

1. **User visits** `https://health-wellbeing-frontend.vercel.app`
2. **Vercel CDN** serves React app from nearest edge location
3. **User interacts** with form, submits data
4. **React app** sends API request to `https://health-wellbeing-api.fly.dev`
5. **Fly.io** routes request to FastAPI container
6. **FastAPI** processes request, validates data
7. **FastAPI** queries Supabase database
8. **Supabase** returns data
9. **FastAPI** sends JSON response back
10. **React app** updates UI with response

### Data Flow

```
User Input → Vercel (Frontend) → Fly.io (Backend) → Supabase (Database)
                ↓                      ↓                    ↓
            React App            FastAPI/Python        PostgreSQL
            (Static CDN)         (Docker Container)    (Managed)
```

## Mobile Compatibility

The current API is already mobile-friendly:
- ✅ REST endpoints (works with React Native fetch/axios)
- ✅ JSON responses
- ✅ JWT authentication ready
- ✅ CORS configurable for mobile app domains

## Infrastructure Components Explained

### Vercel (Frontend Hosting)

**What it does:**
- Hosts and serves the React frontend application
- Provides global CDN for fast content delivery
- Handles automatic SSL certificates
- Enables instant deployments from Git

**Why Vercel:**
- Optimized specifically for React/Next.js
- Global edge network (fast worldwide)
- Automatic builds and deployments
- Excellent free tier
- Zero configuration needed

**Production URL:** `https://health-wellbeing-frontend.vercel.app`

### Fly.io (Backend Hosting)

**What it does:**
- Hosts the FastAPI backend in Docker containers
- Provides auto-scaling based on traffic
- Handles load balancing and routing
- Manages SSL certificates automatically

**Why Fly.io:**
- Docker-native (fully portable)
- Cost-effective scaling
- Global edge network
- Simple deployment process
- No vendor lock-in

**Production URL:** `https://health-wellbeing-api.fly.dev`

### Supabase (Database)

**What it does:**
- Provides managed PostgreSQL database
- Handles authentication (when enabled)
- Manages backups and security
- Provides real-time capabilities

**Why Supabase:**
- Fully managed (no database admin needed)
- Built-in authentication
- Automatic backups
- Cost-effective
- Developer-friendly

**Connection:** Managed through Supabase dashboard

## Next Steps for Mobile

1. Create React Native app structure
2. Use same API endpoints (`https://health-wellbeing-api.fly.dev`)
3. Implement Supabase Auth in React Native
4. Share API client code between web and mobile
5. Deploy mobile app to App Store / Google Play

**Key Point:** Mobile app will use the same Fly.io backend - no changes needed!