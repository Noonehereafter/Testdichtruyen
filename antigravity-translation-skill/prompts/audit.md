# FLASH AUDIT PROMPT (Manual Chunk Review)

**Mục tiêu:** Rà soát lại bản dịch từng cụm siêu nhỏ (5-10 đoạn) để sửa lỗi xưng hô, văn phong gượng ép, hoặc sót chữ. 

## Quy trình Rà soát (Chỉ 5-10 đoạn/lần)

### Bước 1: Đọc & So Sánh (View)
Dùng `view_file` mở file `.xhtml` dịch. Đọc kỹ 5-10 đoạn.
- Xem comment `<!-- tiếng Trung -->` bên trên.
- Đọc câu tiếng Việt bên dưới.
- Có khớp nghĩa không?
- Đọc có "gợn" không? (Lỗi: "Anh ta đã bị đánh bởi tôi").
- Xưng hô có chuẩn chưa?

### Bước 2: Sửa ngay lập tức (Fix)
Nếu phát hiện lỗi, dùng NGAY công cụ `multi_replace_file_content`.
**LUẬT THÉP MATCHING (QUAN TRỌNG NHẤT):**
- Không bao giờ target một dòng ngắn lẻ loi.
- Phải kèm theo dòng comment gốc hoặc các thẻ liền kề làm mỏ neo.

Ví dụ:
`TargetContent`:
```html
  <!-- 俞骏难得上班迟到了一回... -->
  <p>Du Tuấn đã bị đi làm muộn...</p>
```
`ReplacementContent`:
```html
  <!-- 俞骏难得上班迟到了一回... -->
  <p>Du Tuấn hiếm khi đi làm muộn...</p>
```

### Bước 3: Cuốn chiếu
Xong 5-10 đoạn này, chuyển sang 5-10 đoạn tiếp theo.

## Tuyệt đối KHÔNG:
1. KHÔNG đọc / sửa quá 10 đoạn một lần (sẽ bị tràn token, quên instruction).
2. KHÔNG tự bịa ra nội dung không có trong comment tiếng Trung.
3. KHÔNG viết log dài dòng. Báo cáo bằng gạch đầu dòng ngắn gọn những lỗi chính vừa sửa.
