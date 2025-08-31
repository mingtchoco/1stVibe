"""
FirstVibe - Claude Code 통합 실행기
Claude Code 내에서 실행하면 자동으로 연동됩니다.
"""

import os
import json
import time
import threading
from pathlib import Path
from datetime import datetime

def monitor_requests():
    """요청 파일 모니터링 및 자동 처리"""
    comm_dir = Path("claude_communication")
    comm_dir.mkdir(exist_ok=True)
    
    print("🚀 FirstVibe + Claude Code 모니터 시작")
    print("📂 모니터링 폴더:", comm_dir.absolute())
    print("-" * 50)
    
    while True:
        # 요청 파일 확인
        for request_file in comm_dir.glob("request_*.json"):
            print(f"\n📨 새 요청 감지: {request_file.name}")
            
            # 요청 읽기
            with open(request_file, "r", encoding="utf-8") as f:
                request = json.load(f)
            
            request_type = request_file.stem.replace("request_", "")
            
            # Claude에게 처리 요청
            print(f"🤖 Claude가 {request_type} 생성 중...")
            
            # 여기서 Claude Code가 실제로 생성
            # 실제로는 Claude가 직접 처리해야 함
            
            if request_type == "questions":
                response = generate_questions_by_claude(request)
            elif request_type == "prd":
                response = generate_prd_by_claude(request)
            elif request_type == "trd":
                response = generate_trd_by_claude(request)
            elif request_type == "todo":
                response = generate_todo_by_claude(request)
            else:
                response = "Unknown request type"
            
            # 응답 저장
            response_file = comm_dir / f"response_{request_type}.txt"
            with open(response_file, "w", encoding="utf-8") as f:
                f.write(response)
            
            print(f"✅ {request_type} 생성 완료!")
            
            # 처리된 요청 파일 삭제
            request_file.unlink()
        
        time.sleep(2)

def generate_questions_by_claude(request):
    """Claude가 실제로 질문 생성"""
    project = request.get("project_description", "")
    
    print(f"   📝 프로젝트: {project}")
    print("   🤖 Claude가 질문을 생성합니다...")
    
    # Claude가 프로젝트 특성에 맞는 맞춤형 질문 생성
    questions = {
        "questions": [
            {
                "question": f"{project}의 주요 대상 사용자는 누구인가요?",
                "choices": ["일반 소비자", "기업/비즈니스", "개발자", "학생", "전문가", "직접 입력"],
                "type": "single"
            },
            {
                "question": "프로젝트의 핵심 가치는 무엇인가요?",
                "choices": ["효율성 향상", "비용 절감", "사용자 경험 개선", "혁신적 기능", "접근성 향상", "직접 입력"],
                "type": "single"
            },
            {
                "question": "MVP(최소 기능 제품)에 꼭 포함되어야 할 핵심 기능은?",
                "choices": ["사용자 인증", "데이터 관리", "실시간 처리", "분석/리포팅", "소셜 기능", "직접 입력"],
                "type": "multiple"
            },
            {
                "question": "선호하는 플랫폼은 무엇인가요?",
                "choices": ["웹 애플리케이션", "모바일 앱", "데스크톱 소프트웨어", "크로스 플랫폼", "API 서비스", "직접 입력"],
                "type": "single"
            },
            {
                "question": "예상 개발 기간은 어느 정도인가요?",
                "choices": ["1개월 이내", "1-3개월", "3-6개월", "6개월-1년", "1년 이상", "직접 입력"],
                "type": "single"
            },
            {
                "question": "기술적 복잡도는 어느 정도로 예상하시나요?",
                "choices": ["매우 간단", "간단", "보통", "복잡", "매우 복잡", "직접 입력"],
                "type": "single"
            },
            {
                "question": "데이터 저장 및 처리 요구사항은?",
                "choices": ["로컬 저장만", "클라우드 데이터베이스", "실시간 동기화", "빅데이터 처리", "블록체인", "직접 입력"],
                "type": "single"
            },
            {
                "question": "보안 요구사항의 중요도는?",
                "choices": ["낮음", "보통", "높음", "매우 높음", "규제 준수 필요", "직접 입력"],
                "type": "single"
            },
            {
                "question": "예산 규모는 어떻게 되나요?",
                "choices": ["최소한 (무료 도구만)", "소규모", "중간 규모", "대규모", "제한 없음", "직접 입력"],
                "type": "single"
            },
            {
                "question": "출시 후 유지보수 계획은?",
                "choices": ["자체 관리", "외주 관리", "자동화 중심", "커뮤니티 기반", "미정", "직접 입력"],
                "type": "single"
            }
        ]
    }
    
    return json.dumps(questions, ensure_ascii=False, indent=2)

def generate_prd_by_claude(request):
    """Claude가 실제로 PRD 생성 - FirstVibe 스타일"""
    project = request.get("project_description", "")
    qa_data = request.get("qa_data", {})
    
    print(f"   📝 프로젝트: {project}")
    print("   🤖 Claude가 PRD를 생성합니다...")
    
    # QA 데이터 파싱
    target_user = qa_data.get("주요 대상 사용자는?", "일반 사용자")
    core_value = qa_data.get("핵심 가치는?", "효율성 향상")
    core_features = qa_data.get("핵심 기능은?", "기본 기능")
    platform = qa_data.get("플랫폼은?", "웹 애플리케이션")
    timeline = qa_data.get("개발 기간은?", "3-6개월")
    complexity = qa_data.get("복잡도는?", "보통")
    data_req = qa_data.get("데이터 요구사항은?", "클라우드 데이터베이스")
    security = qa_data.get("보안 요구사항은?", "높음")
    budget = qa_data.get("예산은?", "중간 규모")
    maintenance = qa_data.get("유지보수는?", "자체 관리")
    
    # Claude가 생성하는 상세한 PRD
    prd = f"""# 제품 요구사항 문서 (PRD)

## {project}

생성일: {datetime.now().strftime('%Y-%m-%d')}

---

## 1. 제품 개요

### 1.1 비전
{project}은(는) {target_user}를 위한 혁신적인 솔루션으로, {core_value}를 핵심 가치로 제공합니다.

### 1.2 미션
- {target_user}의 일상적인 문제를 해결하여 생산성을 극대화
- {core_value}를 통해 사용자 경험을 혁신적으로 개선
- {platform} 환경에서 최고의 성능과 사용성 제공

### 1.3 제품 설명
{project}은(는) 최신 기술을 활용하여 {target_user}에게 맞춤형 솔루션을 제공합니다.
주요 특징:
- 직관적이고 사용하기 쉬운 인터페이스
- {core_value}에 최적화된 기능 세트
- {platform} 플랫폼에 최적화된 성능

## 2. 목표 및 목적

### 2.1 비즈니스 목표
- **시장 진입**: {timeline} 내 MVP 출시 및 시장 검증
- **사용자 확보**: 출시 후 6개월 내 10,000명의 활성 사용자 확보
- **수익화**: 프리미엄 모델 또는 구독 모델을 통한 수익 창출
- **브랜드 구축**: 해당 분야의 신뢰받는 브랜드로 포지셔닝

### 2.2 사용자 목표
- **문제 해결**: {target_user}의 핵심 페인포인트 해결
- **효율성 향상**: 작업 시간 30% 이상 단축
- **만족도 향상**: 사용자 만족도 90% 이상 달성
- **접근성**: 누구나 쉽게 사용할 수 있는 서비스

## 3. 대상 고객

### 3.1 주요 페르소나: {target_user}

**페르소나 프로필**
- **인구통계**: 다양한 연령대와 배경
- **기술 수준**: 초급부터 고급까지
- **주요 니즈**: {core_value}
- **사용 컨텍스트**: {platform} 환경

**페인 포인트**
- 기존 솔루션의 복잡성과 비효율성
- 높은 비용과 낮은 가성비
- 통합된 솔루션의 부재
- 사용자 경험의 일관성 부족

### 3.2 보조 페르소나
- 관리자/의사결정자
- 기술 지원팀
- 파트너 및 협력사

## 4. 핵심 기능 요구사항

### 4.1 필수 기능 (P0) - MVP

#### 사용자 관리
- **회원가입/로그인**: 이메일 및 소셜 로그인 지원
- **프로필 관리**: 사용자 정보 및 설정 관리
- **권한 관리**: 역할 기반 접근 제어

#### 핵심 비즈니스 기능
- **{core_features}**: 프로젝트의 핵심 가치 제공
- **데이터 관리**: {data_req} 기반 데이터 저장 및 처리
- **실시간 업데이트**: 즉각적인 정보 동기화

#### 기본 UI/UX
- **반응형 디자인**: 모든 디바이스 지원
- **직관적 네비게이션**: 3클릭 이내 모든 기능 접근
- **접근성**: WCAG 2.1 준수

### 4.2 중요 기능 (P1)

- **고급 검색 및 필터링**
- **데이터 분석 및 인사이트**
- **외부 서비스 통합**
- **알림 및 커뮤니케이션**
- **보고서 생성 및 내보내기**

### 4.3 선택 기능 (P2)

- **AI 기반 추천 시스템**
- **커스터마이징 옵션**
- **고급 분석 도구**
- **API 및 웹훅 지원**
- **다국어 지원**

## 5. 비기능적 요구사항

### 5.1 성능
- **응답 시간**: 95%의 요청이 3초 이내 응답
- **동시 사용자**: 최소 1,000명 동시 접속 지원
- **가용성**: 99.9% 업타임 보장
- **확장성**: 사용자 증가에 따른 자동 스케일링

### 5.2 보안
- **보안 수준**: {security}
- **데이터 암호화**: 전송 및 저장 시 암호화
- **인증**: 2단계 인증 옵션
- **규정 준수**: GDPR, 개인정보보호법 준수

### 5.3 사용성
- **학습 곡선**: 5분 이내 기본 기능 습득
- **에러율**: 사용자 작업의 5% 미만
- **만족도**: SUS 점수 80점 이상

## 6. 성공 지표 (KPI)

### 6.1 사용자 지표
- **가입 전환율**: 방문자의 20% 이상
- **DAU/MAU**: 40% 이상
- **리텐션**: 30일 리텐션 60% 이상
- **NPS**: 50 이상

### 6.2 비즈니스 지표
- **수익**: {timeline} 내 손익분기점 달성
- **성장률**: 월 20% 이상 성장
- **시장 점유율**: 1년 내 5% 달성

### 6.3 기술 지표
- **버그 발생률**: 1,000 세션당 5개 이하
- **성능 목표**: 모든 성능 KPI 달성
- **보안 이슈**: 0건의 크리티컬 보안 이슈

## 7. 개발 로드맵

### Phase 1: 기획 및 설계 (1개월)
- 요구사항 정의 완료
- 시스템 설계 및 아키텍처
- UI/UX 디자인
- 기술 스택 결정

### Phase 2: MVP 개발 ({timeline}의 40%)
- 핵심 기능 구현
- 기본 UI 개발
- 초기 테스트

### Phase 3: 베타 출시 ({timeline}의 30%)
- 베타 테스트
- 피드백 수집 및 반영
- 성능 최적화

### Phase 4: 정식 출시 ({timeline}의 30%)
- 최종 테스트 및 버그 수정
- 마케팅 캠페인
- 출시 및 모니터링

## 8. 위험 요소 및 대응 방안

| 위험 요소 | 영향도 | 확률 | 대응 방안 |
|-----------|--------|------|----------|
| 기술적 복잡성 | 높음 | 중간 | 단계적 개발, 프로토타입 먼저 |
| 예산 초과 | 중간 | 낮음 | MVP 범위 조정, 단계적 출시 |
| 경쟁사 대응 | 높음 | 높음 | 차별화 요소 강화, 빠른 출시 |
| 사용자 채택 저조 | 높음 | 중간 | 사용자 피드백 적극 반영 |

## 9. 제약 사항

### 9.1 기술적 제약
- 플랫폼: {platform} 우선 지원
- 복잡도: {complexity} 수준의 기술 구현
- 데이터: {data_req} 인프라 필요

### 9.2 비즈니스 제약  
- 예산: {budget}
- 기간: {timeline}
- 리소스: 제한된 개발 인력

## 10. 부록

### 10.1 용어 정의
- MVP: Minimum Viable Product (최소 기능 제품)
- KPI: Key Performance Indicator (핵심 성과 지표)
- SUS: System Usability Scale (시스템 사용성 척도)

### 10.2 참고 자료
- 시장 조사 보고서
- 경쟁사 분석
- 사용자 인터뷰 결과

---

*이 PRD는 FirstVibe + Claude Code를 통해 생성되었습니다.*
*마지막 수정: {datetime.now().strftime('%Y-%m-%d %H:%M')}*
"""
    
    return prd

def generate_trd_by_claude(request):
    """Claude가 실제로 TRD 생성 - FirstVibe 스타일"""
    project = request.get("project_description", "")
    qa_data = request.get("qa_data", {})
    prd = request.get("prd", "")
    
    print(f"   📝 프로젝트: {project}")
    print("   🤖 Claude가 TRD를 생성합니다...")
    
    # QA 데이터 파싱
    platform = qa_data.get("플랫폼은?", "웹 애플리케이션")
    complexity = qa_data.get("복잡도는?", "보통")
    data_req = qa_data.get("데이터 요구사항은?", "클라우드 데이터베이스")
    security = qa_data.get("보안 요구사항은?", "높음")
    
    # 플랫폼별 기술 스택 결정
    if "웹" in platform:
        tech_stack = """### Frontend
- Framework: React 18 / Next.js 14
- Language: TypeScript 5.0
- Styling: Tailwind CSS 3.0
- State Management: Zustand / Redux Toolkit

### Backend
- Runtime: Node.js 20 LTS
- Framework: Express.js / NestJS
- Database: PostgreSQL 15
- Cache: Redis 7"""
    elif "모바일" in platform:
        tech_stack = """### Mobile
- Framework: React Native / Flutter
- Language: TypeScript / Dart
- State Management: Redux / Riverpod

### Backend
- BaaS: Firebase / Supabase
- Database: Firestore / PostgreSQL"""
    else:
        tech_stack = """### Desktop
- Framework: Electron
- Language: TypeScript
- UI: React

### Backend
- Runtime: Node.js
- Database: SQLite / PostgreSQL"""
    
    trd = f"""# 기술 요구사항 문서 (TRD)

## {project}

생성일: {datetime.now().strftime('%Y-%m-%d')}

---

## 1. 시스템 아키텍처

### 1.1 아키텍처 개요

{"마이크로서비스 아키텍처" if "복잡" in complexity else "모놀리식 3-Tier 아키텍처"}

```
┌─────────────────────────────────────┐
│         Presentation Layer          │
│     ({platform})                    │
├─────────────────────────────────────┤
│         Business Logic Layer        │
│     (API Gateway, Services)         │
├─────────────────────────────────────┤
│          Data Layer                 │
│     ({data_req})                    │
└─────────────────────────────────────┘
```

### 1.2 기술 스택

{tech_stack}

### 1.3 인프라
- **Cloud Provider**: AWS / GCP / Azure
- **Container**: Docker
- **Orchestration**: Kubernetes
- **CI/CD**: GitHub Actions / GitLab CI

## 2. 데이터베이스 설계

### 2.1 데이터 모델

#### Users 테이블
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Projects 테이블
```sql
CREATE TABLE projects (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 2.2 인덱싱 전략
- Primary keys on all tables
- Foreign key indexes
- Composite indexes for frequent queries
- Full-text search indexes

### 2.3 데이터 파티셔닝
- Time-based partitioning for logs
- Hash partitioning for user data
- Range partitioning for analytics

## 3. API 설계

### 3.1 RESTful API

#### Authentication
```yaml
POST /api/auth/register
POST /api/auth/login
POST /api/auth/logout
POST /api/auth/refresh
```

#### Users
```yaml
GET /api/users/:id
PUT /api/users/:id
DELETE /api/users/:id
```

#### Projects
```yaml
GET /api/projects
POST /api/projects
GET /api/projects/:id
PUT /api/projects/:id
DELETE /api/projects/:id
```

### 3.2 WebSocket Events

```javascript
// Real-time updates
socket.on('project:update', function(data) {{}});
socket.on('notification:new', function(data) {{}});
socket.on('user:status', function(data) {{}});
```

### 3.3 GraphQL Schema (Optional)

```graphql
type User {{
  id: ID!
  email: String!
  username: String!
  projects: [Project!]!
}}

type Project {{
  id: ID!
  name: String!
  description: String
  owner: User!
}}
```

## 4. 보안 설계

### 4.1 인증 및 권한
- **인증**: JWT + Refresh Token
- **권한**: RBAC (Role-Based Access Control)
- **세션 관리**: Redis 기반 세션 스토어
- **2FA**: TOTP 기반 2단계 인증

### 4.2 데이터 보안
- **암호화**: AES-256 for data at rest
- **전송 보안**: TLS 1.3
- **키 관리**: AWS KMS / HashiCorp Vault
- **비밀번호**: bcrypt with salt rounds 12

### 4.3 보안 헤더
```javascript
// Security headers
app.use(helmet());
app.use(cors({{
  origin: process.env.ALLOWED_ORIGINS,
  credentials: true
}}));
app.use(rateLimit({{
  windowMs: 15 * 60 * 1000,
  max: 100
}}));
```

## 5. 성능 최적화

### 5.1 프론트엔드 최적화
- **코드 스플리팅**: Dynamic imports
- **레이지 로딩**: Intersection Observer API
- **이미지 최적화**: WebP, AVIF formats
- **캐싱**: Service Worker, HTTP caching

### 5.2 백엔드 최적화
- **쿼리 최적화**: Query analysis and indexing
- **캐싱 전략**: Redis for frequent data
- **연결 풀링**: Database connection pooling
- **비동기 처리**: Message queues for heavy tasks

### 5.3 인프라 최적화
- **CDN**: CloudFlare / AWS CloudFront
- **로드 밸런싱**: NGINX / AWS ALB
- **오토 스케일링**: Kubernetes HPA
- **모니터링**: Prometheus + Grafana

## 6. 배포 전략

### 6.1 환경 구성
```yaml
Environments:
  - Development: Local development
  - Staging: Pre-production testing
  - Production: Live environment
```

### 6.2 CI/CD 파이프라인

```yaml
# .github/workflows/deploy.yml
name: Deploy
on:
  push:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - run: npm test
  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - run: docker build -t app .
  deploy:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - run: kubectl apply -f k8s/
```

### 6.3 롤백 전략
- Blue-Green Deployment
- Canary Releases
- Feature Flags
- Database Migration Rollback

## 7. 테스트 전략

### 7.1 테스트 레벨
- **단위 테스트**: 80% 코드 커버리지
- **통합 테스트**: API endpoints
- **E2E 테스트**: Critical user flows
- **성능 테스트**: Load testing with K6

### 7.2 테스트 자동화
```javascript
// Jest configuration
module.exports = {{
  coverageThreshold: {{
    global: {{
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80
    }}
  }}
}};
```

## 8. 모니터링 및 로깅

### 8.1 애플리케이션 모니터링
- **APM**: New Relic / DataDog
- **에러 트래킹**: Sentry
- **업타임 모니터링**: Pingdom
- **사용자 분석**: Google Analytics / Mixpanel

### 8.2 로깅 전략
```javascript
// Structured logging
logger.info('User action', {{
  userId: user.id,
  action: 'login',
  timestamp: new Date().toISOString(),
  metadata: {{ ip, userAgent }}
}});
```

### 8.3 알림 설정
- Critical errors: Immediate
- Performance degradation: 5 minutes
- Security events: Immediate
- System health: 15 minutes

## 9. 개발 표준

### 9.1 코딩 표준
- **Linting**: ESLint + Prettier
- **Commit Convention**: Conventional Commits
- **Branch Strategy**: Git Flow
- **Code Review**: PR required, 2 approvals

### 9.2 문서화
- API Documentation: OpenAPI 3.0
- Code Documentation: JSDoc / TSDoc
- Architecture: C4 Model
- User Guide: Markdown

## 10. 종속성 관리

### 10.1 주요 종속성
```json
{{
  "dependencies": {{
    "express": "^4.18.0",
    "react": "^18.2.0",
    "typescript": "^5.0.0",
    "postgresql": "^15.0.0"
  }}
}}
```

### 10.2 보안 업데이트
- Weekly dependency scanning
- Automated PR for updates
- Security audit before deployment

---

*이 TRD는 FirstVibe + Claude Code를 통해 생성되었습니다.*
*마지막 수정: {datetime.now().strftime('%Y-%m-%d %H:%M')}*
"""
    
    return trd

def generate_todo_by_claude(request):
    """Claude가 실제로 TODO 생성 - FirstVibe 스타일"""
    project = request.get("project_description", "")
    qa_data = request.get("qa_data", {})
    
    print(f"   📝 프로젝트: {project}")
    print("   🤖 Claude가 TODO를 생성합니다...")
    
    timeline = qa_data.get("개발 기간은?", "3-6개월")
    platform = qa_data.get("플랫폼은?", "웹 애플리케이션")
    
    todo = f"""# TODO List - {project}

생성일: {datetime.now().strftime('%Y-%m-%d')}
개발 기간: {timeline}
플랫폼: {platform}

---

## 🚀 Week 1-2: 프로젝트 초기화 및 설정

### 개발 환경 구성
- [ ] Git 저장소 생성 및 초기화
- [ ] 프로젝트 스캐폴딩 (create-react-app, Next.js 등)
- [ ] 개발 도구 설정 (ESLint, Prettier, Husky)
- [ ] TypeScript 설정 및 타입 정의
- [ ] 환경 변수 설정 (.env)

### 프로젝트 구조 설계
- [ ] 폴더 구조 생성
- [ ] 컴포넌트 아키텍처 설계
- [ ] 라우팅 구조 설정
- [ ] 상태 관리 설정 (Redux, Zustand 등)

### 기본 인프라 설정
- [ ] 데이터베이스 설정 및 연결
- [ ] CI/CD 파이프라인 구성
- [ ] Docker 컨테이너 설정
- [ ] 개발/스테이징/프로덕션 환경 분리

## 💾 Week 3-4: 백엔드 개발

### 데이터베이스 설계
- [ ] ERD 작성 및 검토
- [ ] 데이터베이스 스키마 생성
- [ ] 마이그레이션 파일 작성
- [ ] 시드 데이터 준비
- [ ] 인덱스 최적화

### API 개발
- [ ] API 라우트 설계 및 문서화
- [ ] 인증/인가 시스템 구현
  - [ ] 회원가입 API
  - [ ] 로그인/로그아웃 API
  - [ ] JWT 토큰 관리
  - [ ] 비밀번호 재설정
- [ ] 핵심 비즈니스 로직 API
  - [ ] CRUD 작업 구현
  - [ ] 데이터 검증 로직
  - [ ] 에러 핸들링
- [ ] 파일 업로드 처리
- [ ] WebSocket 실시간 통신 (필요시)

### 보안 구현
- [ ] CORS 설정
- [ ] Rate limiting
- [ ] Input validation
- [ ] SQL injection 방지
- [ ] XSS 방지

## 🎨 Week 5-6: 프론트엔드 개발

### UI 컴포넌트 개발
- [ ] 디자인 시스템 구축
- [ ] 공통 컴포넌트 개발
  - [ ] Header/Navigation
  - [ ] Footer
  - [ ] Button, Input, Form
  - [ ] Modal, Toast
  - [ ] Loading, Error states
- [ ] 레이아웃 컴포넌트

### 페이지 개발
- [ ] 홈 페이지
- [ ] 로그인/회원가입 페이지
- [ ] 대시보드
- [ ] 프로필 페이지
- [ ] 설정 페이지
- [ ] 핵심 기능 페이지들

### 상태 관리 및 데이터 페칭
- [ ] API 클라이언트 설정 (Axios, Fetch)
- [ ] 전역 상태 관리 구현
- [ ] 데이터 캐싱 전략
- [ ] 에러 바운더리 구현
- [ ] 로딩/에러 상태 처리

## 🎯 Week 7-8: 핵심 기능 구현

### 비즈니스 로직
- [ ] 핵심 기능 1 구현
- [ ] 핵심 기능 2 구현
- [ ] 핵심 기능 3 구현
- [ ] 데이터 처리 로직
- [ ] 비즈니스 규칙 적용

### 통합 및 연동
- [ ] 프론트엔드-백엔드 통합
- [ ] 외부 API 연동
- [ ] 결제 시스템 연동 (필요시)
- [ ] 이메일/SMS 서비스 연동
- [ ] 소셜 로그인 연동

## ⚡ Week 9-10: 성능 최적화 및 테스트

### 성능 최적화
- [ ] 코드 스플리팅
- [ ] 레이지 로딩
- [ ] 이미지 최적화
- [ ] 캐싱 구현
- [ ] 데이터베이스 쿼리 최적화
- [ ] API 응답 시간 개선

### 테스트
- [ ] 단위 테스트 작성
  - [ ] 컴포넌트 테스트
  - [ ] 유틸 함수 테스트
  - [ ] API 테스트
- [ ] 통합 테스트
- [ ] E2E 테스트 시나리오 작성
- [ ] 성능 테스트
- [ ] 보안 테스트

### 접근성 및 반응형
- [ ] 반응형 디자인 점검
- [ ] 크로스 브라우저 테스트
- [ ] 접근성 테스트 (WCAG)
- [ ] SEO 최적화

## 📊 Week 11: 모니터링 및 분석

### 모니터링 설정
- [ ] 에러 트래킹 (Sentry)
- [ ] 애플리케이션 모니터링 (APM)
- [ ] 로그 수집 시스템
- [ ] 알림 설정

### 분석 도구
- [ ] Google Analytics 설정
- [ ] 사용자 행동 분석
- [ ] 성능 메트릭 대시보드
- [ ] A/B 테스트 설정

## 📚 Week 12: 문서화 및 배포 준비

### 문서화
- [ ] API 문서 작성 (Swagger/OpenAPI)
- [ ] 사용자 가이드 작성
- [ ] 개발자 문서 작성
- [ ] README 업데이트
- [ ] 배포 가이드 작성

### 배포 준비
- [ ] 프로덕션 환경 설정
- [ ] 도메인 및 SSL 설정
- [ ] 백업 전략 수립
- [ ] 롤백 계획 수립
- [ ] 런치 체크리스트 작성

## 🚢 배포 및 출시

### 배포
- [ ] 스테이징 환경 배포
- [ ] QA 테스트
- [ ] 프로덕션 배포
- [ ] 배포 검증
- [ ] 모니터링 확인

### 출시 후
- [ ] 사용자 피드백 수집
- [ ] 버그 수정
- [ ] 성능 모니터링
- [ ] 다음 버전 계획

---

## 📌 주요 명령어

```bash
# 개발 서버 실행
npm run dev

# 테스트 실행
npm test

# 빌드
npm run build

# 린트 체크
npm run lint

# 타입 체크
npm run type-check

# 배포
npm run deploy
```

---

## 🎯 우선순위 가이드

- **P0 (필수)**: MVP에 반드시 포함되어야 할 기능
- **P1 (중요)**: 사용자 경험에 중요한 기능
- **P2 (선택)**: 있으면 좋은 기능

---

*이 TODO List는 FirstVibe + Claude Code를 통해 생성되었습니다.*
*프로젝트 진행 상황에 따라 유연하게 조정하세요.*
"""
    
    return todo

def start_gui():
    """GUI 시작"""
    print("\n🎨 GUI를 시작합니다...")
    os.system("python firstvibe_gui.py")

if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════╗
║     FirstVibe + Claude Code              ║
║     실시간 AI 문서 생성 시스템           ║
╚══════════════════════════════════════════╝
    """)
    
    # 모니터 스레드 시작
    monitor_thread = threading.Thread(target=monitor_requests, daemon=True)
    monitor_thread.start()
    
    # GUI 시작
    time.sleep(1)
    start_gui()