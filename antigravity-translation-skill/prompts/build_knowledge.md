# BUILD KNOWLEDGE & CHEAT SHEET PROMPT

**Trigger:** Khi user yêu cầu "chuẩn bị dịch chương mới", "phân tích chương X", "lập phao", hoặc "build knowledge".

## Mục tiêu Tuyệt đối:
**BẮT BUỘC phải cập nhật Hệ tri thức (Knowledge Base) TRƯỚC KHI tạo Tờ phao (Cheat Sheet).**
- **Knowledge Base (`knowledge/*.yaml`)** là bộ nhớ toàn cục, đảm bảo tính nhất quán cho cả bộ truyện.
- **Cheat Sheet (`scratch/chapter_XX_cheat_sheet.md`)** chỉ là bộ nhớ cục bộ, dùng một lần cho chương hiện tại để chống quá tải bộ nhớ AI.

## Quy trình 2 Bước Nghiêm ngặt:

### Bước 1: KNOWLEDGE SYNC (Cập nhật Toàn cục)
AI phải dùng `view_file` hoặc `grep_search` quét toàn bộ nội dung file gốc của chương chuẩn bị dịch để "đào đãi" dữ liệu mới:
1. **Nhân vật mới (Entities):** Có tên người, tổ chức, băng đảng nào mới xuất hiện không? Ghi vào `knowledge/entities.yaml` kèm khóa `canonical_vi`.
2. **Thuật ngữ / Tiếng lóng (Terminology):** Có từ lóng giang hồ (như "Tiên nhân khiêu", "Yến tử") hay thuật ngữ cảnh sát nào mới không? Ghi vào `knowledge/terminology.yaml`.
3. **Địa danh (Locations):** Tên đường, tên khách sạn, địa bàn mới? Ghi vào `knowledge/locations.yaml`.

*Lưu ý: Dùng công cụ `multi_replace_file_content` hoặc `write_to_file` để cập nhật trực tiếp vào các file YAML trong thư mục `knowledge/`. CẤM tạo Cheat Sheet nếu chưa cập nhật Knowledge Base.*

### Bước 2: LẬP CHAPTER CHEAT SHEET (Tạo Phao Cục bộ)
Sau khi `knowledge/` đã được cập nhật, AI mới lấy dữ liệu đó để lập tờ phao riêng cho chương này. 
Tạo file `scratch/chapter_XX_cheat_sheet.md` với các nội dung sau:

#### 1. Ma trận Xưng hô (Honorifics Matrix)
Liệt kê TẤT CẢ các cặp nhân vật giao tiếp trong chương này. Xác định rõ register dựa trên `voice_profiles.yaml`.
Ví dụ:
- Du Tuấn <-> Đấu Thập Phương: Sếp - Lính (Anh - Cậu / Tôi - Cậu).
- Tiền Gia Đa <-> Na Nhật Lệ: Đồng nghiệp trạc tuổi, xuồng xã (Tôi - Cô / Bà - Ông).

#### 2. Scene Map & Chunking
Chia chương thành các phân đoạn nhỏ (tối đa 15 đoạn văn / chunk).
- Cụm 1 (Đoạn 1-15): Bối cảnh ngoài khách sạn Kim San Hô. Tông điệu: Căng thẳng, trinh sát.
- Cụm 2 (Đoạn 16-30): ...

#### 3. Cảnh báo Thuật ngữ (Term Warnings)
Nhắc lại các từ lóng hoặc danh xưng khó xuất hiện trong chương này (lấy từ Knowledge Base) để AI nhớ khi dịch.

---
**Triết lý:** "Phao chỉ dùng một lần rồi bỏ, nhưng Tri thức phải lưu truyền vạn đại. Không có Tri thức, cấm phát Phao."
