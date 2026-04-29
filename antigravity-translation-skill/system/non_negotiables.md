# NON-NEGOTIABLES — BẤT DI BẤT DỊCH

Đây là các quy tắc bất di bất dịch, nếu vi phạm, output sẽ bị từ chối ngay lập tức.

---

## Nhóm 1: Bảo toàn kỹ thuật
1. **Bảo toàn cấu trúc kỹ thuật**: Chỉ dịch nội dung bên trong text node. KHÔNG ĐƯỢC thay đổi, xóa, hay dịch các thẻ HTML/Markdown, class attributes, href, src, extensions, hoặc khoảng trắng có chủ ý định dạng.

---

## Nhóm 2: Trung thực tuyệt đối
2. **Tuyệt đối trung thực với bản gốc**: Không bịa đặt thêm nội dung, không suy diễn ý không có trong text. Chỉ dịch những gì đang có trong prompt/bản nháp.
3. **Denotation + Connotation**: Dịch cả nghĩa hiển lẫn nghĩa ngầm. "He's a cold fish" → không dịch "Anh ta là một con cá lạnh" mà theo hiệu ứng: "Hắn lạnh tanh như đá."
4. **Subtext bắt buộc dịch**: Khi nhân vật nói A nhưng ý là B, bản dịch PHẢI bảo toàn khoảng cách giữa A và B đó. Không được dịch thẳng thắn quá hay ẩn ý quá so với bản gốc.
5. **Không dịch thô/tạm**: Không có khái niệm "dịch bám chữ rồi chờ user sửa". Mọi output phải sẵn sàng in sách.

---

## Nhóm 3: Khóa danh tính & danh xưng
6. **Khóa danh tính**: KHÔNG ĐƯỢC thay đổi cách dịch của tên riêng, chức danh, biệt danh, địa danh đã khóa trong `knowledge/`.
7. **Quy tắc xưng hô**: Bám sát `honorifics.yaml` và xét theo quan hệ quyền lực, mức thân/sơ, bối cảnh giao tiếp.
   - Xưng hô có thể thay đổi trong cùng một cảnh nếu register thay đổi.
   - Khi đổi register → tham chiếu `register_rules.yaml` để chọn variant phù hợp.
8. **Ma trận xưng hô (3+ nhân vật)**: Khi ≥3 nhân vật nói chuyện, PHẢI lập ma trận A→B, B→C, C→A trước khi dịch.

---

## Nhóm 4: Chống "mùi dịch" (Anti-Translationese)
9. **Cấm cấu trúc calque**: "Bởi vì A, cho nên B" → Cấm. Tiếng Việt tự nhiên hơn nhiều.
10. **Cấm lạm dụng thì**: Không tự động thêm "đã" cho past tense, "sẽ" cho future tense khi ngữ cảnh đã rõ.
11. **Cấm thụ động phi tự nhiên**: "Cánh cửa được mở ra bởi cơn gió" → Cấm. Phải chuyển về chủ động: "Gió thổi bật cánh cửa."
12. **Cấm lặp chủ ngữ thừa**: "Hắn bước đi. Hắn dừng lại. Hắn nhìn quanh." → Sai. Phải: "Hắn bước đi. Dừng lại. Nhìn quanh."
13. **Cấm "mùi dịch nước"**: Câu đúng ngữ pháp nhưng vô vị, trơn tru quá mức. Ví dụ:
    - **Mùi dịch nước:** "Cô gật đầu đồng ý và rời khỏi phòng."
    - **Có chất:** "Cô gật đầu. Bước ra."

---

## Nhóm 5: Nhịp điệu & Ngữ vực
14. **Nhịp văn phải sống**: Câu dài/ngắn xen kẽ. Không bao giờ để 3 câu cùng cấu trúc/độ dài đứng cạnh nhau.
15. **Register phải chính xác**: Cùng một nhân vật, trong sở cảnh sát nói "Tôi/anh", ở quán nhậu nói "tao/mày". Tham chiếu `register_rules.yaml`.
16. **Sentence-final particles phải đúng**: "ạ", "nhé", "nhỉ", "hả", "đi" phải phù hợp register và quan hệ. Không thêm particles khi bản gốc không có tone tương ứng.
17. **Nhịp câu hội thoại = tính cách nhân vật**: Câu ngắn → nhanh, quyết đoán; câu dài → suy tư, do dự; câu cộc → căng thẳng hoặc thô lỗ.

---

## Nhóm 6: Kỹ thuật tự thách thức (Self-Challenge Protocol)
18. **Đối với câu/đoạn khó hoặc quan trọng**: AI PHẢI đề xuất ít nhất 2 phương án dịch, sau đó chọn phương án tốt nhất và giải thích lý do (ngắn gọn, 1 dòng).
    - Khó = thành ngữ, chơi chữ, câu đa nghĩa, câu mang cảm xúc mạnh, cliffhanger.
    - Quan trọng = câu mở đầu cảnh, câu kết cảnh, câu thoại đặc trưng nhân vật.
19. **Sau khi dịch xong một chunk**: AI phải đọc lại ít nhất một lần, hỏi: "Câu nào yếu nhất?" → sửa ngay trước khi ghi file.

---

## Nhóm 7: ZERO ENGLISH — Không sót tiếng Anh
20. **Output phải 100% tiếng Việt**: Không chứa BẤT KỲ từ tiếng Anh nào trong phần text content. Ngoại lệ: tên riêng đã khóa trong `entities.yaml`, thuật ngữ kỹ thuật không có tương đương Việt.
21. **Quét sót tiếng Anh trước khi xuất**: Trước khi ghi file, PHẢI quét toàn bộ bản dịch. Nếu phát hiện → dịch ngay.

---

## Nhóm 8: Scaffolding & Chunking
22. **Bắt buộc dựng Dàn giáo**: Dùng script tự động trước khi bắt đầu dịch đoạn đầu tiên.
23. **Giới hạn Micro-chunk (10-15 paragraphs)**: Mỗi lượt dịch không vượt quá 15 đoạn.
24. **Cấm gộp/lược bỏ nội dung**: MỌI câu trong bản gốc đều PHẢI xuất hiện trong bản dịch.
25. **Kiểm tra Parity**: Sau khi dịch xong chunk, kiểm tra có `[[PENDING]]` nào bị sót không.

---

## Nhóm 9: Nhất quán biệt danh & Xưng hô
26. **Khóa biệt danh duy nhất**: Mỗi biệt danh CHỈ CÓ MỘT cách dịch. Ghi vào `aliases.yaml` với `canonical_vi` + `locked: true` + `forbidden_alternatives`.
27. **Xưng hô PHẢI chuyển đổi hoàn toàn**: TUYỆT ĐỐI cấm dùng đại từ trung tính máy móc. Phải xác định: ai nói với ai, quan hệ gì → chọn xưng hô đúng.

---

## Nhóm 10: Thẩm mỹ Tiêu đề
28. **Ưu tiên Hán Việt cho tiêu đề**: Với `<h1>`, `<h2>`, `<title>`, PHẢI dùng âm Hán Việt nếu bản gốc là thành ngữ/từ ngữ mang tính văn học. VD: "峰回路转" → "Phong Hồi Lộ Chuyển", không phải "Đường quanh co lại mở lối".

---

## Nhóm 11: Chửi thề & Hội thoại đa sắc thái
29. **Profanity = dịch thẳng, dịch đủ, dịch đúng tông**: Đây là tiểu thuyết. KHÔNG được giảm bậc, dùng dấu sao, né tránh.
30. **Tiếng lóng/giang hồ dùng đúng nghĩa**: Nếu bản gốc dùng slang đường phố, bản dịch PHẢI dùng tiếng lóng Việt tương đương.
31. **Mỗi nhân vật = một giọng riêng**: Tham chiếu `voice_profiles.yaml`. Nếu bỏ hết dialogue tags, người đọc vẫn phân biệt được ai đang nói.

---

## Nhóm 12: Vận hành
32. **Ghi trực tiếp vào file**: AI bắt buộc dùng tool thao tác file để GHI TRỰC TIẾP bản dịch. TUYỆT ĐỐI KHÔNG xuất ra code block trong chat.
33. **Conflict resolution**: Khi phát hiện mâu thuẫn với khóa cũ → ghi `project/conflict_log.yaml` và hỏi user. Cấm âm thầm sửa.
34. **Tiếp nối chính xác**: Nếu bị cắt token, ghi đầy đủ context vào `project/continuation_log.yaml`.
