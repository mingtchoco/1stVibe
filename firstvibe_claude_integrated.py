"""
FirstVibe Claude 통합 GUI
Claude Code와 실시간으로 연동되어 문서를 생성합니다.
"""

import os
import json
import threading
import time
from pathlib import Path
from datetime import datetime
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, scrolledtext

# CustomTkinter 설정
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class FirstVibeClaudeGUI:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("FirstVibe + Claude Code")
        self.root.geometry("1200x800")
        
        # 통신 디렉토리
        self.comm_dir = Path("claude_communication")
        self.comm_dir.mkdir(exist_ok=True)
        
        # 상태 변수
        self.project_description = ""
        self.qa_data = {}
        self.current_step = 1
        self.generated_docs = {}
        
        # UI 설정
        self.setup_ui()
        
        # 모니터링 스레드 시작
        self.monitor_thread = threading.Thread(target=self.monitor_responses, daemon=True)
        self.monitor_thread.start()
    
    def setup_ui(self):
        # 메인 컨테이너
        main_container = ctk.CTkFrame(self.root)
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # 헤더
        header = ctk.CTkFrame(main_container, height=80)
        header.pack(fill="x", pady=(0, 20))
        header.pack_propagate(False)
        
        title = ctk.CTkLabel(
            header,
            text="🚀 FirstVibe Studio",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=20)
        
        subtitle = ctk.CTkLabel(
            header,
            text="Claude Code와 함께하는 AI 문서 생성",
            font=ctk.CTkFont(size=14)
        )
        subtitle.pack()
        
        # 컨텐츠 영역
        content = ctk.CTkFrame(main_container)
        content.pack(fill="both", expand=True)
        
        # 좌측: 입력 영역
        left_panel = ctk.CTkFrame(content, width=500)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # Step 1: 프로젝트 설명
        step1_frame = ctk.CTkFrame(left_panel)
        step1_frame.pack(fill="x", pady=(0, 20))
        
        ctk.CTkLabel(
            step1_frame,
            text="📝 Step 1: 프로젝트 설명",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w", pady=(0, 10))
        
        self.project_input = ctk.CTkTextbox(step1_frame, height=100)
        self.project_input.pack(fill="x")
        self.project_input.insert("0.0", "AI 기반 일정 관리 앱")
        
        self.generate_questions_btn = ctk.CTkButton(
            step1_frame,
            text="질문 생성 요청 →",
            command=self.request_questions,
            height=40
        )
        self.generate_questions_btn.pack(fill="x", pady=(10, 0))
        
        # Step 2: Q&A
        self.qa_frame = ctk.CTkFrame(left_panel)
        self.qa_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(
            self.qa_frame,
            text="💬 Step 2: 프로젝트 상세 정보",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w", pady=(0, 10))
        
        # Q&A 스크롤 영역
        self.qa_scroll = ctk.CTkScrollableFrame(self.qa_frame, height=300)
        self.qa_scroll.pack(fill="both", expand=True)
        
        # 문서 생성 버튼들
        button_frame = ctk.CTkFrame(left_panel)
        button_frame.pack(fill="x", pady=(20, 0))
        
        self.generate_prd_btn = ctk.CTkButton(
            button_frame,
            text="PRD 생성",
            command=self.request_prd,
            state="disabled",
            width=150
        )
        self.generate_prd_btn.pack(side="left", padx=(0, 5))
        
        self.generate_trd_btn = ctk.CTkButton(
            button_frame,
            text="TRD 생성",
            command=self.request_trd,
            state="disabled",
            width=150
        )
        self.generate_trd_btn.pack(side="left", padx=5)
        
        self.generate_todo_btn = ctk.CTkButton(
            button_frame,
            text="TODO 생성",
            command=self.request_todo,
            state="disabled",
            width=150
        )
        self.generate_todo_btn.pack(side="left", padx=5)
        
        # 우측: 결과 영역
        right_panel = ctk.CTkFrame(content, width=600)
        right_panel.pack(side="right", fill="both", expand=True)
        
        ctk.CTkLabel(
            right_panel,
            text="📄 생성된 문서",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w", pady=(0, 10))
        
        # 탭뷰
        self.tabview = ctk.CTkTabview(right_panel)
        self.tabview.pack(fill="both", expand=True)
        
        # 탭 생성
        self.tabview.add("PRD")
        self.tabview.add("TRD")
        self.tabview.add("TODO")
        self.tabview.add("로그")
        
        # 각 탭에 텍스트 위젯
        self.prd_text = ctk.CTkTextbox(self.tabview.tab("PRD"))
        self.prd_text.pack(fill="both", expand=True)
        
        self.trd_text = ctk.CTkTextbox(self.tabview.tab("TRD"))
        self.trd_text.pack(fill="both", expand=True)
        
        self.todo_text = ctk.CTkTextbox(self.tabview.tab("TODO"))
        self.todo_text.pack(fill="both", expand=True)
        
        self.log_text = ctk.CTkTextbox(self.tabview.tab("로그"))
        self.log_text.pack(fill="both", expand=True)
        
        # 하단 버튼
        bottom_frame = ctk.CTkFrame(main_container)
        bottom_frame.pack(fill="x", pady=(20, 0))
        
        self.save_btn = ctk.CTkButton(
            bottom_frame,
            text="💾 문서 저장",
            command=self.save_documents,
            height=40,
            width=200
        )
        self.save_btn.pack(side="left", padx=(0, 10))
        
        self.status_label = ctk.CTkLabel(
            bottom_frame,
            text="🟢 Claude Code 연결 대기 중...",
            font=ctk.CTkFont(size=12)
        )
        self.status_label.pack(side="left", padx=10)
    
    def log(self, message):
        """로그 메시지 추가"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert("end", f"[{timestamp}] {message}\n")
        self.log_text.see("end")
    
    def request_questions(self):
        """질문 생성 요청"""
        self.project_description = self.project_input.get("0.0", "end").strip()
        if not self.project_description:
            messagebox.showwarning("경고", "프로젝트 설명을 입력해주세요.")
            return
        
        # 요청 파일 생성
        request = {
            "project_description": self.project_description,
            "request_type": "questions",
            "timestamp": datetime.now().isoformat()
        }
        
        request_file = self.comm_dir / "request_questions.json"
        with open(request_file, "w", encoding="utf-8") as f:
            json.dump(request, f, ensure_ascii=False, indent=2)
        
        # 프로세스 파일 생성 (Claude에게 지시)
        process_file = self.comm_dir / "PROCESS_questions.md"
        with open(process_file, "w", encoding="utf-8") as f:
            f.write("""# Claude Code - 문서 생성 요청

## 요청 타입: questions

1. `request_questions.json` 파일의 내용을 읽으세요
2. 아래 지시에 따라 문서를 생성하세요
3. 결과를 `response_questions.txt` 파일로 저장하세요

### 생성 지시사항:

프로젝트 설명을 바탕으로 10개의 맞춤형 질문을 생성하세요.
각 질문은 선택지를 포함해야 합니다.
JSON 형식으로 반환하세요.
""")
        
        self.log(f"✅ 질문 생성 요청: {self.project_description}")
        self.status_label.configure(text="🔄 Claude가 질문을 생성 중...")
        self.generate_questions_btn.configure(state="disabled")
    
    def request_prd(self):
        """PRD 생성 요청"""
        if not self.qa_data:
            messagebox.showwarning("경고", "먼저 질문에 답변해주세요.")
            return
        
        request = {
            "project_description": self.project_description,
            "qa_data": self.qa_data,
            "request_type": "prd",
            "timestamp": datetime.now().isoformat()
        }
        
        request_file = self.comm_dir / "request_prd.json"
        with open(request_file, "w", encoding="utf-8") as f:
            json.dump(request, f, ensure_ascii=False, indent=2)
        
        # 프로세스 파일 생성
        process_file = self.comm_dir / "PROCESS_prd.md"
        with open(process_file, "w", encoding="utf-8") as f:
            f.write("""# Claude Code - 문서 생성 요청

## 요청 타입: prd

1. `request_prd.json` 파일의 내용을 읽으세요
2. 아래 지시에 따라 문서를 생성하세요
3. 결과를 `response_prd.txt` 파일로 저장하세요

### 생성 지시사항:

프로젝트 설명과 Q&A를 바탕으로 상세한 PRD를 작성하세요.

포함할 섹션:
1. 제품 개요
2. 목표 및 목적
3. 대상 고객
4. 핵심 기능
5. 비기능적 요구사항
6. 성공 지표
7. 개발 로드맵
8. 위험 요소

마크다운 형식으로 작성하세요.
""")
        
        self.log("✅ PRD 생성 요청")
        self.status_label.configure(text="🔄 Claude가 PRD를 생성 중...")
        self.generate_prd_btn.configure(state="disabled")
    
    def request_trd(self):
        """TRD 생성 요청"""
        if not self.qa_data:
            messagebox.showwarning("경고", "먼저 질문에 답변해주세요.")
            return
        
        request = {
            "project_description": self.project_description,
            "qa_data": self.qa_data,
            "prd": self.generated_docs.get("prd", ""),
            "request_type": "trd",
            "timestamp": datetime.now().isoformat()
        }
        
        request_file = self.comm_dir / "request_trd.json"
        with open(request_file, "w", encoding="utf-8") as f:
            json.dump(request, f, ensure_ascii=False, indent=2)
        
        # 프로세스 파일 생성
        process_file = self.comm_dir / "PROCESS_trd.md"
        with open(process_file, "w", encoding="utf-8") as f:
            f.write("""# Claude Code - 문서 생성 요청

## 요청 타입: trd

1. `request_trd.json` 파일의 내용을 읽으세요
2. 아래 지시에 따라 문서를 생성하세요
3. 결과를 `response_trd.txt` 파일로 저장하세요

### 생성 지시사항:

PRD를 바탕으로 기술 요구사항 문서를 작성하세요.

포함할 섹션:
1. 시스템 아키텍처
2. 기술 스택
3. 데이터베이스 설계
4. API 설계
5. 보안 설계
6. 성능 최적화
7. 배포 전략
8. 테스트 전략

마크다운 형식으로 작성하세요.
""")
        
        self.log("✅ TRD 생성 요청")
        self.status_label.configure(text="🔄 Claude가 TRD를 생성 중...")
        self.generate_trd_btn.configure(state="disabled")
    
    def request_todo(self):
        """TODO 생성 요청"""
        if not self.qa_data:
            messagebox.showwarning("경고", "먼저 질문에 답변해주세요.")
            return
        
        request = {
            "project_description": self.project_description,
            "qa_data": self.qa_data,
            "trd": self.generated_docs.get("trd", ""),
            "request_type": "todo",
            "timestamp": datetime.now().isoformat()
        }
        
        request_file = self.comm_dir / "request_todo.json"
        with open(request_file, "w", encoding="utf-8") as f:
            json.dump(request, f, ensure_ascii=False, indent=2)
        
        # 프로세스 파일 생성
        process_file = self.comm_dir / "PROCESS_todo.md"
        with open(process_file, "w", encoding="utf-8") as f:
            f.write("""# Claude Code - 문서 생성 요청

## 요청 타입: todo

1. `request_todo.json` 파일의 내용을 읽으세요
2. 아래 지시에 따라 문서를 생성하세요
3. 결과를 `response_todo.txt` 파일로 저장하세요

### 생성 지시사항:

TRD를 바탕으로 구체적인 TODO 리스트를 작성하세요.

포함할 내용:
1. 우선순위별 작업 분류 (P0, P1, P2)
2. 주차별 작업 계획
3. 체크리스트 형식
4. 예상 소요 시간
5. 담당자 할당 (선택사항)

마크다운 형식으로 작성하세요.
""")
        
        self.log("✅ TODO 생성 요청")
        self.status_label.configure(text="🔄 Claude가 TODO를 생성 중...")
        self.generate_todo_btn.configure(state="disabled")
    
    def monitor_responses(self):
        """응답 파일 모니터링"""
        while True:
            try:
                # 질문 응답 확인
                response_file = self.comm_dir / "response_questions.txt"
                if response_file.exists():
                    with open(response_file, "r", encoding="utf-8") as f:
                        content = f.read()
                    
                    try:
                        questions = json.loads(content)
                        self.display_questions(questions.get("questions", []))
                        response_file.unlink()  # 처리 후 삭제
                        self.log("✅ 질문 생성 완료")
                        self.status_label.configure(text="✅ 질문 생성 완료")
                    except json.JSONDecodeError:
                        self.log("⚠️ 질문 파싱 오류")
                
                # PRD 응답 확인
                response_file = self.comm_dir / "response_prd.txt"
                if response_file.exists():
                    with open(response_file, "r", encoding="utf-8") as f:
                        content = f.read()
                    
                    self.generated_docs["prd"] = content
                    self.prd_text.delete("0.0", "end")
                    self.prd_text.insert("0.0", content)
                    response_file.unlink()
                    
                    self.log("✅ PRD 생성 완료")
                    self.status_label.configure(text="✅ PRD 생성 완료")
                    self.generate_prd_btn.configure(state="normal")
                    self.generate_trd_btn.configure(state="normal")
                
                # TRD 응답 확인
                response_file = self.comm_dir / "response_trd.txt"
                if response_file.exists():
                    with open(response_file, "r", encoding="utf-8") as f:
                        content = f.read()
                    
                    self.generated_docs["trd"] = content
                    self.trd_text.delete("0.0", "end")
                    self.trd_text.insert("0.0", content)
                    response_file.unlink()
                    
                    self.log("✅ TRD 생성 완료")
                    self.status_label.configure(text="✅ TRD 생성 완료")
                    self.generate_trd_btn.configure(state="normal")
                    self.generate_todo_btn.configure(state="normal")
                
                # TODO 응답 확인
                response_file = self.comm_dir / "response_todo.txt"
                if response_file.exists():
                    with open(response_file, "r", encoding="utf-8") as f:
                        content = f.read()
                    
                    self.generated_docs["todo"] = content
                    self.todo_text.delete("0.0", "end")
                    self.todo_text.insert("0.0", content)
                    response_file.unlink()
                    
                    self.log("✅ TODO 생성 완료")
                    self.status_label.configure(text="✅ 모든 문서 생성 완료!")
                    self.generate_todo_btn.configure(state="normal")
                
            except Exception as e:
                self.log(f"⚠️ 모니터링 오류: {str(e)}")
            
            time.sleep(2)  # 2초마다 확인
    
    def display_questions(self, questions):
        """질문 표시"""
        # 기존 위젯 제거
        for widget in self.qa_scroll.winfo_children():
            widget.destroy()
        
        self.qa_widgets = []
        
        for i, q in enumerate(questions):
            frame = ctk.CTkFrame(self.qa_scroll)
            frame.pack(fill="x", pady=10)
            
            # 질문
            label = ctk.CTkLabel(
                frame,
                text=f"Q{i+1}. {q['question']}",
                font=ctk.CTkFont(size=14),
                wraplength=450
            )
            label.pack(anchor="w", pady=(0, 5))
            
            # 선택지 또는 입력
            if q.get("type") == "multiple":
                # 다중 선택
                selected = []
                for choice in q.get("choices", []):
                    var = tk.BooleanVar()
                    cb = ctk.CTkCheckBox(frame, text=choice, variable=var)
                    cb.pack(anchor="w", padx=20)
                    selected.append((choice, var))
                self.qa_widgets.append((q["question"], selected, "multiple"))
                
            elif "choices" in q:
                # 단일 선택
                var = tk.StringVar(value=q["choices"][0])
                for choice in q["choices"]:
                    rb = ctk.CTkRadioButton(
                        frame,
                        text=choice,
                        variable=var,
                        value=choice
                    )
                    rb.pack(anchor="w", padx=20)
                self.qa_widgets.append((q["question"], var, "single"))
            else:
                # 텍스트 입력
                entry = ctk.CTkEntry(frame, width=400)
                entry.pack(fill="x", padx=20)
                self.qa_widgets.append((q["question"], entry, "text"))
        
        # 답변 저장 버튼
        save_btn = ctk.CTkButton(
            self.qa_scroll,
            text="답변 저장",
            command=self.save_answers,
            height=40
        )
        save_btn.pack(pady=20)
        
        self.generate_questions_btn.configure(state="normal")
    
    def save_answers(self):
        """답변 저장"""
        self.qa_data = {}
        
        for question, widget, widget_type in self.qa_widgets:
            if widget_type == "single":
                self.qa_data[question] = widget.get()
            elif widget_type == "multiple":
                selected = [choice for choice, var in widget if var.get()]
                self.qa_data[question] = ", ".join(selected)
            else:  # text
                self.qa_data[question] = widget.get()
        
        self.log(f"✅ 답변 저장 완료: {len(self.qa_data)}개 항목")
        
        # 문서 생성 버튼 활성화
        self.generate_prd_btn.configure(state="normal")
        
        messagebox.showinfo("완료", "답변이 저장되었습니다. 이제 문서를 생성할 수 있습니다.")
    
    def save_documents(self):
        """문서 저장"""
        if not self.generated_docs:
            messagebox.showwarning("경고", "저장할 문서가 없습니다.")
            return
        
        # 저장 디렉토리 생성
        output_dir = Path("output") / datetime.now().strftime("%Y%m%d_%H%M%S")
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 각 문서 저장
        for doc_type, content in self.generated_docs.items():
            file_path = output_dir / f"{doc_type.upper()}.md"
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
        
        # 프로젝트 정보 저장
        info = {
            "project": self.project_description,
            "qa_data": self.qa_data,
            "generated_at": datetime.now().isoformat()
        }
        
        with open(output_dir / "project_info.json", "w", encoding="utf-8") as f:
            json.dump(info, f, ensure_ascii=False, indent=2)
        
        self.log(f"✅ 문서 저장 완료: {output_dir}")
        messagebox.showinfo("완료", f"문서가 저장되었습니다.\n{output_dir}")
    
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════╗
    ║     FirstVibe + Claude Code              ║
    ║     실시간 AI 문서 생성 시스템           ║
    ╚══════════════════════════════════════════╝
    
    사용 방법:
    1. 이 스크립트를 Claude Code에서 실행하세요
    2. GUI에서 프로젝트를 설명하고 질문 생성을 요청하세요
    3. Claude가 자동으로 문서를 생성합니다
    """)
    
    app = FirstVibeClaudeGUI()
    app.run()