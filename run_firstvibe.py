#!/usr/bin/env python
"""
FirstVibe 실행기
Claude Code에서 이 파일을 실행하면 자동으로 GUI와 모니터링이 시작됩니다.
"""

import subprocess
import threading
import time
import sys
from pathlib import Path

def run_gui():
    """GUI 실행"""
    print("🎨 FirstVibe GUI를 시작합니다...")
    subprocess.run([sys.executable, "firstvibe_claude_integrated.py"])

def run_monitor():
    """Claude 모니터 실행"""
    print("🤖 Claude 모니터를 시작합니다...")
    subprocess.run([sys.executable, "start_with_claude.py"])

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════╗
    ║     FirstVibe + Claude Code              ║
    ║     통합 실행 시스템                     ║
    ╚══════════════════════════════════════════╝
    
    Claude Code에서 실행 중입니다.
    GUI와 모니터가 자동으로 시작됩니다.
    """)
    
    # 통신 디렉토리 생성
    comm_dir = Path("claude_communication")
    comm_dir.mkdir(exist_ok=True)
    
    # GUI를 별도 스레드에서 실행
    gui_thread = threading.Thread(target=run_gui, daemon=False)
    gui_thread.start()
    
    # 잠시 대기 후 모니터 실행
    time.sleep(2)
    
    # 모니터를 메인 스레드에서 실행
    run_monitor()