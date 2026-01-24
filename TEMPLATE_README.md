# Health & Well-being Journal - Production Template

## 🎯 Purpose

This is a **production-ready template** for a health and well-being journal application that works on:
- ✅ **Desktop Web** (React)
- ✅ **Mobile iOS** (React Native - ready to implement)
- ✅ **Mobile Android** (React Native - ready to implement)

## 🏗️ Architecture

```
┌──────────────┐  ┌──────────────┐
│  React Web   │  │ React Native │
│  (Desktop)   │  │   (Mobile)   │
└──────┬───────┘  └──────┬───────┘
       │                 │
       └────────┬────────┘
                │
       ┌────────▼────────┐
       │  FastAPI Backend │
       │   (REST API)     │
       └────────┬────────┘
                │
       ┌────────▼────────┐
       │    Supabase     │
       │ (PostgreSQL +   │
       │    Auth)        │
       └─────────────────┘
```

## 📁 Project Structure

```
SupaBase_Example/
├── backend/                 # FastAPI backend
│   ├── main.py             # Current development version
│   ├── main_prod.py        # Production-ready version
│   ├── config.py           # Configuration management
│   ├── requirements.txt    # Python dependencies
│   ├── supabase_schema.sql # Database schema
│   └── .env                # Environment variables
│
├── frontend/               # React web app
│   ├── src/
│   ├── public/
│   └── package.json
│
├── ARCHITECTURE.md         # Architecture overview
├── PRODUCTION_GUIDE.md     # Detailed production guide
├── DEPLOYMENT.md           # Deployment instructions
└── TEMPLATE_README.md      # This file
```

## 🚀 Quick Start

### Development

1. **Backend:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

2. **Frontend:**
   ```bash
   cd frontend
   npm install
   npm start
   ```

3. **Database:**
   - Run `backend/supabase_schema.sql` in Supabase SQL Editor

### Production

1. **Use `main_prod.py`** instead of `main.py`
2. **Set environment variables** (see `.env.production.example`)
3. **Deploy** using instructions in `DEPLOYMENT.md`

## 🔑 Key Features

### Backend (FastAPI)
- ✅ RESTful API endpoints
- ✅ Mobile & Desktop compatible
- ✅ Authentication ready (Supabase Auth)
- ✅ Error handling & logging
- ✅ Health checks
- ✅ CORS configured
- ✅ Production-ready configuration

### Frontend (React)
- ✅ Health parameters form
- ✅ Journal entry form
- ✅ History view
- ✅ Responsive design
- ✅ Error handling

### Database (Supabase)
- ✅ PostgreSQL database
- ✅ Row Level Security (RLS)
- ✅ Authentication ready
- ✅ Managed backups

## 📱 Mobile App (Future)

When ready to add mobile:

1. **Create React Native app:**
   ```bash
   npx react-native init HealthApp
   ```

2. **Use same API endpoints:**
   - `/api/v1/health-parameters`
   - `/api/v1/journal-entries`
   - Same authentication (Supabase Auth)

3. **Share API client:**
   - Same data models
   - Same authentication flow
   - Same error handling

## 🔒 Security

- Environment variables for secrets
- CORS configured for specific domains
- RLS policies in database
- JWT authentication ready
- HTTPS in production

## 📊 API Endpoints

### Health Parameters
- `POST /api/v1/health-parameters` - Create entry
- `GET /api/v1/health-parameters` - List entries

### Journal Entries
- `POST /api/v1/journal-entries` - Create entry
- `GET /api/v1/journal-entries` - List entries

### Combined
- `POST /api/v1/entries` - Create both

### System
- `GET /health` - Health check
- `GET /` - API info

## 🛠️ Development vs Production

| Feature | Development | Production |
|---------|------------|------------|
| API File | `main.py` | `main_prod.py` |
| CORS | Localhost | Production domains |
| Docs | Enabled | Disabled |
| Logging | Console | File + Console |
| Error Details | Full | Sanitized |
| Auth | Optional | Required |

## 📝 Next Steps

1. **Review** `PRODUCTION_GUIDE.md` for detailed setup
2. **Choose** deployment platform (Railway, Render, Vercel)
3. **Configure** environment variables
4. **Deploy** backend and frontend
5. **Test** end-to-end
6. **Add** mobile app when ready

## 🎓 Learning Resources

- FastAPI: https://fastapi.tiangolo.com
- Supabase: https://supabase.com/docs
- React: https://react.dev
- React Native: https://reactnative.dev

## 📄 License

Template for building production applications.

## 🤝 Support

This is a template. Customize for your needs:
- Add features
- Modify data models
- Add authentication
- Deploy to your platform

---

**Ready to deploy?** See `DEPLOYMENT.md` for step-by-step instructions!
