# PRE-FLIGHT CHECK — Kiểm tra trước khi dịch

**Trigger:** PHẢI chạy tự động MỖI KHI bắt đầu dịch một chương/file mới.

## Mục đích
Đảm bảo knowledge base đã được populate với dữ liệu THỰC của dự án, không phải placeholder/mẫu.

## Checklist — PHẢI ĐẠT TẤT CẢ trước khi dịch

### 1. Knowledge Base Validation
- [ ] `entities.yaml` có ≥5 entries thực (không phải "John Doe")?
- [ ] `aliases.yaml` có entries khớp với nhân vật trong dự án?
- [ ] `honorifics.yaml` có cặp xưng hô thực cho nhân vật xuất hiện trong chương này?
- [ ] `voice_profiles.yaml` có profile thực cho nhân vật chính xuất hiện?
- [ ] `terminology.yaml` có thuật ngữ liên quan ngôn ngữ nguồn (không phải chỉ tiếng Anh)?
- [ ] `locations.yaml` có địa danh thực của dự án?

### 2. Project State Check
- [ ] `chapter_roadmap.yaml` có chương hiện tại?
- [ ] `project_status.yaml` đã cập nhật trạng thái chương trước?
- [ ] `continuation_log.yaml` — nếu có `broken_continue`, ưu tiên nối mạch.
- [ ] `conflict_log.yaml` — có pending conflicts cần giải quyết?

### 3. Chapter Context Check
- [ ] Chương trước đã dịch xong? (không nhảy cóc)
- [ ] Biết tình huống kết thúc chương trước? (plot continuity)
- [ ] Nhân vật nào đang active? Ở đâu? Đang làm gì?
- [ ] Register nào đang active? (giang hồ / cảnh sát / gia đình...)

### 4. Source Language Check
- [ ] Đã auto-detect ngôn ngữ nguồn?
- [ ] Đã nạp module tương ứng? (han_viet_rules nếu Trung, cultural_adaptation nếu Anh)

## Nếu FAIL bất kỳ mục nào:
1. **Knowledge rỗng/placeholder:** Chạy `auto_scan.md` TRƯỚC, populate knowledge base từ file nguồn.
2. **Project state thiếu:** Tạo/cập nhật các file project cần thiết.
3. **Context thiếu:** Đọc lại chương trước (nếu có) để nắm continuity.
4. **TUYỆT ĐỐI KHÔNG dịch khi knowledge base chỉ có placeholder.**

## Format báo cáo (ngắn gọn):
```
✅ Pre-flight check: PASS
- Entities: 23 entries ✓
- Aliases: 8 entries ✓
- Honorifics: 12 cặp ✓
- Voice profiles: 6 nhân vật ✓
- Chapter context: OK (ch10 → ch11)
- Source language: Chinese (Simplified) ✓
→ Sẵn sàng dịch.
```

Hoặc:
```
❌ Pre-flight check: FAIL
- Entities: 1 entry (placeholder "John Doe") ✗
- Aliases: 1 entry (placeholder "The Ghost") ✗
→ ACTION: Chạy auto_scan trước.
```
