"""
FirstVibe Real-Time GUI
Claude Code가 실제로 문서를 생성하는 진짜 시스템
"""

import os
import json
import threading
import time
from pathlib import Path
from datetime import datetime
import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox

# CustomTkinter 설정
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class FirstVibeRealTime:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("FirstVibe + Claude Code (Real-Time)")
        self.root.geometry("1200x800")
        
        # 통신 디렉토리
        self.comm_dir = Path("claude_communication")
        self.comm_dir.mkdir(exist_ok=True)
        
        # 상태 변수
        self.project_description = ""
        self.qa_data = {}
        self.generated_docs = {}
        self.waiting_for_response = False
        
        # UI 설정
        self.setup_ui()
        
        # 응답 모니터링 스레드
        self.monitor_thread = threading.Thread(target=self.monitor_responses, daemon=True)
        self.monitor_thread.start()
    
    def setup_ui(self):
        # 메인 컨테이너
        main_container = ctk.CTkFrame(self.root)
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # 헤더
        header = ctk.CTkFrame(main_container, height=100)
        header.pack(fill="x", pady=(0, 20))
        header.pack_propagate(False)
        
        title = ctk.CTkLabel(
            header,
            text="🚀 FirstVibe Real-Time",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(pady=20)
        
        subtitle = ctk.CTkLabel(
            header,
            text="Claude Code가 실제로 생성하는 AI 문서 시스템",
            font=ctk.CTkFont(size=14)
        )
        subtitle.pack()
        
        # 경고 메시지
        warning = ctk.CTkLabel(
            header,
            text="⚠️ Claude Code 터미널에서 실행 중이어야 합니다",
            font=ctk.CTkFont(size=12),
            text_color="yellow"
        )
        warning.pack()
        
        # 컨텐츠 영역
        content = ctk.CTkFrame(main_container)
        content.pack(fill="both", expand=True)
        
        # 좌측: 입력 영역
        left_panel = ctk.CTkFrame(content, width=500)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # 프로젝트 설명
        ctk.CTkLabel(
            left_panel,
            text="📝 프로젝트 설명",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w", pady=(0, 10))
        
        self.project_input = ctk.CTkTextbox(left_panel, height=100)
        self.project_input.pack(fill="x", pady=(0, 10))
        self.project_input.insert("0.0", "AI 기반 일정 관리 앱")
        
        # 생성 버튼들
        button_frame = ctk.CTkFrame(left_panel)
        button_frame.pack(fill="x", pady=10)
        
        self.generate_questions_btn = ctk.CTkButton(
            button_frame,
            text="🤖 Claude가 질문 생성",
            command=self.request_questions,
            height=40,
            fg_color="green"
        )
        self.generate_questions_btn.pack(fill="x", pady=5)
        
        # Q&A 영역
        self.qa_frame = ctk.CTkFrame(left_panel)
        self.qa_frame.pack(fill="both", expand=True, pady=10)
        
        ctk.CTkLabel(
            self.qa_frame,
            text="💬 생성된 질문들",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w", pady=(0, 10))
        
        self.qa_scroll = ctk.CTkScrollableFrame(self.qa_frame, height=250)
        self.qa_scroll.pack(fill="both", expand=True)
        
        # 문서 생성 버튼들
        doc_button_frame = ctk.CTkFrame(left_panel)
        doc_button_frame.pack(fill="x", pady=10)
        
        self.generate_prd_btn = ctk.CTkButton(
            doc_button_frame,
            text="📄 PRD 생성",
            command=self.request_prd,
            state="disabled",
            width=150
        )
        self.generate_prd_btn.pack(side="left", padx=2)
        
        self.generate_trd_btn = ctk.CTkButton(
            doc_button_frame,
            text="🛠️ TRD 생성",
            command=self.request_trd,
            state="disabled",
            width=150
        )
        self.generate_trd_btn.pack(side="left", padx=2)
        
        self.generate_todo_btn = ctk.CTkButton(
            doc_button_frame,
            text="✅ TODO 생성",
            command=self.request_todo,
            state="disabled",
            width=150
        )
        self.generate_todo_btn.pack(side="left", padx=2)
        
        # 우측: 결과 영역
        right_panel = ctk.CTkFrame(content, width=600)
        right_panel.pack(side="right", fill="both", expand=True)
        
        # 상태 표시
        self.status_frame = ctk.CTkFrame(right_panel, height=50)
        self.status_frame.pack(fill="x", pady=(0, 10))
        
        self.status_label = ctk.CTkLabel(
            self.status_frame,
            text="🟢 준비됨",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.status_label.pack(pady=10)
        
        self.timer_label = ctk.CTkLabel(
            self.status_frame,
            text="",
            font=ctk.CTkFont(size=12)
        )
        self.timer_label.pack()
        
        # 탭뷰
        self.tabview = ctk.CTkTabview(right_panel)
        self.tabview.pack(fill="both", expand=True)
        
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
    
    def log(self, message):
        """로그 메시지 추가"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert("end", f"[{timestamp}] {message}\n")
        self.log_text.see("end")
    
    def start_timer(self):
        """타이머 시작"""
        self.start_time = time.time()
        self.update_timer()
    
    def update_timer(self):
        """타이머 업데이트"""
        if self.waiting_for_response:
            elapsed = int(time.time() - self.start_time)
            self.timer_label.configure(text=f"⏱️ 경과 시간: {elapsed}초")
            self.root.after(1000, self.update_timer)
    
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
        
        self.log(f"✅ 질문 생성 요청 전송")
        self.log(f"📋 프로젝트: {self.project_description}")
        self.log(f"⏳ Claude Code가 실제로 생성 중... (15초~1분 소요)")
        
        self.status_label.configure(text="🔄 Claude가 질문 생성 중...")
        self.generate_questions_btn.configure(state="disabled")
        self.waiting_for_response = True
        self.start_timer()
    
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
        
        self.log(f"✅ PRD 생성 요청 전송")
        self.log(f"⏳ Claude Code가 실제로 작성 중... (30초~2분 소요)")
        
        self.status_label.configure(text="🔄 Claude가 PRD 작성 중...")
        self.generate_prd_btn.configure(state="disabled")
        self.waiting_for_response = True
        self.start_timer()
    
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
        
        self.log(f"✅ TRD 생성 요청 전송")
        self.log(f"⏳ Claude Code가 실제로 작성 중... (30초~2분 소요)")
        
        self.status_label.configure(text="🔄 Claude가 TRD 작성 중...")
        self.generate_trd_btn.configure(state="disabled")
        self.waiting_for_response = True
        self.start_timer()
    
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
        
        self.log(f"✅ TODO 생성 요청 전송")
        self.log(f"⏳ Claude Code가 실제로 작성 중... (20초~1분 소요)")
        
        self.status_label.configure(text="🔄 Claude가 TODO 작성 중...")
        self.generate_todo_btn.configure(state="disabled")
        self.waiting_for_response = True
        self.start_timer()
    
    def monitor_responses(self):
        """응답 파일 모니터링"""
        while True:
            try:
                # 각 응답 타입별로 확인
                for doc_type in ["questions", "prd", "trd", "todo"]:
                    response_file = self.comm_dir / f"response_{doc_type}.txt"
                    
                    if response_file.exists():
                        # 파일이 완전히 쓰여질 때까지 대기
                        time.sleep(0.5)
                        
                        with open(response_file, "r", encoding="utf-8") as f:
                            content = f.read()
                        
                        if content.strip():
                            self.process_response(doc_type, content)
                            response_file.unlink()  # 처리 후 삭제
                
            except Exception as e:
                self.log(f"⚠️ 모니터링 오류: {str(e)}")
            
            time.sleep(1)
    
    def process_response(self, doc_type, content):
        """응답 처리"""
        self.waiting_for_response = False
        elapsed = int(time.time() - self.start_time) if hasattr(self, 'start_time') else 0
        
        if doc_type == "questions":
            try:
                questions = json.loads(content)
                self.display_questions(questions.get("questions", []))
                self.log(f"✅ 질문 생성 완료! (소요 시간: {elapsed}초)")
                self.status_label.configure(text="✅ 질문 생성 완료")
                self.generate_questions_btn.configure(state="normal")
            except json.JSONDecodeError:
                self.log(f"⚠️ 질문 파싱 오류")
        
        elif doc_type == "prd":
            self.generated_docs["prd"] = content
            self.prd_text.delete("0.0", "end")
            self.prd_text.insert("0.0", content)
            self.log(f"✅ PRD 생성 완료! (소요 시간: {elapsed}초)")
            self.status_label.configure(text="✅ PRD 생성 완료")
            self.generate_prd_btn.configure(state="normal")
            self.generate_trd_btn.configure(state="normal")
            self.tabview.set("PRD")
        
        elif doc_type == "trd":
            self.generated_docs["trd"] = content
            self.trd_text.delete("0.0", "end")
            self.trd_text.insert("0.0", content)
            self.log(f"✅ TRD 생성 완료! (소요 시간: {elapsed}초)")
            self.status_label.configure(text="✅ TRD 생성 완료")
            self.generate_trd_btn.configure(state="normal")
            self.generate_todo_btn.configure(state="normal")
            self.tabview.set("TRD")
        
        elif doc_type == "todo":
            self.generated_docs["todo"] = content
            self.todo_text.delete("0.0", "end")
            self.todo_text.insert("0.0", content)
            self.log(f"✅ TODO 생성 완료! (소요 시간: {elapsed}초)")
            self.status_label.configure(text="✅ 모든 문서 생성 완료!")
            self.generate_todo_btn.configure(state="normal")
            self.tabview.set("TODO")
    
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
            
            # 선택지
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
    ║     FirstVibe Real-Time System           ║
    ║     Claude Code가 실제로 생성합니다      ║
    ╚══════════════════════════════════════════╝
    
    ⚠️ 중요: Claude Code 터미널에서 실행하세요!
    
    사용법:
    1. GUI에서 프로젝트 설명 입력
    2. "Claude가 질문 생성" 버튼 클릭
    3. Claude Code가 실제로 생성 (15초~1분)
    4. 생성된 질문에 답변
    5. PRD, TRD, TODO 생성 요청
    """)
    
    app = FirstVibeRealTime()
    app.run()