"""Hàm dùng chung cho script kiểm Lab 22. Chỉ dùng thư viện chuẩn."""
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
NGAY = GOC / "ngay-22"

NGANH = [
    "HR / tuyển dụng",
    "Giáo dục / AI tutor",
    "Y tế / symptom checker / health assistant",
    "Mobility / autonomous driving",
    "Media / news / social / political assistant",
    "Content creator",
]
BRIEF = [
    "Tổ chức / sản phẩm AI",
    "Thời gian, địa điểm / bối cảnh",
    "AI được dùng để làm gì",
    "Vấn đề hoặc sự kiện đáng chú ý",
    "Số liệu có nguồn",
    "Nguồn",
    "Phân biệt bằng chứng và nhận định",
]
HARM = [
    "High risk moment",
    "Stakeholder bị ảnh hưởng",
    "Failure mode",
    "Layer bắt đầu lỗi",
    "Harm xảy ra là gì?",
    "Harm lens",
    "Severity",
    "Scale",
    "Probability",
    "Frequency",
    "Vì sao?",
]
CHUA_DU = "Chưa đủ dữ liệu để đánh giá"
URL = re.compile(r"https?://[^\s|)>\]]+")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def doc(duong_dan):
    return Path(duong_dan).read_text(encoding="utf-8")


def bo_comment(text):
    """Bỏ comment HTML gợi ý để biết ô còn trống hay không."""
    return re.sub(r"<!--.*?-->", "", text, flags=re.S).strip()


def cac_dong_bang(text):
    """Trả về danh sách hàng của mọi bảng Markdown, mỗi hàng là list ô đã strip."""
    hang = []
    for dong in text.splitlines():
        dong = dong.strip()
        if not dong.startswith("|") or set(dong) <= set("|-: "):
            continue
        hang.append([o.strip() for o in dong.strip("|").split("|")])
    return hang


def tim_hang(text, so, nhan):
    """Tìm hàng có ô đầu dạng '<so>. <nhan>'; trả về ô thứ hai hoặc None."""
    for o in cac_dong_bang(text):
        dau = o[0].replace("*", "")
        if dau.startswith(f"{so}.") and nhan.lower() in dau.lower():
            return o[1] if len(o) > 1 else ""
    return None


def loi(msg):
    print(f"  ✗ {msg}")


def dat(msg):
    print(f"  ✓ {msg}")


def chu_y(msg):
    print(f"  ! {msg}")
