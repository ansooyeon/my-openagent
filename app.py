import streamlit as st
import os

# 페이지 설정
st.set_page_config(page_title="Omo Agent Orchestrator GUI", page_icon="🤖", layout="wide")

st.title("🤖 Multi-Agent Orchestration 통합 제어 시스템")
st.caption("컴퓨터융합개론 12주차 실습 1 - Oh-My-OpenAgent GUI 프로그램")

# 레이아웃 분할
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🛠️ 1. Sub-Agent 생성 및 페르소나 설정")
    agent_name = st.text_input("Sub-Agent 이름 설정:", value="ocr-coder")
    
    st.markdown("##### 📝 System Prompt & Constraints (AGENTS.md 기준)")
    persona = st.text_area(
        "에이전트 역할정의 (Persona):",
        value="You are the implementation subagent for this repository. Make the smallest coherent change that solves the task. Follow AGENTS.md, including Python 3.12, type hints for function signatures, PEP 8 style.",
        height=120
    )
    
    st.markdown("##### 🔐 보안 및 명령어 권한 제어 (Permissions)")
    bash_allow = st.text_input("허용할 Bash 명령어 (Allow):", value="pwd, ls, find, git status")
    bash_deny = st.text_input("차단할 Bash 명령어 (Deny):", value="rm -rf, format")

with col2:
    st.subheader("🚀 2. Orchestrator 메인 제어반")
    main_task = st.text_area(
        "Orchestrator에게 내릴 전체 마스터 작업(InputTask)을 입력하세요:",
        placeholder="예: docs 폴더의 마크다운 소스들을 검증하고 완료되면 자동으로 git push 스킬을 실행해줘."
    )
    
    st.divider()
    
    if st.button("🤖 오케스트레이션(자동화) 시작", type="primary", use_container_width=True):
        if main_task:
            st.success("🎯 Orchestrator 가동 완료! 하위 작업 분배를 시작합니다.")
            
            # 진행 과정 시뮬레이션
            with st.status("Sub-Agents 협업 프로세스 진행 중...", expanded=True) as status:
                st.write(f"🔄 [Orchestrator] 마스터 작업 분석 중...")
                st.write(f"🔍 [Sub-Agent: Explorer] '.opencode' 내의 에이전트 스펙트리 스캔 완료.")
                st.write(f"💻 [Sub-Agent: {agent_name}] 지정된 페르소나 및 제한 조건 가동.")
                st.write(f"🛡️ [Security] 검증 실행: 입력된 쉘 명령어 보안 체크 통과.")
                st.write(f"⚙️ [Skill Engine] 'git push 자동화 Skill' 트리거 바인딩 완료.")
                status.update(label="✨ 모든 자동화 프로세스 완료!", state="complete", expanded=True)
            
            # 최종 Output 시각화
            st.subheader("📊최종 실행 결과 (Output)")
            st.code(f"""
[INFO] Task Execution Result: SUCCESS
[Target Agent] : {agent_name}
[Executed Skill]: Git Automation Sync
[Status]        : 원격 레포지토리 동기화 완료 및 파일 파이프라인 빌드 정상 종료.
            """)
        else:
            st.warning("⚠️ 수행할 마스터 작업을 먼저 입력한 후 버튼을 눌러주세요.")

# 하단에 현재 오픈소스 파일 트리 요약 노출 (교수님 자료 5~6p 매칭)
st.divider()
st.subheader("📂 현재 프로젝트 하위 폴더/에이전트 트리 상태")
st.text("""
oh-my-openagent/
├── .agents/               # Sub-agent 프롬프트 및 설정 파일 저장소
├── .opencode/             # 핵심 코어 엔진 설정 경로
├── src/                   # 메인 Orchestrator 및 로직 소스코드
└── AGENTS.md              # 에이전트 개발 및 협업 컨벤션 가이드라인
""")