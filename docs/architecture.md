# Arquitetura do Sistema

## 🏗️ Visão Geral da Arquitetura

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Interface                           │
│                    (Web Dashboard, API)                         │
└──────────────────────────────┬──────────────────────────────────┘
                               │
┌──────────────────────────────┴──────────────────────────────────┐
│                    API Gateway / FastAPI                        │
├──────────────────────────────────────────────────────────────────┤
│  • Authentication & Authorization                               │
│  • Rate Limiting                                                 │
│  • Request Validation                                            │
└──────────────────────────────┬──────────────────────────────────┘
                               │
         ┌─────────────────────┼─────────────────────┐
         │                     │                     │
         ▼                     ▼                     ▼
    ┌─────────┐         ┌─────────┐         ┌─────────┐
    │ Metrics │         │ Analysis│         │ Events  │
    │ Service │         │ Service │         │ Service │
    └────┬────┘         └────┬────┘         └────┬────┘
         │                   │                   │
         └───────────────────┼───────────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼
    ┌─────────────┐  ┌──────────────┐  ┌──────────────┐
    │ PostgreSQL  │  │ Redis Cache  │  │ InfluxDB/    │
    │ (Relational)│  │              │  │ TimescaleDB  │
    └─────────────┘  └──────────────┘  │ (Time Series)│
                                        └──────────────┘
         │
         └─────────────────────────────────────────┐
                                                   │
         ┌─────────────────────────────────────────┴─────────────┐
         │                                                       │
         ▼                                                       ▼
    ┌──────────────┐                                   ┌──────────────┐
    │ Message Queue│                                   │ JIRA Cloud / │
    │ (RabbitMQ)   │                                   │ Server API   │
    └──────────────┘                                   └──────────────┘
         │
         ▼
    ┌──────────────┐
    │ Celery Tasks │
    │ (Workers)    │
    └──────────────┘
```

## 📦 Componentes Principais

### 1. API Gateway (FastAPI)
**Responsabilidade**: Interface HTTP, autenticação, roteamento
**Componentes**:
- `routes/` - Endpoints HTTP
- `middleware/` - Auth, CORS, logging
- `schemas/` - Validação Pydantic

### 2. JIRA Connector
**Responsabilidade**: Integração com JIRA API
**Componentes**:
- `jira_client.py` - Cliente JIRA
- `webhooks.py` - Receber eventos em tempo real
- `models/` - Conversão de dados JIRA

**Fluxo**:
```
Webhook Event → Parser → Validation → Event Queue → Workers
```

### 3. Metrics Service
**Responsabilidade**: Cálculo de Lead Time, Cycle Time, etc.
**Componentes**:
- `metrics_calculator.py` - Cálculos core
- `sla_checker.py` - Validação SLA
- `aggregators.py` - Agregação por equipa/dev

### 4. Analysis Service
**Responsabilidade**: Identificação de gargalos, tendências
**Componentes**:
- `bottleneck_analyzer.py` - Análise de gargalos
- `trend_analyzer.py` - Tendências históricas
- `anomaly_detector.py` - Detecção de anomalias

### 5. Storage Layer
**PostgreSQL**: Dados relacionais
- Tasks
- Transitions
- Users
- Teams

**InfluxDB/TimescaleDB**: Time-series
- Métricas por hora
- Trends

**Redis**: Cache
- Session data
- Computed metrics
- Rate limiting

### 6. Task Queue (Celery)
**Responsabilidade**: Processamento assíncrono
**Tarefas**:
- Historical data sync
- Metric calculation
- Report generation
- Webhook retries

## 🔄 Fluxos de Dados

### Fluxo 1: Webhook em Tempo Real

```
JIRA Webhook
    │
    ▼
POST /webhooks/jira
    │
    ▼
Validate Signature
    │
    ▼
Parse Event
    │
    ▼
Create Transition Event
    │
    ▼
Enqueue Task
    │
    ├─→ Calculate Metrics
    ├─→ Check SLA
    ├─→ Update Cache
    └─→ Publish to Dashboard
```

### Fluxo 2: Relatório Agendado

```
Scheduled Trigger (Celery Beat)
    │
    ▼
Fetch Data from DB
    │
    ├─→ Metrics Calculation
    ├─→ Aggregation
    ├─→ Chart Generation
    └─→ Email/Slack Notification
```

### Fluxo 3: Dashboard Query

```
GET /api/metrics?team=backend&period=week
    │
    ▼
Check Cache (Redis)
    │
    ├─ HIT ──→ Return Cached
    │
    └─ MISS
        │
        ▼
    Query InfluxDB
        │
        ▼
    Cache Result
        │
        ▼
    Return to Client
```

## 🗄️ Estrutura de Banco de Dados

### Schema PostgreSQL

```sql
-- Tabelas principais
CREATE TABLE tasks (
    id VARCHAR PRIMARY KEY,
    project_id VARCHAR,
    summary TEXT,
    type VARCHAR,
    priority VARCHAR,
    creator_id VARCHAR,
    assignee_id VARCHAR,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    resolved_at TIMESTAMP
);

CREATE TABLE transitions (
    id UUID PRIMARY KEY,
    task_id VARCHAR REFERENCES tasks(id),
    from_status VARCHAR,
    to_status VARCHAR,
    timestamp TIMESTAMP,
    user_id VARCHAR,
    duration_seconds INTEGER
);

CREATE TABLE metrics (
    id UUID PRIMARY KEY,
    task_id VARCHAR REFERENCES tasks(id),
    lead_time_hours FLOAT,
    cycle_time_hours FLOAT,
    blocked_time_hours FLOAT,
    transition_count INTEGER,
    sla_met BOOLEAN,
    calculated_at TIMESTAMP
);

CREATE TABLE teams (
    id UUID PRIMARY KEY,
    name VARCHAR UNIQUE,
    members TEXT[], -- JSON array of user IDs
    created_at TIMESTAMP
);

-- Índices para performance
CREATE INDEX idx_transitions_task_id ON transitions(task_id);
CREATE INDEX idx_transitions_timestamp ON transitions(timestamp);
CREATE INDEX idx_metrics_task_id ON metrics(task_id);
CREATE INDEX idx_metrics_calculated_at ON metrics(calculated_at);
```

## 🔐 Segurança

### Autenticação
- JWT tokens para API
- API Token para JIRA

### Autorização
- Role-based access control (RBAC)
- Roles: Admin, Manager, Developer, Viewer

### Encriptação
- HTTPS/TLS para todas as comunicações
- Credenciais armazenadas com encryption at rest

### Rate Limiting
- 1000 requests/hora por utilizador
- 10000 requests/hora por API key

## 📊 Performance & Escalabilidade

### Caching Strategy
- Redis para resultados computados
- TTL: 1 hora para métricas
- Invalidation on new transition

### Database Optimization
- Índices em campos frequently queried
- Partitionamento de transitions (by month)
- Archive old data (> 1 year)

### Async Processing
- Heavy computations via Celery
- Webhook processing immediate
- Report generation overnight

## 🚀 Deployment

### Development
```
docker-compose up
```

### Production
```
Kubernetes deployment com:
- API replicas: 3
- Worker replicas: 2
- PostgreSQL managed
- Redis managed
```

## 📈 Monitoramento

### Métricas
- API response time
- Task queue depth
- Database connection pool
- Error rates

### Alertas
- SLA breaches
- High queue depth (> 1000 tasks)
- Database connection errors
- API latency > 1s

### Logging
- Structured JSON logging
- Centralized (ELK Stack)
- Log retention: 30 dias

## 🔄 CI/CD Pipeline

```
Push to main
    │
    ▼
Run Tests
    │
    ▼
Build Docker Image
    │
    ▼
Push to Registry
    │
    ▼
Deploy to Staging
    │
    ▼
Integration Tests
    │
    ▼
Deploy to Production
```
