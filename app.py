import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 1. 全局設定：強制使用寬版與深色主題感
st.set_page_config(page_title="Stock Dashboard", layout="centered", initial_sidebar_state="expanded")

# 隱藏預設的 Streamlit 選單與底部浮水印，讓畫面更像獨立 App
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# 2. 側邊欄：模擬 App 的底部或漢堡選單導覽
st.sidebar.title("投資儀表板")
page = st.sidebar.radio("切換頁面", ["🌍 總經與大盤", "📊 市場與籌碼", "📈 個股詳情"])

st.sidebar.markdown("---")
st.sidebar.caption("UI/UX Design Assignment")

# ==========================================
# 頁面一：總經與大盤
# ==========================================
if page == "🌍 總經與大盤":
    st.header("總經局勢")
    
    # 全球指數 (使用 columns 排版)
    st.subheader("全球連動指數")
    col1, col2, col3 = st.columns(3)
    col1.metric("台灣加權", "21,450.32", "+1.25%")
    col2.metric("道瓊工業", "39,065.26", "-0.15%")
    col3.metric("納斯達克", "16,920.58", "+0.85%")
    
    st.markdown("---")
    
    # 總體經濟指標
    st.subheader("關鍵經濟指標")
    col4, col5, col6 = st.columns(3)
    col4.metric("VIX 恐慌指數", "12.45", "-5.2%", delta_color="inverse") # 恐慌指數下跌是好事(綠色)
    col5.metric("美國 CPI (年增)", "3.4%", "-0.1%", delta_color="inverse")
    col6.metric("聯準會基準利率", "5.25%", "0.00%", delta_color="off")
    
    st.markdown("---")
    
    # 市場日程與新聞
    col7, col8 = st.columns([1, 1])
    with col7:
        st.subheader("📅 近期日程")
        st.info("06/18 - 台積電除息交易日")
        st.warning("06/20 - 聯準會 FOMC 會議紀要")
    with col8:
        st.subheader("📰 經濟大新聞")
        st.markdown("- **[10 分鐘前]** NVIDIA 財報超預期，帶動 AI 概念股齊揚。")
        st.markdown("- **[1 小時前]** 台灣 4 月外銷訂單連三紅，半導體需求強勁。")

# ==========================================
# 頁面二：市場動態與籌碼
# ==========================================
elif page == "📊 市場與籌碼":
    st.header("資金流向與板塊")
    
    # 產業板塊樹狀圖 (Treemap)
    st.subheader("今日資金佔比 (產業分佈)")
    # 模擬資料
    sector_data = pd.DataFrame({
        'Sector': ['AI 伺服器', '半導體設備', '記憶體', '金融', '航運', '生技'],
        'Value': [45, 25, 10, 10, 5, 5]
    })
    fig_tree = px.treemap(sector_data, path=['Sector'], values='Value', 
                          color_discrete_sequence=['#1f77b4', '#00E6B8', '#FF4F6A', '#333333'])
    fig_tree.update_layout(margin=dict(t=0, l=0, r=0, b=0), paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_tree, use_container_width=True)
    
    st.markdown("---")
    
    # 法人買賣超長條圖
    st.subheader("三大法人買賣超 (億元)")
    inst_data = pd.DataFrame({
        '法人': ['外資', '投信', '自營商'],
        '買賣超': [150.5, 32.4, -45.6]
    })
    # 設定顏色：大於0為綠(薄荷綠)，小於0為紅(霓虹紅)
    inst_data['Color'] = inst_data['買賣超'].apply(lambda x: '#00E6B8' if x > 0 else '#FF4F6A')
    fig_bar = go.Figure(go.Bar(
        x=inst_data['法人'], y=inst_data['買賣超'], 
        marker_color=inst_data['Color']
    ))
    fig_bar.update_layout(height=300, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_bar, use_container_width=True)

# ==========================================
# 頁面三：個股詳情
# ==========================================
elif page == "📈 個股詳情":
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title("台積電")
    with col2:
        st.title("2330.TW")
    
    st.metric("目前報價", "871.00", "+21.00 (+2.48%)")
    
    # 這裡可以替換成我們上一步用 mplfinance 畫出的 K 線圖片
    # 為了展示順暢，這裡先放一個模擬的面積圖作為佔位
    chart_data = pd.DataFrame([850, 855, 840, 860, 871], columns=['Price'])
    st.area_chart(chart_data, color="#00E6B8") 
    
    # 使用 Tab 切換籌碼面與基本面
    tab1, tab2 = st.tabs(["📊 籌碼面", "💼 產業分析"])
    
    with tab1:
        st.markdown("##### 近五日法人籌碼流向")
        st.bar_chart(pd.DataFrame({
            '外資': [12, 15, -5, 20, 25],
            '投信': [3, 4, 4, 5, 6]
        }))
        
    with tab2:
        col3, col4 = st.columns(2)
        with col3:
            st.markdown("##### 盈利來源佔比")
            # 圓餅圖
            rev_data = pd.DataFrame({'Category': ['HPC', 'Smartphone', 'IoT/Auto'], 'Value': [45, 35, 20]})
            fig_pie = px.pie(rev_data, values='Value', names='Category', hole=0.5, 
                             color_discrete_sequence=['#007AFF', '#00E6B8', '#555555'])
            fig_pie.update_layout(margin=dict(t=0, l=0, r=0, b=0), paper_bgcolor="rgba(0,0,0,0)", showlegend=False)
            st.plotly_chart(fig_pie, use_container_width=True)
            
        with col4:
            st.markdown("##### 外資投行目標價")
            st.progress(0.7) # 模擬價格滑桿區間
            st.caption("低標: 800 | 現價: 871 | 高標: 1050")
            
            st.markdown("##### 未來前景")
            st.markdown("- 3奈米先進製程產能滿載")
            st.markdown("- 全球 AI 伺服器晶片需求強勁")
