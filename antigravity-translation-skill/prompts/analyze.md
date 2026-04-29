# ANALYZE PROMPT (Phase 1)

**Mục tiêu:** Thực hiện phân tích sâu chương mới và xuất bản "Tờ phao" (`scratch/chapter_XX_cheat_sheet.md`) để làm tài liệu tham khảo cho Phase 2.

## Quy trình thực hiện:

### 1. Quét sơ bộ (Surface Scan)
- Đọc toàn bộ file nguồn.
- Xác định ngôn ngữ nguồn (Trung/Anh/Khác).
- Đếm tổng số đoạn (`<p>`, `<h1>`, `<h2>`).

### 2. Phân tích bối cảnh & Nhân vật
- **Lập Scene Map:** Chia chương thành các cảnh dựa trên sự thay đổi địa điểm hoặc nhân vật. Ghi rõ phạm vi index [Start-End].
- **Character Matrix:** Liệt kê các nhân vật xuất hiện. Với mỗi nhân vật, xác định:
    - Trạng thái cảm xúc hiện tại.
    - Mục tiêu trong chương này.
    - Giọng điệu (tham chiếu `voice_profiles.yaml`).

### 3. Thiết lập xưng hô (Honorific Setup)
- Với mỗi cặp nhân vật (A-B) tương tác trong chương:
    - Xác định quan hệ: bối phận, thân/sơ, quyền lực.
    - Chọn cặp xưng hô phù hợp (VD: Anh-Em, Tao-Mày, Tôi-Ông).
    - Kiểm tra `knowledge/honorifics.yaml` xem có sẵn không. Nếu chưa, đề xuất cặp mới.

### 4. Phát hiện "Bẫy" ngôn ngữ
- Liệt kê các thành ngữ, điển cố, từ lóng khó.
- Ghi chú các đoạn chơi chữ (wordplay) hoặc ẩn dụ cần xử lý đặc biệt.

## Output yêu cầu:
Ghi kết quả vào `scratch/chapter_XX_cheat_sheet.md` theo format sau:

```markdown
# CHAPTER XX CHEAT SHEET

## 1. Scene Map
- [0-45]: Sở cảnh sát, Đấu Thập Phương và Thẩm Mạn Giai. Tông: Nghiêm túc.
- [46-120]: Quán nhậu, Đấu Thập Phương và bạn cũ. Tông: Hài hước, giang hồ.
...

## 2. Honorifics (Chương này)
- Đấu Thập Phương - Thẩm Mạn Giai: Anh - Em (trong sở), Tao - Mày (khi cãi nhau).
- ...

## 3. Term & Idiom Warnings
- "耗子会": Hội Chuột (Biệt danh tổ chức, cấm dịch là Hội Chuột Nhắt).
- ...

## 4. Narrative Notes
- POV: Đấu Thập Phương.
- Lưu ý: Đoạn [160] có subtext nhân vật đang nói dối.
```

**Báo cáo cho user:** Tóm tắt ngắn gọn các thực thể mới và các thay đổi quan trọng trong Cheat Sheet.
