# Production Architecture - Mobile & Desktop Template

## Architecture Overview

```
┌─────────────────┐     ┌─────────────────┐
│   Mobile App    │     │  Desktop Web    │
│   (iOS/React    │     │  (React Web)    │
│    Native)      │     │                 │
└────────┬────────┘     └────────┬────────┘
         │                       │
         └───────────┬───────────┘
                     │
         ┌───────────▼───────────┐
         │   FastAPI Backend      │
         │   (REST API)           │
         └───────────┬───────────┘
                     │
         ┌───────────▼───────────┐
         │   Supabase            │
         │   (PostgreSQL + Auth) │
         └───────────────────────┘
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

### Infrastructure
- **Backend Hosting**: Railway, Render, or AWS
- **Frontend Web**: Vercel, Netlify
- **Mobile**: App Store / TestFlight (iOS)
- **Database**: Supabase (managed PostgreSQL)

## Key Design Decisions

1. **API-First Architecture**: Backend serves both web and mobile
2. **Supabase Auth**: Works seamlessly for web and mobile
3. **JWT Tokens**: Standard authentication for all clients
4. **RESTful API**: Simple, predictable endpoints
5. **CORS + Mobile**: API configured for both web and mobile clients

## Mobile Compatibility

The current API is already mobile-friendly:
- ✅ REST endpoints (works with React Native fetch/axios)
- ✅ JSON responses
- ✅ JWT authentication ready
- ✅ CORS configurable for mobile app domains

## Next Steps for Mobile

1. Create React Native app structure
2. Use same API endpoints
3. Implement Supabase Auth in React Native
4. Share API client code between web and mobile
