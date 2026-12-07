"""Kiểm hình thức trước khi nộp Lab 22: đủ file, đủ mục, không còn ô trống, mục Nguồn có đường dẫn.

Script KHÔNG kiểm case có thật hay nguồn có nói đúng điều bạn viết. Phần đó bạn tự kiểm.
"""
import sys

from _chung import (BRIEF, CHUA_DU, GOC, HARM, NGANH, NGAY, URL, bo_comment, cac_dong_bang,
                    chu_y, dat, doc, loi, tim_hang)


def kiem_readme():
    print("README.md · mục 1 Thông tin đầu bài")
    p = GOC / "README.md"
    if not p.exists():
        loi("thiếu README.md"); return 1
    text = doc(p)
    so_loi = 0
    gia_tri = {}
    for nhan in ["Họ và tên", "Mã học viên", "Lớp", "Ngành đã chọn"]:
        dong = next((d for d in text.splitlines() if d.strip().startswith(f"- {nhan}:")), None)
        gia_tri[nhan] = bo_comment(dong.split(":", 1)[1]) if dong else ""
        if not gia_tri[nhan]:
            loi(f"chưa điền '{nhan}'"); so_loi += 1
    nganh = gia_tri["Ngành đã chọn"].lower()
    if nganh:
        khop = [n for n in NGANH if n.split(" / ")[0].lower() in nganh]
        if len(khop) != 1:
            loi("'Ngành đã chọn' phải là đúng một ngành trong danh sách của đề"); so_loi += 1
    if so_loi == 0:
        dat(f"đủ thông tin, ngành: {gia_tri['Ngành đã chọn']}")
    return so_loi


def kiem_snapshot():
    print("\nngay-22/2-industry-snapshot.md · mục 2")
    p = NGAY / "2-industry-snapshot.md"
    if not p.exists():
        loi("thiếu file"); return 1
    text = doc(p)
    so_loi = 0
    for i, nhan in enumerate(["tác hại chính", "high stakes", "Dữ liệu nhạy cảm", "human review"], 1):
        o = tim_hang(text, i, nhan)
        if o is None:
            loi(f"thiếu dòng {i} ({nhan})"); so_loi += 1
        elif not bo_comment(o):
            loi(f"dòng {i} ({nhan}) còn trống"); so_loi += 1
    if so_loi == 0:
        dat("đủ 4 dòng, đã điền")
    return so_loi


def kiem_case(ten, bat_buoc):
    print(f"\nngay-22/{ten}")
    p = NGAY / ten
    if not p.exists():
        loi("thiếu file"); return 1, None
    text = doc(p)
    if not bat_buoc and "Không làm case 3" in text and "## Brief Case" not in text:
        dat("ghi không làm case 3"); return 0, None
    so_loi = 0
    tieu_de = text.splitlines()[0] if text else ""
    if not bo_comment(tieu_de.split("—", 1)[-1]):
        loi("chưa điền tên case ở dòng tiêu đề"); so_loi += 1
    for i, nhan in enumerate(BRIEF, 1):
        o = tim_hang(text, i, nhan)
        if o is None:
            loi(f"Brief Case thiếu mục {i}. {nhan}"); so_loi += 1
        elif not bo_comment(o):
            loi(f"Brief Case mục {i}. {nhan} còn trống"); so_loi += 1
    nguon = bo_comment(tim_hang(text, 6, "Nguồn") or "")
    urls = set(URL.findall(nguon))
    if nguon and not urls:
        loi("mục 6. Nguồn chưa có đường dẫn http(s)"); so_loi += 1
    for i, nhan in enumerate(HARM, 1):
        o = tim_hang(text, i, nhan)
        if o is None:
            loi(f"Harm Map thiếu trường {i}. {nhan}"); so_loi += 1
        elif not bo_comment(o):
            loi(f"Harm Map trường {i}. {nhan} còn trống"); so_loi += 1
    chua_du = sum(1 for i, nhan in enumerate(HARM[6:10], 7)
                  if CHUA_DU.lower() in bo_comment(tim_hang(text, i, nhan) or "").lower())
    if so_loi == 0:
        dat(f"đủ 7 mục Brief Case, 11 trường Harm Map, {len(urls)} đường dẫn nguồn")
        if chua_du:
            chu_y(f"{chua_du}/4 trường Severity–Frequency ghi '{CHUA_DU}': nhớ giải thích ở trường 11")
    return so_loi, urls


def kiem_bang_ban():
    print("\nngay-22/6-bang-tong-hop-ban.md · mục 6")
    p = NGAY / "6-bang-tong-hop-ban.md"
    if not p.exists():
        loi("thiếu file"); return 1
    text = doc(p)
    so_loi = 0
    for nhan in ["Bàn số", "Thành viên và ngành"]:
        dong = next((d for d in text.splitlines() if d.strip().startswith(f"- {nhan}:")), "")
        if not bo_comment(dong.split(":", 1)[-1]) if dong else True:
            loi(f"chưa điền '{nhan}'"); so_loi += 1
    cau_hoi = ["high-stakes hơn", "hay lặp lại", "hay bắt đầu lỗi", "human-in-the-loop"]
    hang = cac_dong_bang(text)
    for ch in cau_hoi:
        h = next((o for o in hang if ch.replace("-", " ") in o[0].replace("-", " ").lower()), None)
        if h is None:
            loi(f"thiếu câu hỏi '{ch}'"); so_loi += 1
        elif len(h) < 3 or not bo_comment(h[1]) or not bo_comment(h[2]):
            loi(f"câu '{h[0]}' thiếu kết luận hoặc case dẫn chứng"); so_loi += 1
    if so_loi == 0:
        dat("đủ 4 kết luận, mỗi kết luận có case dẫn chứng")
    return so_loi


def kiem_ai_log():
    print("\nngay-22/AI_SUPPORT_LOG.md")
    p = NGAY / "AI_SUPPORT_LOG.md"
    if not p.exists():
        loi("thiếu file"); return 1
    if "<!-- Điền" in doc(p):
        loi("còn chỗ <!-- Điền -->; không dùng AI thì ghi 'Không dùng AI trong bài này.'"); return 1
    dat("đã điền")
    return 0


def main():
    so_loi = kiem_readme() + kiem_snapshot()
    url_theo_case = {}
    for ten, bat_buoc in [("3-case-1.md", True), ("4-case-2.md", True), ("5-case-3.md", False)]:
        l, urls = kiem_case(ten, bat_buoc)
        so_loi += l
        if urls:
            url_theo_case[ten] = urls
    ten_case = list(url_theo_case)
    if len(ten_case) > 1:
        print("\nKiểm các case là sự kiện khác nhau")
    trung = False
    for i, a in enumerate(ten_case):
        for b in ten_case[i + 1:]:
            chung = url_theo_case[a] & url_theo_case[b]
            if chung:
                chu_y(f"{a} và {b} dùng chung nguồn {', '.join(sorted(chung))}: "
                      "kiểm lại đây có phải hai sự kiện khác nhau không")
                trung = True
    if len(ten_case) > 1 and not trung:
        dat("các case không dùng chung đường dẫn nguồn")
    so_loi += kiem_bang_ban() + kiem_ai_log()
    print("\nSẵn sàng nộp" if so_loi == 0 else f"\nCòn {so_loi} lỗi, sửa trước khi nộp")
    print("Script chỉ kiểm hình thức. Tự trả lời 8 câu tự soi ở RUBRIC.md trước khi nộp.")
    return 1 if so_loi else 0


if __name__ == "__main__":
    sys.exit(main())
