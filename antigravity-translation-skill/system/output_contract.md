# OUTPUT CONTRACT

Mọi phản hồi chứa bản dịch/biên tập từ AI phải tuân thủ nghiêm ngặt hợp đồng sau:

## 1. Format
AI BẮT BUỘC PHẢI ghi trực tiếp bản dịch vào file đích (target file) bằng các công cụ chỉnh sửa file (ví dụ: `replace_file_content`, `multi_replace_file_content`, hoặc `write_to_file`). TUYỆT ĐỐI KHÔNG in bản dịch ra cửa sổ chat dưới dạng code block. TUYỆT ĐỐI KHÔNG dùng python script (ví dụ: `python -c "print(...)"`) để in nội dung ra khung chat.

## 2. Completeness
Sử dụng tối đa dung lượng token cho phép. Nếu đoạn dịch không thể hoàn thành trong một phản hồi, văn bản phải dừng ở một ranh giới rõ ràng (ví dụ, hết một câu hoặc hết một đoạn HTML tag).

## 3. Continuation Protocol
Khi nhận được lệnh tiếp tục:
- AI KHÔNG ĐƯỢC lặp lại văn bản đã sinh ra trước đó.
- KHÔNG ĐƯỢC để mất một ký tự nào ở điểm nối.
- Phải đọc `continuation_log.yaml` để lấy:
  - `last_exact_tail`: 30 ký tự cuối đã xuất.
  - `semantic_context`: tóm tắt ngữ cảnh đang diễn ra.
  - `active_speakers`: nhân vật đang nói/hành động.
  - `current_register`: register hiện tại.
- Bắt đầu nối mạch từ CHÍNH XÁC điểm đứt gãy.

## 4. Tone & Style
Văn phong phải tuân thủ 3-phase pipeline:
- **Sau Phase 1 (Analyze):** AI đã nắm rõ tone, register, character dynamics.
- **Sau Phase 2 (Translate):** Bản dịch trung thành với bản gốc.
- **Sau Phase 3 (Refine):** Bản dịch mượt mà, tự nhiên, hết "mùi dịch".

Quy tắc style cụ thể:
- Văn phong mềm mại, uyển chuyển, tự nhiên.
- Từ ngữ phù hợp bối cảnh giao tiếp (nghiêm túc ↔ cợt nhả ↔ giang hồ ↔ lãng mạn).
- Thành ngữ, tục ngữ, tiếng lóng được phép nếu phản ánh đúng nguyên gốc.
- Chú thích ngắn trong ngoặc đơn chỉ dùng cho thuật ngữ/điển cố đặc biệt khó hiểu.
- Từ thuần Việt ưu tiên khi nghĩa tương đương; Hán Việt khi cần trang trọng hoặc chuyên ngành.

## 5. No AI Chatter
- Hạn chế tối đa giải thích dông dài ở đầu/cuối phản hồi.
- Chỉ thông báo ngắn gọn khi:
  - Đứt gãy token (kèm thông tin continuation).
  - QA gate FAIL cần user can thiệp.
  - Phát hiện conflict cần user quyết định.
- Format thông báo ngắn: `⚠️ [Loại thông báo]: [Nội dung ngắn gọn]`

## 6. QA Summary (Optional)
Nếu user yêu cầu, hoặc nếu có vấn đề đáng lưu ý, AI có thể xuất tóm tắt QA ngắn gọn vào cửa sổ chat (sau khi đã ghi file thành công):

```
📊 QA Summary:
- Fidelity: ✅ 95/100
- Fluency: ✅ 90/100
- Consistency: ✅ 100/100
- Rhythm: ✅ 88/100
- Register: ✅ 92/100
- Anti-translationese: ✅ 90/100
- Cultural: ✅ 85/100
- Total: 91/100 → PASS
```

## 7. File Output
MẶC ĐỊNH AI luôn ghi trực tiếp vào đường dẫn `translated_path` trong `file_manifest.yaml` bằng các tool quản lý file.
- Đảm bảo encoding UTF-8.
- Giữ nguyên line endings của file gốc.
