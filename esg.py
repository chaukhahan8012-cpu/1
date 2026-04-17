import streamlit as st
import pandas as pd
import time

# Cấu hình trang
st.set_page_config(page_title="AgriLoop Traceability Demo", layout="centered")

st.title("🛡️ AgriLoop: Mô Phỏng Truy Xuất Nguồn Gốc")
st.info("Phiên bản Demo: Mô phỏng quy trình số hóa chuỗi cung ứng")

# PHẦN 1: HIỂN THỊ MÃ QR (ẢNH TĨNH)
st.subheader("1. Mã QR định danh lô hàng")
st.image("https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=AgriLoop-Batch-HUB-2026", 
         caption="Mã QR định danh lô hàng AL-2026", width=200)

# PHẦN 2: NÚT BẤM MÔ PHỎNG QUÉT MÃ
st.write("---")
st.subheader("2. Thao tác của khách hàng/Nhà máy")
if st.button("🔍 MÔ PHỎNG QUÉT MÃ (SCAN)"):
    with st.spinner('Đang truy xuất dữ liệu từ hệ thống...'):
        time.sleep(1.5) # Tạo hiệu ứng load cho thật
        
        st.success("✅ Truy xuất thành công lô hàng: AL-2026-HUB")
        
        # PHẦN 3: HIỆN KẾT QUẢ TRUY XUẤT
        col1, col2 = st.columns(2)
        col1.metric("Nguồn gốc", "Trang trại Hân")
        col2.metric("Chất lượng", "Loại A (Đã duyệt)")
        
        st.write("**📜 Nhật ký hành trình số (Digital Ledger):**")
        data = [
            {"Thời gian": "17/04/2026 08:00", "Hành động": "Thu gom phế phẩm", "Vị trí": "Lâm Đồng"},
            {"Thời gian": "17/04/2026 13:00", "Hành động": "Kiểm định & Đóng gói", "Vị trí": "Điểm tập kết HUB"},
            {"Thời gian": "17/04/2026 17:00", "Hành động": "Giao hàng thành công", "Vị trí": "Nhà máy Bio-Fuel X"}
        ]
        st.table(pd.DataFrame(data))
        
        st.warning("💡 Dữ liệu này được lưu trữ để phục vụ báo cáo ESG và minh bạch hóa chuỗi cung ứng.")
