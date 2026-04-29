#!/usr/bin/env python3
"""
Audit Parity Script — Antigravity Translation Skill
Kiểm tra 1:1 structural parity giữa file nguồn và file dịch.
Chạy MỘT LẦN DUY NHẤT, xuất toàn bộ kết quả cần thiết.

Usage:
    python audit_parity.py <source_file> <target_file>

Output: Báo cáo đầy đủ gồm:
  - Tổng số thẻ p/h1/h2 của source vs target
  - Danh sách chính xác các đoạn thiếu/thừa/lệch
  - Nội dung 30 ký tự đầu của mỗi đoạn bị lệch để dễ locate
"""

import re
import sys

def extract_tags(filepath):
    """Trích xuất tất cả thẻ p, h1, h2 từ file XHTML/HTML."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    # Match opening tags and capture tag type + text content
    pattern = r'<(p|h1|h2)([^>]*)>(.*?)</\1>'
    matches = re.findall(pattern, content, re.DOTALL)
    results = []
    for tag_type, attrs, text in matches:
        # Strip HTML tags inside to get plain text
        plain = re.sub(r'<[^>]+>', '', text).strip()
        # Get first 50 chars as preview
        preview = plain[:50].replace('\n', ' ') if plain else '[EMPTY]'
        results.append({
            'tag': tag_type,
            'attrs': attrs.strip(),
            'preview': preview,
            'full_text': plain
        })
    return results


def main():
    if len(sys.argv) != 3:
        print("Usage: python audit_parity.py <source_file> <target_file>")
        sys.exit(1)

    src_path = sys.argv[1]
    tgt_path = sys.argv[2]

    sys.stdout.reconfigure(encoding='utf-8')

    src_tags = extract_tags(src_path)
    tgt_tags = extract_tags(tgt_path)

    print("=" * 70)
    print("AUDIT PARITY REPORT")
    print("=" * 70)
    print(f"Source: {src_path}")
    print(f"Target: {tgt_path}")
    print(f"Source tags: {len(src_tags)}  |  Target tags: {len(tgt_tags)}")
    print(f"Difference: {len(tgt_tags) - len(src_tags)}")
    print()

    # Tag type breakdown
    src_counts = {}
    tgt_counts = {}
    for t in src_tags:
        src_counts[t['tag']] = src_counts.get(t['tag'], 0) + 1
    for t in tgt_tags:
        tgt_counts[t['tag']] = tgt_counts.get(t['tag'], 0) + 1

    print("--- Tag Breakdown ---")
    for tag in sorted(set(list(src_counts.keys()) + list(tgt_counts.keys()))):
        s = src_counts.get(tag, 0)
        t = tgt_counts.get(tag, 0)
        status = "✓" if s == t else f"✗ (diff: {t - s:+d})"
        print(f"  <{tag}>: source={s}  target={t}  {status}")
    print()

    if len(src_tags) == len(tgt_tags):
        # Check tag type mismatches
        mismatches = []
        for i, (s, t) in enumerate(zip(src_tags, tgt_tags)):
            if s['tag'] != t['tag']:
                mismatches.append(i)

        if not mismatches:
            print("✅ PARITY OK — Số lượng và loại thẻ khớp hoàn toàn.")
        else:
            print(f"⚠️  Tag type mismatch tại {len(mismatches)} vị trí:")
            for idx in mismatches:
                print(f"  [{idx}] Source: <{src_tags[idx]['tag']}> \"{src_tags[idx]['preview']}\"")
                print(f"       Target: <{tgt_tags[idx]['tag']}> \"{tgt_tags[idx]['preview']}\"")
        return

    # Find discrepancies using LCS-based diff
    print("--- Discrepancies ---")
    print("(Dùng tag type alignment để tìm đoạn thiếu/thừa)")
    print()

    # Simple sequential alignment by tag type
    si, ti = 0, 0
    issues = []

    # Use a smarter approach: compare tag sequences and find gaps
    src_seq = [(t['tag'], t['preview']) for t in src_tags]
    tgt_seq = [(t['tag'], t['preview']) for t in tgt_tags]

    # Find missing/extra by walking both sequences
    si = ti = 0
    while si < len(src_seq) and ti < len(tgt_seq):
        if src_seq[si][0] == tgt_seq[ti][0]:
            si += 1
            ti += 1
        else:
            # Mismatch — try to figure out if source has extra or target has extra
            # Look ahead in target for current source tag
            found_in_tgt = -1
            for look in range(ti, min(ti + 5, len(tgt_seq))):
                if tgt_seq[look][0] == src_seq[si][0]:
                    found_in_tgt = look
                    break

            found_in_src = -1
            for look in range(si, min(si + 5, len(src_seq))):
                if src_seq[look][0] == tgt_seq[ti][0]:
                    found_in_src = look
                    break

            if found_in_tgt > ti and (found_in_src == -1 or found_in_tgt - ti <= found_in_src - si):
                # Target has extra tags
                for idx in range(ti, found_in_tgt):
                    issues.append(('EXTRA_IN_TARGET', ti, idx, tgt_tags[idx]))
                ti = found_in_tgt
            elif found_in_src > si:
                # Source has tags missing from target
                for idx in range(si, found_in_src):
                    issues.append(('MISSING_IN_TARGET', si, idx, src_tags[idx]))
                si = found_in_src
            else:
                issues.append(('TYPE_MISMATCH', si, ti, src_tags[si], tgt_tags[ti]))
                si += 1
                ti += 1

    # Remaining source tags = missing in target
    while si < len(src_seq):
        issues.append(('MISSING_IN_TARGET', si, None, src_tags[si]))
        si += 1

    # Remaining target tags = extra in target
    while ti < len(tgt_seq):
        issues.append(('EXTRA_IN_TARGET', None, ti, tgt_tags[ti]))
        ti += 1

    if not issues:
        # Fallback: do index-by-index comparison
        print("Không tìm thấy lỗi cụ thể bằng alignment. Liệt kê diff thô:")
        min_len = min(len(src_tags), len(tgt_tags))
        for i in range(min_len):
            if src_tags[i]['tag'] != tgt_tags[i]['tag']:
                print(f"  [{i}] Tag mismatch: src=<{src_tags[i]['tag']}> vs tgt=<{tgt_tags[i]['tag']}>")
                print(f"       src: \"{src_tags[i]['preview']}\"")
                print(f"       tgt: \"{tgt_tags[i]['preview']}\"")
        if len(src_tags) > len(tgt_tags):
            print(f"\n  Target thiếu {len(src_tags) - len(tgt_tags)} thẻ cuối:")
            for i in range(len(tgt_tags), len(src_tags)):
                print(f"    [src_{i}] <{src_tags[i]['tag']}> \"{src_tags[i]['preview']}\"")
        elif len(tgt_tags) > len(src_tags):
            print(f"\n  Target thừa {len(tgt_tags) - len(src_tags)} thẻ cuối:")
            for i in range(len(src_tags), len(tgt_tags)):
                print(f"    [tgt_{i}] <{tgt_tags[i]['tag']}> \"{tgt_tags[i]['preview']}\"")
    else:
        for issue in issues:
            if issue[0] == 'MISSING_IN_TARGET':
                tag = issue[3]
                print(f"  ❌ THIẾU trong target — Source [{issue[1]}] <{tag['tag']}> \"{tag['preview']}\"")
            elif issue[0] == 'EXTRA_IN_TARGET':
                tag = issue[3]
                print(f"  ➕ THỪA trong target — Target [{issue[2]}] <{tag['tag']}> \"{tag['preview']}\"")
            elif issue[0] == 'TYPE_MISMATCH':
                stag, ttag = issue[3], issue[4]
                print(f"  ⚠️  TYPE MISMATCH — Source [{issue[1]}] <{stag['tag']}> vs Target [{issue[2]}] <{ttag['tag']}>")
                print(f"       src: \"{stag['preview']}\"")
                print(f"       tgt: \"{ttag['preview']}\"")

    print()
    print("=" * 70)
    print(f"Tổng issues: {len(issues)}")
    print("=" * 70)


if __name__ == '__main__':
    main()
