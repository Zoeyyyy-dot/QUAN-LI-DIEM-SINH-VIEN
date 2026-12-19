import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Họ và tên": [
        "Nguyễn Kim Ngân",
        "Mai Nguyễn Hữu Mạnh",
        "Trịnh Thị Thanh Thanh",
        "Trần Minh Dũng",
        "Nguyễn Ngọc Tường Vy",
        "Dương Minh Trí",
        "Nguyễn Ngọc Diệu My",
        "Trần Thái Ân",
        "Trương Hoài Nam",
        "Trương Hoài Bảo Ngọc"
    ],
    "Chuyên cần": [10, 8, 6, 4, 9, 5, 10, 3, 7, 2],
    "Giữa kỳ": [9.5, 8, 6.5, 4, 9, 5, 10, 3, 7, 2],
    "Cuối kỳ": [10, 8.5, 6, 3, 9.5, 4, 10, 2, 7.5, 1]
}

df = pd.DataFrame(data)
df.index = range(1, 11)

df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("Danh sách bảng điểm HKI")
st.dataframe(df, use_container_width=True)

st.subheader("Thống kê điểm")

diem_trung_binh = df["Tổng kết"].mean()
diem_cao_nhat = df["Tổng kết"].max()
diem_thap_nhat = df["Tổng kết"].min()
so_sinh_vien_dat = (df["Tổng kết"] >= 5).sum()

st.metric("Điểm trung bình lớp", round(diem_trung_binh, 2))

st.write("Sinh viên có điểm cao nhất:")
st.dataframe(df[df["Tổng kết"] == diem_cao_nhat])

st.write("Sinh viên có điểm thấp nhất:")
st.dataframe(df[df["Tổng kết"] == diem_thap_nhat])

st.metric("Số sinh viên đạt", int(so_sinh_vien_dat))

st.subheader("Tra cứu điểm sinh viên")

sinh_vien = st.selectbox(
    "Chọn sinh viên:",
    df["Họ và tên"]
)

ket_qua = df[df["Họ và tên"] == sinh_vien].iloc[0]

st.write("Họ và tên:", ket_qua["Họ và tên"])
st.write("Điểm chuyên cần:", ket_qua["Chuyên cần"])
st.write("Điểm giữa kỳ:", ket_qua["Giữa kỳ"])
st.write("Điểm cuối kỳ:", ket_qua["Cuối kỳ"])
st.write("Điểm tổng kết:", round(ket_qua["Tổng kết"], 2))
st.write("Xếp loại:", ket_qua["Xếp loại"])

st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 6))
ax.barh(df["Họ và tên"], df["Tổng kết"])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_xlim(0, 10)

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()
st.caption("Người tạo ứng dụng: Nguyễn Phan Ngọc Diễm")
st.caption("MSSV: 051308012201")
