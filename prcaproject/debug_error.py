import re

with open('error.html', encoding='utf-8') as f:
    html = f.read()

# Look for the exception value
m = re.search(r'<div class="exception_value">(.*?)</div>', html, re.DOTALL)
if not m:
    m = re.search(r'<pre class="exception_value">(.*?)</pre>', html, re.DOTALL)

if m:
    print("Exception Value:", m.group(1).strip())
else:
    print("Not found. Printing first 1000 chars of body...")
    body_m = re.search(r'<body.*?>(.*)', html, re.DOTALL)
    if body_m:
        print(body_m.group(1)[:1000])
