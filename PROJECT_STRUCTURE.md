# Project Structure

## Directory Layout

```
Trading_Bot/Bot
│
├── backend/                          # Python FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                  # FastAPI app creation
│   │   ├── logger.py                # Logging configuration
│   │   ├── exceptions.py            # Custom exceptions
│   │   │
│   │   ├── config/                  # Configuration module
│   │   │   ├── __init__.py
│   │   │   └── settings.py          # Pydantic settings
│   │   │
│   │   ├── models/                  # Data models
│   │   │   ├── __init__.py
│   │   │   ├── domain.py            # Domain models (Order, Position, Account)
│   │   │   ├── requests.py          # Request DTOs
│   │   │   └── responses.py         # Response DTOs
│   │   │
│   │   ├── api/                     # API Routes (Presentation Layer)
│   │   │   ├── __init__.py
│   │   │   ├── orders.py            # Order management endpoints
│   │   │   ├── account.py           # Account endpoints
│   │   │   └── health.py            # Health check endpoints
│   │   │
│   │   ├── services/                # Business Logic (Application Layer)
│   │   │   ├── __init__.py
│   │   │   ├── order_service.py     # Order operations
│   │   │   └── account_service.py   # Account operations
│   │   │
│   │   ├── infrastructure/          # External Integrations (Infrastructure Layer)
│   │   │   ├── __init__.py
│   │   │   └── binance_client.py    # Binance API wrapper
│   │   │
│   │   └── middleware/              # Middleware
│   │       ├── __init__.py
│   │       └── error_handler.py     # Global error handling
│   │
│   ├── main.py                      # Entry point
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment template
│   └── logs/                        # Log files (created at runtime)
│
├── frontend/                         # Next.js TypeScript Frontend
│   ├── app/                         # Next.js App Router
│   │   ├── page.tsx                 # Home page (dashboard)
│   │   ├── layout.tsx               # Root layout
│   │   ├── orders/                  # Orders page (future)
│   │   ├── positions/               # Positions page (future)
│   │   └── account/                 # Account page (future)
│   │
│   ├── components/                  # React Components
│   │   ├── Layout.tsx               # Main layout wrapper
│   │   ├── OrderForm.tsx            # Order creation form
│   │   ├── OpenOrdersList.tsx       # Open orders table
│   │   └── AccountSummary.tsx       # Account stats cards
│   │
│   ├── hooks/                       # Custom React Hooks
│   │   └── useTrading.ts            # Trading operations hooks
│   │
│   ├── services/                    # API Service Layer
│   │   └── api.ts                   # Binance API client
│   │
│   ├── types/                       # TypeScript Types
│   │   └── trading.ts               # Trading domain types
│   │
│   ├── styles/                      # Global Styles
│   │   └── globals.css              # CSS utilities & styles
│   │
│   ├── providers/                   # React Providers
│   │   └── ReactQueryProvider.tsx   # TanStack Query setup
│   │
│   ├── package.json                 # NPM dependencies
│   ├── tsconfig.json                # TypeScript config
│   ├── next.config.js               # Next.js config
│   ├── tailwind.config.js           # Tailwind CSS config
│   └── postcss.config.js            # PostCSS config
│
├── .env.example                      # Environment variables template
├── Dockerfile                        # Docker image definition
├── docker-compose.yml               # Multi-container setup
│
├── README.md                         # Main documentation
├── API_SPEC.md                       # API specification
├── ARCHITECTURE.md                   # Architecture guide
└── PROJECT_STRUCTURE.md             # This file
```

## File Descriptions

### Backend Files

#### Core Application
- **main.py**: Uvicorn entry point and FastAPI server startup
- **app/main.py**: FastAPI application factory and router setup
- **app/logger.py**: JSON and text logging configuration
- **app/exceptions.py**: Custom exception hierarchy

#### Configuration
- **app/config/settings.py**: Pydantic settings for environment variables
- **.env.example**: Template for environment configuration
- **.env**: (Local only, not in version control) Actual configuration

#### Models
- **app/models/domain.py**: Core business models (Order, Position, Account)
- **app/models/requests.py**: Request validation models
- **app/models/responses.py**: Response serialization models

#### Layers
- **app/api/**: Presentation layer - HTTP routes
  - `orders.py`: POST/DELETE order endpoints
  - `account.py`: GET account & position endpoints
  - `health.py`: Health check endpoints
  
- **app/services/**: Application layer - Business logic
  - `order_service.py`: Order operations and validation
  - `account_service.py`: Account and position operations

- **app/infrastructure/**: Infrastructure layer - External integrations
  - `binance_client.py`: Async Binance Futures API wrapper

#### Middleware
- **app/middleware/error_handler.py**: Global error handling and formatting

#### Development
- **requirements.txt**: Python package dependencies
- **Dockerfile**: Container image definition
- **docker-compose.yml**: Local development environment

### Frontend Files

#### Pages & Layout
- **app/layout.tsx**: Root layout with sidebar navigation
- **app/page.tsx**: Dashboard/home page
- **app/orders/**: Orders management pages (expandable)
- **app/positions/**: Position tracking pages (expandable)
- **app/account/**: Account details pages (expandable)

#### Components
- **components/Layout.tsx**: Main sidebar and navigation
- **components/OrderForm.tsx**: Order creation form
- **components/OpenOrdersList.tsx**: Open orders table with cancel
- **components/AccountSummary.tsx**: Balance and P&L cards

#### Hooks & Services
- **hooks/useTrading.ts**: Custom React Query hooks for API operations
- **services/api.ts**: Axios-based API client

#### Types & Styles
- **types/trading.ts**: TypeScript interfaces for trading domain
- **styles/globals.css**: Global CSS utilities and component styles
- **providers/ReactQueryProvider.tsx**: TanStack Query setup

#### Configuration
- **package.json**: npm dependencies and scripts
- **tsconfig.json**: TypeScript compiler options
- **next.config.js**: Next.js build configuration
- **tailwind.config.js**: Tailwind CSS customization
- **postcss.config.js**: PostCSS plugins

## Dependencies Overview

### Backend Dependencies
```python
fastapi==0.104.1           # Web framework
uvicorn[standard]==0.24.0  # ASGI server
pydantic==2.5.0            # Data validation
pydantic-settings==2.1.0   # Settings management
httpx==0.25.2              # Async HTTP client
python-dotenv==1.0.0       # Environment loading
pymongo==4.6.0             # MongoDB driver
```

### Frontend Dependencies
```json
{
  "next": "14.0.4",
  "react": "18.2.0",
  "typescript": "5.3.3",
  "@tanstack/react-query": "^5.28.0",
  "axios": "^1.6.5",
  "tailwindcss": "3.4.1",
  "react-hook-form": "^7.49.0"
}
```

## Environment Variables

### Backend (.env)
```env
# Application
DEBUG=false
API_HOST=0.0.0.0
API_PORT=8000
ENVIRONMENT=testnet

# Binance API
BINANCE_API_KEY=your_key_here
BINANCE_SECRET_KEY=your_secret_here

# Logging & Database
LOG_LEVEL=INFO
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=trading_bot

# Limits & Timeouts
RATE_LIMIT_ORDERS_PER_MINUTE=100
BINANCE_REQUEST_TIMEOUT=30
MAX_RETRIES=3
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Development Workflow

### 1. Starting Services

**Backend**:
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Configure with API keys
python main.py
```

**Frontend**:
```bash
cd frontend
npm install
npm run dev
```

**Database**:
```bash
docker run -d -p 27017:27017 mongo:7.0
```

### 2. Development URLs
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **Frontend**: http://localhost:3000
- **MongoDB**: localhost:27017

### 3. Common Commands

**Backend**:
```bash
# Test specific endpoint
curl http://localhost:8000/health

# View logs
tail -f logs/trading_bot.log

# Type checking
mypy app/
```

**Frontend**:
```bash
# Build for production
npm run build

# Type checking
npm run type-check

# Linting
npm run lint
```

## Production Deployment

### Render Backend Deployment
1. Push code to GitHub
2. Connect repository to Render
3. Set build command: `pip install -r backend/requirements.txt`
4. Set start command: `cd backend && uvicorn main:app --host 0.0.0.0 --port 8000`
5. Add environment variables

### Vercel Frontend Deployment
1. Connect GitHub repository
2. Set root directory to `frontend`
3. Configure `NEXT_PUBLIC_API_URL` variable
4. Deploy

### Docker Deployment
```bash
# Single command to run all services
docker-compose up -d
```

## Testing Structure (Future)

```
backend/
└── tests/
    ├── unit/
    │   ├── test_order_service.py
    │   └── test_account_service.py
    └── integration/
        └── test_binance_client.py

frontend/
└── __tests__/
    ├── components/
    │   └── OrderForm.test.tsx
    └── hooks/
        └── useTrading.test.ts
```

## CI/CD Pipeline (Future)

```yaml
GitHub Actions
├── Backend Tests
│   ├── Unit tests
│   ├── Integration tests
│   └── Type checking
├── Frontend Tests
│   ├── Component tests
│   ├── E2E tests
│   └── Type checking
└── Deploy
    ├── Push to Render
    └── Push to Vercel
```

---

**Last Updated**: February 2024  
**Version**: 1.0.0
