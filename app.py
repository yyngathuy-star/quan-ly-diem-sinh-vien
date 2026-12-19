
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tạo dữ liệu 10 sinh viên
data = {
    "Ho_ten": ["An", "Binh", "Chi", "Dung", "Ha", "Lan", "Minh", "Nam", "Phuc", "Trang"],
    "Chuyen_can": [8, 9, 7, 8, 9, 6, 8, 7, 9, 10],
    "Giua_ky": [7, 8, 8, 9, 7, 8, 9, 8, 7, 9],
    "Cuoi_ky": [9, 8, 9, 8, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
)

# 3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. Thống kê
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

# 5. Giao diện Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

st.subheader("Thống kê kết quả")
st.write("Điểm trung bình của lớp:", round(diem_tb, 2))
st.write("Sinh viên cao nhất:", sv_cao_nhat["Ho_ten"], "-", round(sv_cao_nhat["Tong_ket"], 2))
st.write("Sinh viên thấp nhất:", sv_thap_nhat["Ho_ten"], "-", round(sv_thap_nhat["Tong_ket"], 2))
st.write("Số sinh viên đạt:", so_sv_dat)

# 6. Chọn sinh viên
st.subheader("Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"])

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", round(sv["Tong_ket"], 2))
st.write("Xếp loại:", sv["Xep_loai"])

# 7. Biểu đồ điểm
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("DIEM TONG KET CUA 10 SINH VIEN")
ax.set_xlabel("Ho va ten sinh vien")
ax.set_ylabel("Diem tong ket")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)

st.pyplot(fig)

# 8. Thông tin người tạo
st.caption("Người tạo: Trần Thị Thuý Nga | MSSV: 042308008937")
