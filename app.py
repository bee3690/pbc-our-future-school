import streamlit as st

# Cài đặt toàn trang
st.set_page_config(page_title="Ngôi Trường Tương Lai", page_icon="🏫", layout="wide")

# Tiêu đề chính
st.title("🏫 Ngôi Trường Tương Lai")
st.markdown("*Nơi giới hạn của tri thức bị phá bỏ bởi công nghệ.*")
st.markdown("---")

# Các khu vực học tập
st.header("Khám phá các Không Gian Học Tập")
tab1, tab2, tab3 = st.tabs(["💻 Tin Học Lượng Tử", "🧬 Sinh Học 3D", "🌍 Địa Lý Hologram"])

with tab1:
    st.subheader("Trung Tâm Lập Trình Lượng Tử")
    st.write("Học sinh xây dựng các mô hình AI và thuật toán lượng tử bằng cách tương tác trực tiếp với các khối dữ liệu 3D trôi nổi trong không gian ảo.")
    st.image("https://images.unsplash.com/photo-1550751827-4bd374c3f58b?q=80&w=800&auto=format&fit=crop", caption="Mô phỏng phòng Tin học VR")

with tab2:
    st.subheader("Sinh Học: Bio-Dome Thực Nghiệm")
    st.write("Nhà kính thông minh với hệ thống AI giám sát sự phát triển của cây. Soi kính hiển vi AR vào lá cây sẽ thấy ngay dòng chảy của diệp lục.")
    st.image("https://images.unsplash.com/photo-1530836369250-ef72038e48ed?q=80&w=800&auto=format&fit=crop", caption="Hệ sinh thái thu nhỏ")

with tab3:
    st.subheader("Địa Lý: Sa Bàn Hologram Toàn Cầu")
    st.write("Một quả địa cầu Hologram khổng lồ giữa phòng. Học sinh zoom vào bất cứ đâu để xem khí hậu, địa hình thời gian thực.")
    st.image("https://images.unsplash.com/photo-1524661135-423995f22d0b?q=80&w=800&auto=format&fit=crop", caption="Sa bàn địa lý 3D")

st.markdown("---")

# Khung Chatbot AI mô phỏng
st.subheader("🤖 Trợ lý AI của trường")
cau_hoi = st.text_input("Bạn muốn hỏi gì về các môn học?")

if st.button("Gửi câu hỏi"):
    if cau_hoi:
        st.success(f"Trợ lý AI đang phân tích câu hỏi: '{cau_hoi}'...")
        st.info("Ví dụ câu trả lời: Bạn có thể đăng ký môn học này tại mục Quản lý đào tạo.")
    else:
        st.warning("Vui lòng nhập câu hỏi trước khi gửi!")

# Hiệu ứng mây bay khi click
if st.button("Bấm vào đây để xem hiệu ứng chào mừng!"):
    st.balloons()