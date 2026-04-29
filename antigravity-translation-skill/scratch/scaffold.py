import re
import os

source_file = r"c:\Users\admin\Desktop\Thường Thư Hân\TTH3\OEBPS\Text\chapter_16.xhtml"
target_file = r"c:\Users\admin\Desktop\Thường Thư Hân\TTH3\OEBPS\translations\chapter_16.xhtml"

with open(source_file, 'r', encoding='utf-8') as f:
    content = f.read()

# We need to process line by line, or via regex.
# Let's process via regex for specific tags: <title>, <h1>, <h2>, <p>
def process_tag(match):
    full_tag = match.group(0)
    tag_name = match.group(1)
    inner_content = match.group(2)
    
    # Extract plain text for comment
    text_for_comment = re.sub(r'<[^>]+>', '', inner_content).strip()
    
    if tag_name == 'title':
        return f'<!-- {text_for_comment} -->\n  <title>[[PENDING]]</title>'
    elif tag_name == 'h1':
        # h1 has title attribute
        # <h1 title="...">...<br/>...</h1>
        text_for_comment = re.sub(r'<[^>]+>', ' ', inner_content).strip() # keep space for br
        new_tag = re.sub(r'title="[^"]*"', 'title="[[PENDING]]"', full_tag)
        new_tag = re.sub(r'>.*<br/>.*</h1>', '>第十六章<br/>[[PENDING]]</h1>', new_tag)
        return f'<!-- {text_for_comment} -->\n  {new_tag}'
    elif tag_name == 'h2':
        new_tag = re.sub(r'>.*</h2>', '>[[PENDING]]</h2>', full_tag)
        return f'<!-- {text_for_comment} -->\n  {new_tag}'
    elif tag_name == 'p':
        new_tag = re.sub(r'>.*</p>', '>[[PENDING]]</p>', full_tag)
        return f'<!-- {text_for_comment} -->\n  {new_tag}'
    
    return full_tag

# Regex to find these tags. 
# <tag ...>content</tag>
pattern = r'<(title|h1|h2|p)[^>]*>(.*?)</\1>'

new_content = re.sub(pattern, process_tag, content, flags=re.DOTALL)

with open(target_file, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Scaffolding complete!")
