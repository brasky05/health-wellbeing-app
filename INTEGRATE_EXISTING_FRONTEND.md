# Integrating Your Existing Frontend - Guide

## Overview

You have an existing frontend in a GitHub repo, and you want to:
1. Use this production-ready backend (FastAPI + Fly.io + Supabase)
2. Connect your existing frontend to it
3. Get everything production-ready

## Step-by-Step Integration Plan

### Step 1: Understand What You Have

**Your Existing Frontend:**
- Location: Your GitHub repo
- Technology: (React? Vue? Angular? Other?)
- Current state: "Most of the front end built out"

**This Template Provides:**
- ✅ Production backend (FastAPI on Fly.io)
- ✅ Database setup (Supabase)
- ✅ API endpoints ready
- ✅ Example React frontend (for reference)

### Step 2: Compare Your Frontend vs Template Frontend

**What to Check:**

1. **Technology Stack**
   - Is your frontend React? (Template is React)
   - If different, you'll need to adapt API calls

2. **API Integration**
   - How does your frontend currently call APIs?
   - Does it use axios, fetch, or another library?
   - What API endpoints does it expect?

3. **Data Models**
   - What data structure does your frontend expect?
   - Does it match our API response format?

4. **Environment Configuration**
   - Does your frontend use environment variables?
   - Where does it get the API URL from?

### Step 3: API Compatibility Check

**Our Backend Endpoints:**
```
POST   /api/v1/health-parameters
GET    /api/v1/health-parameters
POST   /api/v1/journal-entries
GET    /api/v1/journal-entries
POST   /api/v1/entries
GET    /api/v1/entries
GET    /health
```

**Response Format:**
```json
{
  "success": true,
  "data": {
    "items": [...],
    "count": 10
  }
}
```

**Questions to Answer:**
- Does your frontend expect different endpoints?
- Does it expect a different response format?
- Can we adapt your frontend or the backend?

### Step 4: Integration Approaches

#### Option A: Adapt Your Frontend (Recommended)

**If your frontend is React:**
1. Clone your existing frontend repo
2. Update API URLs to point to production backend
3. Adapt API calls to match our endpoints
4. Test locally
5. Deploy to Vercel

**If your frontend is different (Vue, Angular, etc.):**
1. Same process, just different framework
2. API calls are framework-agnostic (HTTP is HTTP)
3. Main work is updating URLs and response handling

#### Option B: Adapt the Backend

**If your frontend expects different endpoints:**
1. Add new endpoints to `main_prod.py` that match your frontend
2. Keep existing endpoints for backward compatibility
3. Gradually migrate to standard endpoints

**If your frontend expects different response format:**
1. Add response transformation in backend
2. Or create adapter endpoints
3. Or update frontend (usually easier)

### Step 5: Detailed Integration Steps

#### 5.1: Clone Your Existing Frontend

```bash
# Clone your existing frontend repo
git clone https://github.com/yourusername/your-frontend-repo.git
cd your-frontend-repo
```

#### 5.2: Identify API Integration Points

**Find where your frontend makes API calls:**
```bash
# Search for API calls
grep -r "fetch\|axios\|api" src/
grep -r "http://\|https://" src/
```

**Common patterns to look for:**
- `axios.get('/api/...')`
- `fetch('/api/...')`
- Environment variables like `API_URL`
- Config files with API endpoints

#### 5.3: Update API Configuration

**Create/Update `.env.production`:**
```bash
# Point to your production backend
REACT_APP_API_URL=https://health-wellbeing-api.fly.dev
```

**Or if using different framework:**
```bash
# Vue, Angular, etc.
VUE_APP_API_URL=https://health-wellbeing-api.fly.dev
NG_API_URL=https://health-wellbeing-api.fly.dev
```

#### 5.4: Update API Calls

**Example: If your frontend has:**
```javascript
// Old
const response = await fetch('http://localhost:8000/api/health-data');
```

**Update to:**
```javascript
// New
const API_URL = process.env.REACT_APP_API_URL || 'https://health-wellbeing-api.fly.dev';
const response = await fetch(`${API_URL}/api/v1/health-parameters`);
```

#### 5.5: Adapt Response Handling

**If your frontend expects:**
```javascript
// Old format
const data = response.data; // Direct array
```

**But our API returns:**
```javascript
// New format
const result = await response.json();
const data = result.data.items; // Nested structure
```

**Update your code:**
```javascript
const response = await fetch(`${API_URL}/api/v1/health-parameters`);
const result = await response.json();
if (result.success) {
  const data = result.data.items || result.data; // Handle both formats
  // Use data...
}
```

#### 5.6: Test Locally

```bash
# Start your frontend locally
npm start  # or yarn start, etc.

# Make sure backend is running (or use production)
# Test all features
```

#### 5.7: Deploy to Vercel

```bash
# Install Vercel CLI (if not already)
npm install -g vercel

# Deploy
vercel --prod
```

### Step 6: Backend Adaptations (If Needed)

**If your frontend needs different endpoints:**

**Add to `backend/main_prod.py`:**
```python
# Your custom endpoint
@app.get("/api/your-custom-endpoint")
async def your_custom_endpoint():
    # Adapt our data to your format
    result = supabase.table("health_parameters").select("*").execute()
    # Transform to your expected format
    return {"your_format": result.data}
```

**Or add endpoint aliases:**
```python
# Map your old endpoints to new ones
@app.get("/api/health-data")  # Your frontend expects this
async def health_data_legacy():
    # Call our standard endpoint
    result = await get_health_parameters(50, 0, None)
    # Transform response
    return {"data": result.data.get("items", [])}
```

### Step 7: Data Model Mapping

**If your frontend uses different field names:**

**Option 1: Transform in Frontend**
```javascript
// Map our fields to your expected fields
const mappedData = data.map(item => ({
  yourFieldName: item.blood_pressure_systolic,
  // ... other mappings
}));
```

**Option 2: Transform in Backend**
```python
# Add transformation endpoint
@app.get("/api/v1/health-parameters-formatted")
async def get_health_parameters_formatted():
    result = await get_health_parameters(50, 0, None)
    # Transform to your format
    formatted = [transform_item(item) for item in result.data["items"]]
    return {"data": formatted}
```

### Step 8: Authentication (If Your Frontend Has It)

**If your frontend already has authentication:**
- Check if it's compatible with Supabase Auth
- Or keep your auth and add Supabase Auth later
- Or migrate to Supabase Auth

**If your frontend doesn't have authentication:**
- Add Supabase Auth (we can help with this)
- Use the same auth for web and mobile

## Common Integration Scenarios

### Scenario 1: Your Frontend is React

**Easiest integration:**
1. Copy API integration code from template
2. Update your components to use new API
3. Test and deploy

**Time: 1-2 days**

### Scenario 2: Your Frontend is Different Framework

**Still straightforward:**
1. API calls are framework-agnostic
2. Update HTTP client configuration
3. Adapt response handling
4. Test and deploy

**Time: 2-3 days**

### Scenario 3: Your Frontend Expects Different API

**Two options:**
1. **Adapt backend** - Add endpoints that match your frontend
2. **Adapt frontend** - Update to use our endpoints

**Recommendation:** Usually easier to adapt frontend (1-2 days) than backend (unless you have many endpoints)

**Time: 1-3 days depending on approach**

### Scenario 4: Your Frontend Has Different Data Structure

**Options:**
1. Add transformation layer in frontend
2. Add transformation endpoints in backend
3. Update database schema (if needed)

**Time: 1-2 days**

## Checklist for Integration

### Pre-Integration
- [ ] Review your existing frontend code
- [ ] Identify all API calls
- [ ] Document expected data formats
- [ ] List any authentication requirements

### Integration
- [ ] Update API URLs to production backend
- [ ] Adapt API calls to match our endpoints
- [ ] Update response handling
- [ ] Test locally with production backend
- [ ] Fix any compatibility issues

### Deployment
- [ ] Set environment variables in Vercel
- [ ] Deploy to Vercel
- [ ] Test production deployment
- [ ] Verify CORS settings
- [ ] Test all features end-to-end

## Questions to Answer Before Starting

1. **What framework is your frontend?** (React, Vue, Angular, etc.)
2. **What API endpoints does it currently use?**
3. **What data format does it expect?**
4. **Does it have authentication?** (What kind?)
5. **How is it currently deployed?** (If at all)
6. **What features are already built?**
7. **What still needs to be built?**

## Next Steps

1. **Share your frontend repo** (or key files) so we can analyze
2. **Identify integration points** - where API calls happen
3. **Create integration plan** - specific to your code
4. **Execute integration** - step by step
5. **Test and deploy** - verify everything works

## Support

Once you share your frontend code (or describe it), I can:
- Create specific integration steps
- Identify exact changes needed
- Provide code examples for your framework
- Help with testing and deployment

---

**Ready to integrate? Share your frontend repo or key files, and we'll create a specific integration plan!**
