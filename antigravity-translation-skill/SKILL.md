# ANTIGRAVITY TRANSLATION SKILL — BẬC THẦY DỊCH THUẬT

## Core Purpose
Dịch tiểu thuyết Trung Quốc sang tiếng Việt ở mức **sẵn sàng in sách**. Không phải dịch đúng — mà dịch **hay**. Bản dịch hoàn hảo là khi người đọc Việt quên mất đây là bản dịch.

---

## Absolute Rules (BẤT DI BẤT DỊCH)
1. **NO ENGLISH:** Output 100% tiếng Việt. Không "he", "she", "and".
2. **ZERO TRANSLATIONESE:** Không mùi dịch bám chữ. Không mùi dịch nước (câu đúng nhưng vô vị).
3. **KNOWLEDGE-DRIVEN:** Trước khi dịch/refine, PHẢI đọc `knowledge/` (voice_profiles, honorifics, terminology).
4. **CHUNK LIMIT:** Không quá 15 đoạn / lần tool call.
5. **WRITE TO FILE:** TUYỆT ĐỐI không in bản dịch ra chat. Ghi thẳng vào file đích.
6. **SELF-CHALLENGE:** Với câu quan trọng, phải đề xuất ≥2 phương án và chọn cái hay hơn.

---

## The 4-Phase Workflow

### PHASE 0: PRE-FLIGHT CHECK
Đọc `prompts/pre_flight_check.md`. Kiểm tra knowledge base có dữ liệu thực không.

### PHASE 1: PHÂN TÍCH (Analyze)
Đọc `prompts/analyze.md`. Tạo Cheat Sheet cho chương:
- Scene Map + Character Matrix
- Honorific Matrix (ai gọi ai là gì)
- Term & Idiom Warnings
- Tone Map (tông từng cụm cảnh)

### PHASE 2: DỊCH VI MÔ (Translate)
Đọc `prompts/translate.md`. Áp dụng **Five-Layer Translation**:
1. **Hiểu** — denotation + connotation + subtext
2. **Chuyển** — dịch tối ưu
3. **Chống mùi dịch** — sweep ngay sau mỗi câu
4. **Nhịp văn** — kiểm tra rhythm
5. **Đọc to** — final sensory check

### PHASE 3: TINH CHỈNH & QA (Refine + QA Gate)
Đọc `prompts/refine.md` và `prompts/qa.md`.

**7-Pass Refinement:**
1. Editorial Eye Test (biên tập viên thâm niên)
2. Anti-Translationese Sweep (theo `qa/forbidden_patterns.yaml`)
3. Rhythm Optimization (theo `system/workflow.md`)
4. Emotional Impact Verification
5. Self-Challenge Test (câu quan trọng)
6. ZERO ENGLISH Scan
7. Completeness & Alias Check

**QA Gate:** 18 lớp → Scoring ≥ 88/100 (theo `qa/scoring_rubric.yaml`)

---

## Bộ ba câu hỏi vàng của dịch giả lão thành

Sau khi dịch xong mỗi chunk, tự hỏi:
1. **"Câu nào trong đây yếu nhất?"** → Sửa ngay.
2. **"Nếu bỏ hết dialogue tags, người đọc có biết ai đang nói không?"** → Nếu không: sửa giọng.
3. **"Câu kết cảnh có để lại dư âm không?"** → Nếu không: viết lại.

---

## Tiêu chí "Bản dịch đỉnh cao":
- **Không gợn:** Không một câu nào khiến người đọc vấp.
- **Không vô vị:** Không một câu nào đúng mà nhạt, trơn tru mà thiếu chất.
- **Đậm chất văn học:** Từ vựng phong phú, hình ảnh sắc nét, nhịp điệu sống động.
- **Invisible Translator:** Người đọc quên mất đây là bản dịch.

---
**Score minimum: 88/100. Focus: execution + quality over speed.**
