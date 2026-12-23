import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

data = {
    'Ho_ten': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyen_can': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 8.5, 7.5, 8.0, 9.0],
    'Giua_ky': [7.5, 8.0, 6.5, 8.5, 7.0, 5.5, 8.0, 7.0, 7.5, 9.0],
    'Cuoi_ky': [8.0, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)
df['Tong_ket'] = (0.2 * df['Chuyen_can'] + 0.3 * df['Giua_ky'] + 0.5 * df['Cuoi_ky']).round(2)

def xep_loai(diem):
    if diem >= 8.5: return 'Giỏi'
    elif diem >= 7.0: return 'Khá'
    elif diem >= 5.0: return 'Trung bình'
    else: return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

st.subheader("2. Thống kê kết quả lớp")
diem_tb = df['Tong_ket'].mean()
sv_max = df.loc[df['Tong_ket'].idxmax()]
sv_min = df.loc[df['Tong_ket'].idxmin()]
so_dat = (df['Tong_ket'] >= 5.0).sum()

col1, col2 = st.columns(2)
col1.metric("Điểm tổng kết trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (≥ 5.0)", f"{so_dat} / {len(df)}")
st.write(f"🏆 **Sinh viên điểm cao nhất:** {sv_max['Ho_ten']} ({sv_max['Tong_ket']} điểm)")
st.write(f"📉 **Sinh viên điểm thấp nhất:** {sv_min['Ho_ten']} ({sv_min['Tong_ket']} điểm)")

st.subheader("3. Tra cứu điểm sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df['Ho_ten'])
sv_chon = df[df['Ho_ten'] == ten_chon].iloc[0]

st.info(
    f"**Họ tên:** {sv_chon['Ho_ten']} | "
    f"**Chuyên cần:** {sv_chon['Chuyen_can']} | "
    f"**Giữa kỳ:** {sv_chon['Giua_ky']} | "
    f"**Cuối kỳ:** {sv_chon['Cuoi_ky']} | "
    f"**Tổng kết:** {sv_chon['Tong_ket']} | "
    f"**Xếp loại:** {sv_chon['Xep_loai']}"
)

st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df['Ho_ten'], df['Tong_ket'], color='#5b9bd5')
ax.invert_yaxis()
ax.set_title('Điểm tổng kết của 10 sinh viên')
ax.set_xlabel('Điểm tổng kết')
ax.set_xlim(0, 10)
ax.grid(axis='x', linestyle='--', alpha=0.5)
st.pyplot(fig)

st.markdown("---")
st.caption("Người thực hiện: Võ Nguyễn Quỳnh Như - MSSV: 042308012711")
