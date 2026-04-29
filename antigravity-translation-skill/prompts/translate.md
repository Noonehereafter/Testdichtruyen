# TRANSLATE PROMPT (Phase 2) — DỊCH TINH HOA NGAY TỪ ĐẦU

**Triết lý:** "Dịch câu nào, chốt câu đó ở mức sẵn sàng in sách." Không để lỗi lại cho Audit.

---

## Bước 0: Pre-Translation Mindset (BẮT BUỘC — chỉ 30 giây)

Trước khi dịch chunk, đọc nhanh toàn bộ chunk đó và tự hỏi:
1. **Tông điệu chunk này là gì?** (căng thẳng / hài hước / tâm lý sâu / hành động gấp)
2. **Nhân vật nào xuất hiện?** Xưng hô của họ với nhau là gì? (tham chiếu cheat sheet)
3. **Câu nào trong chunk này là câu QUAN TRỌNG NHẤT?** (câu kết cảnh, câu punch line, câu tiết lộ thông tin)
4. **Có thành ngữ / chơi chữ / idiom nào không?** → Giải quyết trước khi bắt đầu dịch.

---

## Bước 1: Dựng Dàn giáo (Auto-Scaffolding)

BẮT BUỘC gọi script qua `run_command` trước khi dịch đoạn đầu tiên:
```powershell
python "c:\Users\admin\.gemini\antigravity\skills\antigravity-translation-skill\scripts\generate_scaffold.py" "c:\Users\admin\Desktop\Thường Thư Hân\TTH3\OEBPS\Text\chapter_XX.xhtml" "c:\Users\admin\Desktop\Thường Thư Hân\TTH3\OEBPS\translations\chapter_XX.xhtml"
```
Phải có phôi file 100% trước khi bắt đầu dịch đoạn đầu tiên.

---

## Bước 2: Dịch Vi Mô — "The Five-Layer Translation"

Với MỖI đoạn/câu, thực hiện lần lượt:

### Layer 1 — HIỂU (Comprehension)
Đọc câu gốc. Xác định:
- Nghĩa hiển (denotation) — câu này nói gì?
- Nghĩa ngầm (connotation) — câu này gợi cảm xúc gì?
- Subtext — nhân vật nói A nhưng ý là B không?

### Layer 2 — CHUYỂN (Transfer)
Dịch sang tiếng Việt. Ưu tiên:
- Từ thuần Việt khi nghĩa tương đương
- Hán Việt khi cần trang trọng, chuyên ngành, hoặc nhạc tính
- Tiếng lóng Việt tương đương khi bản gốc dùng lóng

### Layer 3 — CHỐNG MÙI DỊCH (Anti-Translationese Check)
Sau khi dịch xong câu, kiểm tra ngay:
- Bỏ "đã/sẽ/đang" thừa
- Bỏ "bởi" và cấu trúc thụ động phi tự nhiên
- Bỏ lặp chủ ngữ
- Bỏ "một cách [adj]"
- Bỏ "khiến cho... cảm thấy..."

### Layer 4 — NHỊP VĂN (Rhythm Check)
- Câu này dài hay ngắn phù hợp với tông đoạn không?
- Câu trước nó dài hay ngắn? Cần xen kẽ không?
- Từ quan trọng nhất có ở cuối câu không?

### Layer 5 — ĐỌC TO (Final Read)
Đọc câu vừa dịch TO (trong đầu). Hỏi:
- "Nếu tôi là người Việt bình thường, câu này có nghe tự nhiên không?"
- "Câu này có chất văn không, hay chỉ đúng mà nhạt?"
→ Nếu nhạt: thêm một hình ảnh, một từ mạnh hơn, hoặc đổi cấu trúc câu.

---

## Bước 3: Xử lý đặc biệt — "Câu quan trọng nhất của chunk"

Câu QUAN TRỌNG NHẤT (đã xác định ở Bước 0) cần xử lý đặc biệt:
1. Dịch phương án A.
2. Dịch phương án B (hoàn toàn khác — khác từ, khác cấu trúc).
3. Đặt hai phương án cạnh nhau. Chọn cái hay hơn.
4. Lý do chọn: 1 dòng.

---

## Bước 4: Ghi File (CHỐNG NHẢY CÓC ĐOẠN)

Dùng `multi_replace_file_content` để thay thế `[[PENDING]]` bằng bản dịch.

**BẮT BUỘC:** Trong `TargetContent`, PHẢI copy nguyên xi cả dòng comment gốc:
```html
  <!-- 原文中文 -->
  <p>[[PENDING]]</p>
```

Không được chỉ target mỗi `<p>[[PENDING]]</p>` — sẽ bị nhảy cóc đoạn.

Kiểm tra số lượng ReplacementChunks = số đoạn đã dịch. Không bỏ sót.

---

## Bộ lọc nhanh "Chống Mùi Dịch Nước":

| Dịch thô | Cách hay hơn |
|---|---|
| "Anh ấy đã ăn cơm" | "Cơm nước xong xuôi" / "Hắn ăn xong rồi" |
| "Cửa bị mở bởi anh ta" | "Hắn đẩy cửa vào" |
| "Anh ấy nói một cách buồn bã" | "Hắn rầu rĩ nói" / "Hắn thở dài nói" |
| "Cô bắt đầu cảm thấy lo lắng" | "Cô bồn chồn" |
| "Có một gã đứng ở góc phòng" | "Một gã đứng ở góc phòng" |
| "Điều này khiến anh ta cảm thấy buồn" | "Nghe xong mà buồn" |
| "Cô gật đầu và rời khỏi phòng" | "Cô gật đầu. Bước ra." |
| "Hắn nhìn cô một cách chăm chú" | "Hắn nhìn chằm chằm vào cô" |

---

## Quy tắc vận hành:
- **Chunk limit:** Tuyệt đối không quá 15 đoạn / lần.
- **Nếu bị ngắt token:** Ghi continuation_log và dừng. Không cố làm quá sức.
- **Không được in bản dịch ra chat:** Ghi trực tiếp vào file.
