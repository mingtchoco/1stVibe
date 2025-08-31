"""
FirstVibe Claude Monitor
Claude Code가 직접 문서를 생성하도록 요청하는 시스템
"""

import os
import json
import time
from pathlib import Path
from datetime import datetime

class ClaudeMonitor:
    def __init__(self):
        self.comm_dir = Path("claude_communication")
        self.comm_dir.mkdir(exist_ok=True)
        
    def monitor_requests(self):
        """요청 파일 모니터링"""
        print("""
╔══════════════════════════════════════════╗
║     FirstVibe Claude Monitor             ║
║     Claude Code 직접 처리 시스템         ║
╚══════════════════════════════════════════╝
        """)
        print("📂 모니터링 시작:", self.comm_dir.absolute())
        print("-" * 50)
        
        while True:
            # 요청 파일 확인
            for request_file in self.comm_dir.glob("request_*.json"):
                print(f"\n🔔 새 요청 발견: {request_file.name}")
                
                # 요청 읽기
                with open(request_file, "r", encoding="utf-8") as f:
                    request = json.load(f)
                
                request_type = request_file.stem.replace("request_", "")
                
                # Claude에게 직접 처리 요청
                self.create_claude_task(request_type, request)
                
                # 처리된 요청 파일 이름 변경 (재처리 방지)
                processed_file = request_file.parent / f"processed_{request_file.name}"
                request_file.rename(processed_file)
                
            time.sleep(2)
    
    def create_claude_task(self, request_type, request):
        """Claude Code가 직접 처리할 작업 생성"""
        
        project = request.get("project_description", "")
        qa_data = request.get("qa_data", {})
        
        # Claude에게 직접 요청하는 마크다운 파일 생성
        task_file = self.comm_dir / f"CLAUDE_TASK_{request_type}.md"
        
        if request_type == "questions":
            content = f"""# 🤖 Claude Code 직접 처리 요청

## 작업: 프로젝트 질문 생성

**프로젝트 설명:**
{project}

**요청사항:**
위 프로젝트에 대해 10개의 구체적인 질문을 생성해주세요.

**형식:**
```json
{{
  "questions": [
    {{
      "question": "질문 내용",
      "choices": ["선택지1", "선택지2", "선택지3", "선택지4", "직접 입력"],
      "type": "single"
    }}
  ]
}}
```

**저장 위치:** `claude_communication/response_questions.txt`

⚠️ **중요**: 
- 실제 AI가 생성한 창의적인 질문을 만들어주세요
- 프로젝트 특성에 맞는 맞춤형 질문이어야 합니다
- 단순 템플릿이 아닌 진짜 생성이어야 합니다
"""
            
        elif request_type == "prd":
            qa_text = "\n".join([f"- {q}: {a}" for q, a in qa_data.items()])
            content = f"""# 🤖 Claude Code 직접 처리 요청

## 작업: PRD (제품 요구사항 문서) 생성

**프로젝트 설명:**
{project}

**사용자 답변:**
{qa_text}

**요청사항:**
위 정보를 바탕으로 상세한 PRD를 작성해주세요.

**포함해야 할 섹션:**
1. 제품 개요 (비전, 미션, 설명)
2. 목표 및 목적 (비즈니스 목표, 사용자 목표)
3. 대상 고객 (페르소나, 페인포인트)
4. 핵심 기능 요구사항 (P0, P1, P2)
5. 비기능적 요구사항 (성능, 보안, 사용성)
6. 성공 지표 (KPI)
7. 개발 로드맵 (단계별 계획)
8. 위험 요소 및 대응 방안

**저장 위치:** `claude_communication/response_prd.txt`

⚠️ **중요**: 
- 실제 프로젝트 분석을 통한 구체적인 내용
- 최소 2000자 이상의 상세한 문서
- FirstVibe 스타일의 전문적인 PRD
"""
            
        elif request_type == "trd":
            content = f"""# 🤖 Claude Code 직접 처리 요청

## 작업: TRD (기술 요구사항 문서) 생성

**프로젝트 설명:**
{project}

**기반 정보:**
PRD가 이미 생성되었습니다.

**요청사항:**
기술적 구현을 위한 상세한 TRD를 작성해주세요.

**포함해야 할 섹션:**
1. 시스템 아키텍처 (다이어그램 포함)
2. 기술 스택 선정 및 근거
3. 데이터베이스 설계 (ERD, 스키마)
4. API 설계 (RESTful, GraphQL)
5. 보안 설계 (인증, 권한, 암호화)
6. 성능 최적화 전략
7. 배포 전략 (CI/CD)
8. 테스트 전략
9. 모니터링 및 로깅

**저장 위치:** `claude_communication/response_trd.txt`

⚠️ **중요**: 
- 실제 기술적 분석과 설계
- 코드 예제와 설정 포함
- 구현 가능한 구체적인 기술 명세
"""
            
        elif request_type == "todo":
            content = f"""# 🤖 Claude Code 직접 처리 요청

## 작업: TODO List 생성

**프로젝트 설명:**
{project}

**요청사항:**
개발 실행을 위한 구체적인 TODO 리스트를 작성해주세요.

**형식:**
- 주차별 작업 계획 (Week 1-12)
- 우선순위별 분류 (P0, P1, P2)
- 체크리스트 형식 (- [ ] 작업)
- 예상 소요 시간 포함

**포함해야 할 내용:**
1. 프로젝트 초기 설정
2. 개발 환경 구성
3. 백엔드 개발
4. 프론트엔드 개발
5. 통합 및 테스트
6. 배포 및 출시
7. 문서화

**저장 위치:** `claude_communication/response_todo.txt`

⚠️ **중요**: 
- 실제 실행 가능한 구체적인 작업들
- 현실적인 시간 추정
- 개발자가 바로 사용할 수 있는 수준
"""
        
        # 작업 파일 저장
        with open(task_file, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"""
📋 Claude Code에게 작업 요청 생성됨!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
파일: {task_file.name}
타입: {request_type.upper()} 생성

⏳ Claude Code가 이 파일을 읽고 직접 생성합니다...
   예상 시간: 15초 ~ 1분
   
💡 Claude Code에서 해야 할 일:
   1. {task_file.name} 파일 읽기
   2. 요청 내용에 따라 실제 문서 생성
   3. response_{request_type}.txt 파일로 저장
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

if __name__ == "__main__":
    monitor = ClaudeMonitor()
    monitor.monitor_requests()