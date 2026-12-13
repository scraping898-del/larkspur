import glob
import html.parser
import os
import sys
owner, repo = os.environ.get("GITHUB_REPOSITORY", "owner/site").split("/")
base = f"https://{owner}.github.io/{repo}"
class Head(html.parser.HTMLParser):
  def __init__(self):
    super().__init__()
    self.title, self.description, self.in_title = "", None, False
  def handle_starttag(self, tag, attrs):
    a = dict(attrs)
    if tag == "title":
      self.in_title = True
    if tag == "meta" and a.get("name") == "description":
      self.description = a.get("content", "")
  def handle_endtag(self, tag):
    if tag == "title":
      self.in_title = False
  def handle_data(self, data):
    if self.in_title:
      self.title += data
problems, titles, pages = [], {}, []
for path in sorted(glob.glob("site/*.html")):
  head = Head()
  head.feed(open(path).read())
  if not head.title.strip():
    problems.append(f"{path}: no title")
  elif head.title in titles:
    problems.append(f"{path}: title is already used by {titles[head.title]}")
  titles[head.title] = path
  if head.description is None:
    problems.append(f"{path}: no meta description")
  elif len(head.description) >160:
    problems.append(f"{path}: description is {len(head.description)} characters, over 160")
  pages.append(os.path.basename(path))
for p in problems:
  print(p)
if problems:
  sys.exit(1)
urls = [base + "/" if p == "index.html" else f"{base}/{p}" for p in pages]
with open("site/sitemap.xml", "w") as f:
  f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
  for u in urls:
      f.write(f"  <url><loc>{u}</loc></url>\n")
  f.write("</urlset>\n")
print(f"{len(pages)} pages checked, sitemap written")
  
        

    
