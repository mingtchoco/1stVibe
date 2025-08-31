#!/usr/bin/env python
"""
FirstVibe Real-Time 실행기
Claude Code가 실제로 문서를 생성하는 시스템
"""

import subprocess
import threading
import time
import sys
from pathlib import Path

def run_gui():
    """Real-Time GUI 실행"""
    print("🎨 Real-Time GUI를 시작합니다...")
    subprocess.run([sys.executable, "firstvibe_realtime.py"])

def run_monitor():
    """Claude Monitor 실행"""
    print("🤖 Claude Monitor를 시작합니다...")
    subprocess.run([sys.executable, "claude_monitor.py"])

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════╗
    ║     FirstVibe Real-Time System           ║
    ║     Claude Code 직접 생성 시스템         ║
    ╚══════════════════════════════════════════╝
    
    📌 이제 Claude Code가 직접 문서를 생성합니다!
    
    ⏱️ 예상 소요 시간:
       - 질문 생성: 15초 ~ 1분
       - PRD 생성: 30초 ~ 2분
       - TRD 생성: 30초 ~ 2분
       - TODO 생성: 20초 ~ 1분
    
    💡 작동 방식:
       1. GUI에서 요청 → request_*.json 파일 생성
       2. Monitor가 감지 → CLAUDE_TASK_*.md 파일 생성
       3. Claude Code가 실제로 생성 (여기서 시간 소요)
       4. response_*.txt 파일로 저장
       5. GUI에 결과 표시
    """)
    
    # 통신 디렉토리 생성
    comm_dir = Path("claude_communication")
    comm_dir.mkdir(exist_ok=True)
    
    # GUI를 별도 스레드에서 실행
    gui_thread = threading.Thread(target=run_gui, daemon=False)
    gui_thread.start()
    
    # 2초 대기
    time.sleep(2)
    
    # Monitor 실행
    run_monitor()