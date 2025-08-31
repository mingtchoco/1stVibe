# 🚀 FirstVibe for Claude Code

AI 기반 프로젝트 문서 생성 시스템 - PRD, TRD, TODO를 Claude Code가 직접 생성합니다.

## ✨ 특징

- **진짜 AI 생성**: 템플릿이 아닌 Claude가 실제로 생성
- **글로벌 통합**: Claude Code 어디서든 사용 가능 
- **대화형 인터페이스**: 사용자 친화적인 프롬프트 시스템
- **API 키 불필요**: Claude Code만 있으면 작동

## 🎯 두 가지 사용 방법

### 1. Claude Code 글로벌 명령어 (추천)
```bash
# 어디서든 사용 가능
/firstvibe
```

### 2. GUI 실행 (선택사항)
```bash
python firstvibe_realtime.py
```

## 📦 설치 방법

### Claude Code 글로벌 설정

1. **파일 복사**
   ```
   C:\Users\[사용자명]\.claude\
   ├── firstvibe_global.py
   ├── FIRSTVIBE.md
   ├── COMMANDS.md (업데이트)
   └── CLAUDE.md (업데이트)
   ```

2. **Claude Code 재시작**

3. **완료!** 이제 어디서든 `/firstvibe` 사용 가능

## 🚀 사용 방법

### 대화형 모드 (추천)
```bash
# 1. FirstVibe 시작
/firstvibe

# 2. 프로젝트 설명 입력
AI 기반 일정 관리 앱

# 3. 문서 생성
/firstvibe-prd   # PRD 생성
/firstvibe-trd   # TRD 생성
/firstvibe-todo  # TODO 생성
```

### 직접 실행
```bash
/firstvibe AI 기반 일정 관리 앱
```

## 📋 명령어 목록

- `/firstvibe` - 대화형으로 프로젝트 시작
- `/firstvibe [설명]` - 바로 프로젝트 시작
- `/firstvibe-start [설명]` - 프로젝트 설명 후 시작
- `/firstvibe-prd` - PRD 생성
- `/firstvibe-trd` - TRD 생성
- `/firstvibe-todo` - TODO 생성
- `/firstvibe-help` - 도움말

## 📁 생성되는 문서

- **PRD.md**: 제품 요구사항 문서
- **TRD.md**: 기술 요구사항 문서
- **TODO.md**: 개발 작업 리스트

## 🔧 실시간 시스템 (GUI 버전)

선택적으로 GUI 버전을 사용할 수 있습니다:

```bash
# 실행
python firstvibe_realtime.py
```

### GUI 특징
- 실시간 진행률 표시
- Claude Code와 파일 기반 통신
- 대기 시간 표시

## 📄 라이선스

MIT License

## 🤝 기여

Issues와 Pull Requests 환영합니다!

## 🙏 감사

원본 프로젝트: [kstost/firstvibe](https://github.com/kstost/firstvibe)

---

**Made with ❤️ using Claude Code**