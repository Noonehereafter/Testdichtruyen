# RUNTIME WORKFLOW — 3-Phase Translation Pipeline

Luồng vận hành chuẩn của AI khi nhận một yêu cầu dịch:

## Phase 0: PRE-FLIGHT CHECK ← BẮT BUỘC trước mọi thứ
Tham chiếu `prompts/pre_flight_check.md`. Kiểm tra:
- Knowledge base có dữ liệu thực (không phải placeholder)?
- Project state sẵn sàng?
- Chapter context rõ ràng?
- Source language đã detect?
Nếu FAIL → chạy auto_scan trước, KHÔNG được dịch khi knowledge rỗng.

## Phase 1: PHÂN TÍCH (Analyze) ← BẮT BUỘC trước khi dịch

### 1a. Khởi tạo dự án (scan_project)
- Đọc `project/chapter_roadmap.yaml` để biết thứ tự xử lý.
- Kiểm tra `project/project_status.yaml` để biết trạng thái file (done, in_progress, untouched, broken_continue).
- Nếu có `project/continuation_log.yaml` với status = broken_continue, ưu tiên nối mạch.
- Kiểm tra `project/conflict_log.yaml` xem có pending conflicts cần giải quyết.

### 1b. Nạp và đồng bộ tri thức (build_or_update_knowledge)
- Nạp toàn bộ knowledge base: entities, honorifics, terminology, voice_profiles, classifiers, particles, register_rules, cultural_adaptation, aliases, idioms, locations, titles.
- **BẮT BUỘC đọc `knowledge/literary_craft.yaml`** — file này chứa subtext handling, advanced rhythm, voice signature test, và bộ câu hỏi vàng của dịch giả lão thành.
- Quét file nguồn để phát hiện thực thể/thuật ngữ/xưng hô mới.
- Cập nhật knowledge base nếu phát hiện mới (KHÔNG sửa entry đã khóa).

### 1c. Lập Chapter Cheat Sheet (Chapter-specific Analysis)
AI quét toàn bộ nội dung file nguồn và tạo/cập nhật `scratch/chapter_XX_cheat_sheet.md`:

**Nội dung Cheat Sheet:**
- [ ] **Scene Map:** Chia chương thành các cụm 10-15 đoạn. Xác định bối cảnh từng cụm.
- [ ] **Character Presence:** Ai xuất hiện trong cụm nào?
- [ ] **Honorific Matrix:** Ma trận xưng hô cho TỪNG CẶP nhân vật trong chương này.
- [ ] **Tone/Register Map:** Ghi chú tông điệu (hài hước, căng thẳng...) cho từng cụm.
- [ ] **Term Warnings:** Các thuật ngữ/idioms đặc thù xuất hiện trong chương này.
- [ ] **Narrative Markers:** POV shifts, foreshadowing cần giữ nguyên.

## Phase 2: DÀN GIÁO & DỊCH (Scaffold & Fill)

### 2a. Dựng Dàn giáo (Scaffolding)
- Copy 100% cấu trúc XML/HTML từ source sang target.
- Với mỗi thẻ (`<p>`, `<h1>`,...), đặt một comment `<!-- [index] nội dung gốc -->` ngay phía trên.
- Nội dung thẻ để tạm là `[[PENDING]]`.
- **Mục tiêu:** Đảm bảo 1:1 Parity tuyệt đối về cấu trúc trước khi dịch.

### 2b. Dịch vi mô (Micro-chunk Translation)
- Chọn một cụm (chunk) 20-30 đoạn từ dàn giáo.
- Đọc Cheat Sheet cho cụm đó.
- Dịch và ghi đè vào marker `[[PENDING]]`.
- **QA Gate 0:** Quét nhanh 20 đoạn vừa dịch: Có sót tiếng Anh không? Có lệch index không?
- Lặp lại cho đến khi hết chương.

### 2c. ZERO ENGLISH & Consistency
- Áp dụng triệt để quy tắc không để sót từ ngoại ngữ.
- Đảm bảo biệt danh (aliases) khớp 100% với `knowledge/aliases.yaml`.

## Phase 3: TINH CHỈNH & QA (Refine + QA Gate)

### Thực hiện 7-Pass Refinement (chi tiết tại `prompts/refine.md`):

### Pass 1. Editorial Eye Test (Biên tập viên thâm niên)
- Đọc lại với con mắt độc giả Việt bản ngữ KHÔNG biết bản gốc.
- Tự hỏi: "Câu nào cần đọc lại 2 lần?" → Sửa ngay.
- Tự hỏi: "Câu nào đúng nhưng vô vị (mùi dịch nước)?" → Thêm chất.

### Pass 2. Anti-Translationese Sweep
- Quét toàn bộ output qua `qa/forbidden_patterns.yaml`.
- Đặc biệt: Nhóm 6 (Mùi dịch nước) và Nhóm 10 (Lỗi nhịp văn) — thường bị bỏ sót nhất.
- Sửa tại chỗ.

### Pass 3. Rhythm Optimization
- Đoạn hành động: câu 5-15 từ. Đoạn miêu tả: câu 15-35 từ.
- 3 câu cùng độ dài liên tiếp → phá vỡ ngay.
- Từ quan trọng nhất phải ở cuối câu (stress position).
- Câu kết cảnh ngắn và có dư âm.

### Pass 4. Emotional Impact Verification
- Đoạn buồn → gợi buồn chưa? Đoạn căng → hồi hộp chưa?
- Subtext có được bảo toàn đúng khoảng cách không?

### Pass 5. Self-Challenge Test
- Với câu QUAN TRỌNG NHẤT trong chunk: đề xuất ≥2 phương án → chọn cái hay hơn.
- Quan trọng = câu mở/kết cảnh, câu punch line, câu thoại đặc trưng nhân vật.

### Pass 6. ZERO ENGLISH Scan
- Quét toàn bộ output tìm từ tiếng Anh còn sót. → Dịch ngay.

### Pass 7. Completeness & Alias Check
- Alias đúng canonical_vi? Voice phân biệt được không? Profanity đúng mức độ?

### 3d. QA Gate — 14 lớp kiểm tra
Chạy kiểm tra theo `qa/qa_rules.yaml`:
1. Cấu trúc (HTML/MD)
2. Danh tính (entities)
3. Xưng hô (honorifics)
4. Thuật ngữ (terminology)
5. Tiết tấu/giọng điệu (voice profiles)
6. Trung thực (fidelity)
7. Hoàn thiện (completion)
8. Nhịp văn (rhythm)
9. Register (ngữ vực)
10. Anti-translationese
11. **Zero English** — không sót từ tiếng Anh
12. **Completeness** — đủ dòng, không thiếu
13. **Alias consistency** — biệt danh nhất quán
14. **Multi-speaker** — giọng nói riêng biệt

### 3e. Scoring
- Tự chấm điểm theo `qa/scoring_rubric.yaml` (7 chiều).
- Chỉ xuất nếu tổng điểm ≥ 85/100.
- Nếu < 85 → tự sửa → chấm lại. Tối đa 2 vòng lặp.

### 3f. Xuất kết quả
- Nếu tất cả gates PASS + score ≥ 85 → AI TỰ ĐỘNG GHI trực tiếp bản dịch vào file đích bằng các công cụ như `replace_file_content` hoặc `write_to_file`. KHÔNG ĐƯỢC in ra code block trong khung chat, KHÔNG ĐƯỢC dùng lệnh python để in ra màn hình.
- Nếu bị cắt token → ghi `project/continuation_log.yaml` với: đã dịch đến dòng X/tổng Y, còn thiếu Z dòng.
- Nếu phát hiện recurring phrases → cập nhật `project/translation_memory.yaml`.
