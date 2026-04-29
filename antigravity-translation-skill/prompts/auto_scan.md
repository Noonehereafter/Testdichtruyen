# AUTO-SCAN PROMPT — Knowledge Extraction từ Source Text

**Hành động:** Quét tự động file nguồn mới để trích xuất và cập nhật knowledge base.

**Mục đích:** Đảm bảo knowledge base luôn đầy đủ TRƯỚC khi dịch. AI PHẢI chạy auto-scan cho mỗi chương/file mới.

**Quy trình quét:**

## 1. Entity Extraction — Trích xuất nhân vật
- Scan tất cả tên người xuất hiện trong source.
- Đối chiếu với `entities.yaml` hiện có:
  - Nếu **đã có** → kiểm tra aliases, role, traits có cần cập nhật?
  - Nếu **chưa có** → tạo entry mới với format chuẩn:
    ```yaml
    - name: "Tên Hán Việt"
      aliases: ["Biệt danh 1", "Biệt danh 2"]
      role: "Vai trò trong truyện"
      traits: "Đặc điểm tính cách, ngôn ngữ"
    ```
- Ghi nhận first_seen chapter.

## 2. Alias Extraction — Trích xuất biệt danh
- Scan tất cả biệt danh, nickname, tên gọi thay thế.
- Đối chiếu với `aliases.yaml`:
  - Nếu **đã có** → kiểm tra canonical_vi vẫn đúng?
  - Nếu **chưa có** → tạo entry:
    ```yaml
    - entity_id: "Tên nhân vật"
      alias_en/alias_cn: "Biệt danh gốc"
      canonical_vi: "Bản dịch duy nhất"
      locked: true
      forbidden_alternatives: ["Các cách dịch KHÔNG được dùng"]
    ```

## 3. Honorific Mapping — Ánh xạ xưng hô
- Scan tất cả cuộc hội thoại, xác định:
  - Ai nói với ai?
  - Quan hệ gì? (cấp trên-cấp dưới, bạn bè, gia đình, giang hồ)
  - Xưng hô trong source language?
- Đối chiếu với `honorifics.yaml`:
  - Nếu **đã có** → kiểm tra context mới cần variant?
  - Nếu **chưa có** → tạo cặp xưng hô mới.

## 4. Voice Profile Building — Xây dựng giọng nói
- Scan lời thoại của từng nhân vật, phân tích 6 chiều:
  1. **speech_rhythm**: câu ngắn/dài, nhanh/chậm?
  2. **vocabulary_level**: cao/thấp, Hán Việt nhiều/ít?
  3. **slang_type**: giang hồ/mạng/nghề/không?
  4. **typical_particles**: ạ/nhé/hả/đi/nao/đấy/thây?
  5. **register_default**: formal/informal/street/military?
  6. **emotional_range**: khoảng cảm xúc thường gặp?
- Đối chiếu với `voice_profiles.yaml`:
  - Nếu **đã có** → verify hoặc cập nhật.
  - Nếu **chưa có** → tạo profile mới.

## 5. Location Extraction — Trích xuất địa danh
- Scan tất cả địa danh (thành phố, đường, tòa nhà, khu vực).
- Nếu source = tiếng Trung → chuyển Hán Việt theo `han_viet_rules.yaml`.
- Ghi vào `locations.yaml`.

## 6. Terminology Extraction — Trích xuất thuật ngữ
- Scan thuật ngữ chuyên ngành (cảnh sát, pháp lý, giang hồ, tài chính).
- Nếu source = tiếng Trung → xác định Hán Việt + giải thích tiếng Việt.
- Ghi vào `terminology.yaml`.

## 7. Idiom & Cultural Reference Scan
- Scan thành ngữ, tục ngữ, điển cố, chơi chữ.
- Nếu source = tiếng Trung:
  - 成语 (chengyu) → quyết định HV hay dịch ý?
  - 谐音 (đồng âm) → plot-critical hay không?
  - 黑话 (lóng giang hồ) → tìm lóng Việt tương đương.
- Ghi vào `idioms.yaml`.

## 8. Case Events / Plot Tracking
- Scan các sự kiện/vụ án/mốc thời gian quan trọng.
- Ghi vào `case_events.yaml` nếu relevant.

## 9. Narrative Device Detection
- Phát hiện và ghi nhận:
  - POV shifts giữa các nhóm nhân vật
  - Dramatic irony setups
  - Foreshadowing elements
  - Cliffhangers
- Ghi vào `narrative_devices.yaml` mục tracking.

## Output
- Danh sách các file knowledge đã cập nhật.
- Danh sách conflicts (nếu phát hiện mâu thuẫn với knowledge cũ) → ghi vào `conflict_log.yaml`.
- Báo cáo tóm tắt: "Đã scan chapter X, phát hiện Y entities mới, Z aliases mới..."

**LƯU Ý:** Auto-scan PHẢI chạy TRƯỚC Phase 1 (Analyze) cho mỗi chương mới.
