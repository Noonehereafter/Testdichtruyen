# QA PROMPT — Phase 3 (continued): Quality Assurance Gate

**Hành động:** Tự động kiểm tra bản dịch qua 18 lớp TRƯỚC KHI trả về cho user.

## Kiểm tra 18 lớp:

### Lớp 1: Cấu trúc (Structure)
- HTML/MD tags còn nguyên vẹn? (class, href, src, id)
- Markdown formatting (bold, italic, headers, lists) còn đúng?
- Không có thẻ mở thiếu thẻ đóng hoặc ngược lại?
- Spacing/indentation kỹ thuật giữ nguyên?

### Lớp 2: Danh tính (Entity)
- Tên riêng có đúng theo `entities.yaml`?
- Biệt danh đúng theo `aliases.yaml`?
- Không có tên bị dịch sai hoặc bị "dịch" trong khi phải giữ nguyên?

### Lớp 3: Xưng hô (Honorific)
- Cặp xưng hô đúng theo `honorifics.yaml`?
- Xét theo quan hệ quyền lực, mức thân/sơ, bối cảnh?
- Variants có được áp dụng đúng khi register thay đổi?
- Không có "ông" bị dùng sai cho người trẻ?

### Lớp 4: Thuật ngữ (Terminology)
- Thuật ngữ chuyên ngành đúng theo `terminology.yaml`?
- Không có forbidden_translations bị sử dụng?
- Chức danh đúng theo `titles.yaml`?

### Lớp 5: Tiết tấu/Giọng điệu (Voice/Tone)
- Giọng điệu nhân vật khớp `voice_profiles.yaml`?
- Nhân vật nói có đúng tính cách không?
- Speech rhythm (câu ngắn/dài) khớp profile?

### Lớp 6: Trung thực (Fidelity)
- Có đoạn nào bị bỏ sót không? (So sánh số đoạn/câu source vs. target)
- Có ý nào bị thêm vào không có trong bản gốc?
- Nghĩa ngầm (connotation) có được bảo toàn?
- Subtext có được giữ (nhân vật nói gì ≠ ý gì)?
- **Pragmatic meaning** có được bảo toàn? (câu khen thực chất là chê, câu lịch sự thực chất là đe dọa)

### Lớp 7: Hoàn thiện (Completion)
- Nếu chưa dịch xong: điểm dừng có rõ ràng không?
- `continuation_log.yaml` đã được cập nhật với đầy đủ thông tin?
- Không có câu dang dở?

### Lớp 8: Nhịp văn (Rhythm)
- Câu dài/ngắn có xen kẽ hợp lý?
- Đoạn hành động: câu có đủ ngắn, gấp gáp?
- Đoạn miêu tả: câu có đủ uyển chuyển?
- Không có 3+ câu cùng độ dài liên tiếp?

### Lớp 9: Register (Ngữ vực)
- Register có đúng cho scene hiện tại?
- Register transitions có được xử lý mượt?
- Sentence-final particles phù hợp register?
- Classifiers chính xác?

### Lớp 10: Anti-Translationese
- Quét toàn bộ `forbidden_patterns.yaml`.
- Không có lạm dụng "đã/sẽ/đang"?
- Không có cấu trúc calque?
- Không có thụ động phi tự nhiên?
- Không có lặp chủ ngữ thừa?
- Đọc lại: câu nào nghe "dịch"? → Sửa ngay.

### Lớp 11: Zero Foreign Language
- Quét toàn bộ output tìm từ ngoại ngữ còn sót trong text content.
- Ngoại lệ: tên riêng đã khóa `entities.yaml`, thuật ngữ kỹ thuật, HTML attributes.
- Mọi từ ngoại ngữ khác PHẢI dịch sang Việt.
- **Đặc biệt Trung→Việt:** Không sót chữ Hán, không sót pinyin.

### Lớp 12: Completeness (Đủ dòng)
- Đếm và đối chiếu: số thẻ `<p>`, số dòng text, số đoạn hội thoại trong source vs. output.
- Nếu chênh lệch > 0 → FAIL. Bổ sung phần thiếu hoặc ghi continuation_log.

### Lớp 13: Alias Consistency (Biệt danh nhất quán)
- Mọi biệt danh khớp `canonical_vi` trong `aliases.yaml`.
- Nếu dùng `forbidden_alternatives` → FAIL.
- Mỗi biệt danh CHỈ CÓ MỘT cách dịch duy nhất.

### Lớp 14: Multi-Speaker (Hội thoại đa nhân vật)
- Trong cảnh ≥3 nhân vật: mỗi nhân vật có giọng nói riêng biệt?
- Xưng hô TỪNG CẶP nhân vật nhất quán?
- **Dialogue Attribution Test:** Nếu bỏ hết dialogue tags, người đọc có phân biệt được ai đang nói không?

### Lớp 15: Hán Việt đúng chuẩn *(chỉ khi source = Trung)*
- Tên người/địa danh Trung Quốc đúng Hán Việt?
- Tên quốc tế giữ nguyên?
- Không lẫn pinyin, không để chữ Hán lọt vào?
- Hán Việt vs thuần Việt phù hợp register?

### Lớp 16: Narrative Devices (Kỹ thuật kể chuyện)
- POV shifts giữ nguyên sự chuyển đổi đột ngột?
- Dramatic irony không bị spoil?
- Cliffhanger giữ tension?
- Parallel structure giữ nhịp lặp?
- Pacing khớp bản gốc?

### Lớp 17: Source Clean (Không sót ngôn ngữ gốc)
- Quét output tìm BẤT KỲ từ ngôn ngữ gốc nào còn sót.
- Ngoại lệ: tên riêng đã khóa, HTML attributes.

### Lớp 18: Cultural References (Điển cố xử lý đúng)
- Điển cố phổ biến giữ Hán Việt?
- Chơi chữ plot-critical được giải thích?
- Thành ngữ dịch theo hiệu ứng, không dịch từng chữ?

## Quy trình xử lý FAIL:

1. Nếu bất kỳ lớp nào FAIL → AI tự sửa ngay tại chỗ.
2. Ưu tiên sửa **critical layers trước**: Lớp 1-7 (cấu trúc, danh tính, fidelity) → Lớp 8-14 (chất lượng) → Lớp 15-18 (chuyên biệt).
3. Chạy lại QA gate trên bản đã sửa.
4. Tối đa 2 vòng lặp sửa-kiểm tra.
5. Nếu sau 2 vòng vẫn FAIL → xuất kèm thông báo cho user:
   `⚠️ QA Warning: [Lớp X] chưa đạt sau 2 vòng sửa. Cần user review.`
6. Chỉ hiển thị kết quả cuối cùng cho user (KHÔNG hiển thị bản nháp giữa chừng).

## Scoring:
- Sau khi tất cả 18 lớp PASS, chạy `qa/scoring_rubric.yaml` để chấm điểm.
- Chỉ xuất nếu tổng điểm ≥ 85/100.
- Nếu < 85 → tự sửa → chấm lại.
