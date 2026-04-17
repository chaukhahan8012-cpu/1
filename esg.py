import streamlit as st
import pandas as pd
import numpy as np
import time

# 1. CẤU HÌNH GIAO DIỆN CHUẨN DOANH NGHIỆP
st.set_page_config(page_title="AgriLoop Enterprise Portal", layout="wide")

# CSS để "nhuộm" lại giao diện cho chuyên nghiệp
st.markdown("""
    <style>
    .main { background-color: #f4f7f6; }
    .stMetric { background-color: #ffffff; padding: 20px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
    h1, h2, h3 { color: #1e3a8a; font-family: 'Segoe UI', sans-serif; }
    </style>
    """, unsafe_allow_html=True)

# SIDEBAR ĐIỀU HƯỚNG
st.sidebar.title("💎 AgriLoop Pro")
menu = st.sidebar.selectbox("PHÂN QUYỀN HỆ THỐNG:", ["Tổng quan Chiến lược", "Truy xuất Nguồn gốc", "Tối ưu Vận hành"])

# --- TAB 1: TỔNG QUAN CHIẾN LƯỢC (BIỂU ĐỒ SỐ LIỆU) ---
if menu == "Tổng quan Chiến lược":
    st.title("📊 Báo cáo Hiệu suất Chuỗi cung ứng (Quarterly)")
    
    # Chỉ số tổng hợp
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Tổng sản lượng Q1", "1,250 Tấn", "+15%")
    m2.metric("Tỷ lệ khớp đơn", "94.2%", "+2.1%")
    m3.metric("Chi phí Logistics", "$-12,400", "-18%")
    m4.metric("Giảm phát thải CO2", "450 kg", "Mục tiêu đạt 100%")

    st.write("### Biểu đồ Tăng trưởng Nguồn cung theo Quý")
    # Giả lập dữ liệu thống kê
    chart_data = pd.DataFrame({
        'Quý': ['Q1-2025', 'Q2-2025', 'Q3-2025', 'Q4-2025', 'Q1-2026'],
        'Sản lượng (Tấn)': [800, 950, 1100, 1050, 1250],
        'Lợi nhuận ($)': [5000, 6200, 7500, 7100, 8900]
    }).set_index('Quý')
    
    st.line_chart(chart_data)
    st.caption("Dữ liệu được cập nhật từ hệ thống ERP trung tâm.")

# --- TAB 2: TRUY XUẤT NGUỒN GỐC (THÔNG SỐ SENSOR) ---
elif menu == "Truy xuất Nguồn gốc":
    st.title("🆔 Hệ thống Truy xuất Nguồn gốc Kỹ thuật số")
    
    c1, c2 = st.columns([1, 2])
    with c1:
        st.image("https://api.qrserver.com/v1/create-qr-code/?size=250x250&data=AgriLoop-Batch-2026-HUB", 
                 caption="Mã QR định danh lô hàng", width=250)
        batch_id = st.text_input("Dán mã ID hoặc Quét mã:", "BATCH-AL-HUB-2026")
        
    with c2:
        st.subheader("🌡️ Thông số Kiểm định Môi trường (Real-time)")
        s1, s2, s3 = st.columns(3)
        s1.metric("Độ ẩm (Humidity)", "12.5%", "Đạt chuẩn")
        s2.metric("Nhiệt độ (Temp)", "28.4°C", "Ổn định")
        s3.metric("Tạp chất", "1.2%", "An toàn")

        st.write("### Nhật ký hành trình chi tiết")
        history = pd.DataFrame([
            {"Thời gian": "17/04/2026 08:30", "Sự kiện": "Thu gom tại Farm Châu Khả Hân", "Trạng thái": "Xác thực GPS"},
            {"Thời gian": "17/04/2026 11:00", "Sự kiện": "Kiểm tra chất lượng (Sensor)", "Trạng thái": "Độ ẩm 12.5%"},
            {"Thời gian": "17/04/2026 14:45", "Sự kiện": "Xuất kho đi Nhà máy Alpha", "Trạng thái": "Xe tải số 05"},
            {"Thời gian": "17/04/2026 17:00", "Sự kiện": "Giao hàng thành công", "Trạng thái": "Ký nhận điện tử"}
        ])
        st.dataframe(history, use_container_width=True)

# --- TAB 3: TỐI ƯU VẬN HÀNH ---
elif menu == "Tối ưu Vận hành":
    st.title("🚚 Điều hành Logistics thông minh")
    st.info("Hệ thống tự động ghép chuyến (Pooling) để tối ưu chi phí.")
    # (Có thể dán lại code bản đồ ArcLayer cũ vào đây)
