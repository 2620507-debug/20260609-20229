import streamlit as st
import os

FILE = "boards_record.csv"

# 스트림릿 웹 페이지 설정
st.set_page_config(page_title="송판 기록 프로그램", page_icon="🪵", layout="centered")
st.title("🪵 송판 누적 및 잔여량 확인 프로그램")

# [리스트 사용] 파일에서 데이터 읽어와 두 개의 리스트로 관리
names_list = []
counts_list = []

if os.path.exists(FILE):
    with open(FILE, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()[1:]
        for line in lines:
            if line:
                n, c = line.split(",")
                names_list.append(n)        # 리스트 1: 이름 목록
                counts_list.append(int(c))   # 리스트 2: 깬 횟수 목록

# 사이드바에 데이터 초기화 기능 구현
st.sidebar.header("🔄 데이터 초기화")
target = st.sidebar.text_input("초기화할 이름을 입력하세요:").strip()
if st.sidebar.button("선택한 이름 초기화"):
    # [조건문] 초기화 대상이 리스트에 있는지 판단
    if target in names_list:
        idx = names_list.index(target)
        names_list.pop(idx)
        counts_list.pop(idx)
        st.sidebar.success(f"✨ {target}님 초기화 완료")
    else:
        st.sidebar.error("❌ 등록되지 않은 이름입니다.")

# 메인 화면: 데이터 입력 (input 역할)
st.subheader("📝 기록 입력")
name = st.text_input("이름을 입력하세요:").strip()
count_input = st.number_input("이번에 깬 송판 개수:", min_value=0, step=1, value=0)

if st.button("기록 저장 및 조회"):
    # [조건문] 입력값 예외 처리 및 데이터 누적 상황 판단
    if name == "":
        st.warning("⚠️ 이름을 입력해야 합니다.")
    else:
        if name in names_list:
            idx = names_list.index(name)
            counts_list[idx] += count_input  # 기존 데이터에 누적
        else:
            names_list.append(name)    # 새 사용자 추가
            counts_list.append(count_input)
        
        # [데이터 연산] 100+N 및 남은 개수 계산
        total = counts_list[names_list.index(name)]
        txt = f"{(total//100)*100}+{total%100}" if total >= 100 else str(total)
        rem = 100 - (total % 100) if total % 100 != 0 else 100
        
        # 결과 출력 (print 역할)
        st.markdown("---")
        st.success(f"🎯 **{name}**님의 현재 기록")
        col1, col2 = st.columns(2)
        col1.metric("🪵 총 깬 송판 수", f"{txt} 장")
        col2.metric("📦 다음 100장까지 남은 수", f"{rem} 장")
        st.markdown("---")

# [반복문] 변경된 리스트 데이터를 파일에 최종 저장
with open(FILE, "w", encoding="utf-8") as f:
    f.write("이름,개수\n")
    for i in range(len(names_list)):
        f.write(f"{names_list[i]},{counts_list[i]}\n")

# 현재 저장된 전체 데이터 현황을 표로 시각화 (선택 사항)
if names_list:
    st.subheader("📊 전체 기록 현황")
    st.table({"이름": names_list, "총 깬 횟수": counts_list})