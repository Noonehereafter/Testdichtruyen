import sys
import os
import re

def main():
    if len(sys.argv) != 3:
        print("Usage: python generate_scaffold.py <source_file> <target_file>")
        sys.exit(1)

    source_file = sys.argv[1]
    target_file = sys.argv[2]

    if not os.path.exists(source_file):
        print(f"Error: Source file '{source_file}' does not exist.")
        sys.exit(1)

    # Đọc file gốc
    with open(source_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Hàm xử lý thay thế tag
    def process_tag(match):
        full_tag = match.group(0)
        tag_name = match.group(1)
        inner_content = match.group(2)
        
        # Trích xuất text gốc để làm comment
        text_for_comment = re.sub(r'<[^>]+>', '', inner_content).strip()
        
        if tag_name == 'title':
            return f'<!-- {text_for_comment} -->\n  <title>[[PENDING]]</title>'
        elif tag_name == 'h1':
            text_for_comment = re.sub(r'<[^>]+>', ' ', inner_content).strip()
            # Giữ lại số chương (ví dụ 第十六章) ở trước thẻ <br/>
            # Giả sử cấu trúc là: >第十六章<br/>短暂休整重新出发</h1>
            chapter_number_match = re.search(r'>([^<]+)<br/>', full_tag)
            chapter_number = chapter_number_match.group(1) if chapter_number_match else ""
            
            new_tag = re.sub(r'title="[^"]*"', 'title="[[PENDING]]"', full_tag)
            new_tag = re.sub(r'>.*</h1>', f'>{chapter_number}<br/>[[PENDING]]</h1>', new_tag)
            return f'<!-- {text_for_comment} -->\n  {new_tag}'
        elif tag_name == 'h2':
            new_tag = re.sub(r'>.*</h2>', '>[[PENDING]]</h2>', full_tag)
            return f'<!-- {text_for_comment} -->\n  {new_tag}'
        elif tag_name == 'p':
            new_tag = re.sub(r'>.*</p>', '>[[PENDING]]</p>', full_tag)
            return f'<!-- {text_for_comment} -->\n  {new_tag}'
        
        return full_tag

    # Regex tìm các thẻ title, h1, h2, p
    pattern = r'<(title|h1|h2|p)[^>]*>(.*?)</\1>'

    # Áp dụng thay thế
    new_content = re.sub(pattern, process_tag, content, flags=re.DOTALL)

    # Đảm bảo thư mục chứa target_file tồn tại
    target_dir = os.path.dirname(target_file)
    if target_dir and not os.path.exists(target_dir):
        os.makedirs(target_dir, exist_ok=True)

    # Ghi file mới
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(new_content)

    print(f"Scaffolding successfully generated: {target_file}")

if __name__ == '__main__':
    main()
