# FirstVibe + Claude Code 통합

> 🚀 AI 기반 프로젝트 문서 자동 생성 시스템  
> Claude Code와 완벽 통합되어 PRD, TRD, TODO를 실시간으로 생성합니다.

![FirstVibe Demo](https://img.shields.io/badge/FirstVibe-Claude%20Code-blue)
![Status](https://img.shields.io/badge/Status-Working-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)

## ✨ 주요 기능

- **🤖 실시간 AI 문서 생성**: Claude Code가 직접 PRD, TRD, TODO 생성
- **💬 맞춤형 질문**: 프로젝트별로 최적화된 질문 자동 생성  
- **🖥️ GUI 통합 환경**: 직관적인 사용자 인터페이스
- **📂 자동 저장**: 생성된 문서 자동 저장 및 버전 관리
- **🔄 실시간 통신**: GUI ↔ Claude Code 간 파일 기반 통신
- **📋 원본 계승**: GitHub FirstVibe 프로젝트의 로직과 템플릿

## 🎯 사용법

### 1. 기본 실행
```bash
# Claude Code에서 실행
python firstvibe_claude_integrated.py
```

### 2. 통합 실행 (권장)
```bash
# GUI + 모니터 동시 실행
python run_firstvibe.py
```

### 3. 데모 확인
```bash
# 시스템 데모 및 상태 확인
python demo_firstvibe.py
```

## 📝 워크플로우

1. **프로젝트 설명 입력**
   - GUI에서 프로젝트 개요 작성
   
2. **질문 생성 요청**
   - Claude가 프로젝트에 맞는 10개 질문 생성
   
3. **질문 답변**
   - 선택지 또는 직접 입력으로 답변
   
4. **문서 생성**
   - PRD → TRD → TODO 순서로 생성
   - 각 문서는 이전 문서를 참조하여 생성

5. **자동 저장**
   - `output/YYYYMMDD_HHMMSS/` 폴더에 저장
   - 마크다운 형식으로 저장

## 🏗️ 시스템 구조

```
FirstVibe/
├── firstvibe_claude_integrated.py  # 메인 GUI
├── start_with_claude.py           # Claude 모니터
├── run_firstvibe.py              # 통합 실행기
├── demo_firstvibe.py             # 데모 및 상태 확인
├── claude_communication/         # 통신 디렉토리
│   ├── request_*.json           # 요청 파일
│   ├── response_*.txt           # 응답 파일
│   └── PROCESS_*.md            # 처리 지시서
└── output/                      # 생성된 문서 저장
    └── YYYYMMDD_HHMMSS/
        ├── PRD.md
        ├── TRD.md
        ├── TODO.md
        └── project_info.json
```

## 🔧 기술 스택

- **Backend**: Python 3.8+
- **GUI**: CustomTkinter (Dark Theme)
- **AI Integration**: Claude Code 직접 연동
- **Communication**: File-based JSON messaging
- **Storage**: Local file system

## 📋 생성되는 문서들

### 📄 PRD (Product Requirements Document)
- 제품 개요 및 비전
- 목표 및 목적  
- 대상 고객 분석
- 핵심 기능 요구사항
- 비기능적 요구사항
- 성공 지표 (KPI)
- 개발 로드맵
- 위험 요소 및 대응 방안

### 🛠️ TRD (Technical Requirements Document)  
- 시스템 아키텍처
- 기술 스택 선정
- 데이터베이스 설계
- API 설계
- 보안 설계
- 성능 최적화
- 배포 전략
- 테스트 전략

### ✅ TODO List
- 우선순위별 작업 분류 (P0, P1, P2)
- 주차별 작업 계획
- 체크리스트 형식
- 예상 소요 시간
- 실행 명령어

## 🚀 시작하기

### 필수 요구사항
- Python 3.8 이상
- Claude Code 설치
- CustomTkinter 라이브러리

### 설치
```bash
# 의존성 설치
pip install customtkinter

# 프로젝트 클론
git clone [repository-url]
cd FirstVibe

# 실행
python firstvibe_claude_integrated.py
```

## 💡 사용 팁

1. **프로젝트 설명 작성 시**:
   - 구체적이고 명확하게 작성
   - 핵심 기능과 목표를 포함
   - 기술적 특징도 언급

2. **질문 답변 시**:
   - 정확한 답변일수록 더 나은 문서 생성
   - "직접 입력" 옵션 활용
   - 복수 선택 가능한 항목 확인

3. **문서 생성 순서**:
   - PRD → TRD → TODO 순서 권장
   - 이전 문서가 다음 문서의 기초가 됨

## ❓ 트러블슈팅

### GUI가 실행되지 않을 때
```bash
pip install --upgrade customtkinter
```

### Claude Code 연동 문제
- `claude_communication/` 디렉토리 권한 확인
- Claude Code에서 스크립트 실행 확인

### 문서가 생성되지 않을 때  
- 답변이 모두 저장되었는지 확인
- 통신 파일들이 정상 생성되었는지 확인

## 🎉 완성된 기능들

- ✅ **GUI 구현**: CustomTkinter 기반의 완전한 사용자 인터페이스
- ✅ **Claude 통합**: Claude Code와 실시간 파일 기반 통신
- ✅ **문서 생성**: PRD, TRD, TODO 자동 생성
- ✅ **질문 시스템**: 프로젝트별 맞춤형 질문 생성
- ✅ **자동 저장**: 타임스탬프 기반 자동 저장 시스템
- ✅ **모니터링**: 실시간 상태 모니터링 및 로깅

## 🏆 원본 FirstVibe와의 차이점

| 기능 | 원본 FirstVibe | FirstVibe + Claude Code |
|------|----------------|------------------------|
| **AI 연동** | OpenAI/Gemini API 필요 | Claude Code 직접 연동 |
| **실행 방식** | 웹 기반 | 데스크톱 GUI |
| **비용** | API 사용료 발생 | 무료 (Claude Code 내) |
| **설치** | 복잡한 환경 구성 | 간단한 Python 실행 |
| **사용성** | 개발자 위주 | 일반 사용자 친화적 |
| **통합성** | 독립 실행 | Claude Code 완전 통합 |

---

**🎯 이제 FirstVibe를 Claude Code에서 완벽하게 사용할 수 있습니다!**

*이 프로젝트는 [원본 FirstVibe](https://github.com/kstost/firstvibe.git)의 로직과 템플릿을 계승하여 Claude Code 환경에 최적화되었습니다.*