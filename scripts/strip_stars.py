"""Remove a linha 'Total Stars' do card de stats e sobe as demais."""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
s = re.sub(r'<g class="gpsc-item" style="--gpsc-i: 0;"><g transform="translate\(0,0\)"[^>]*><path[^>]*></path></g></g>', '', s, count=1)
s = re.sub(r'<text x="21" y="14"[^>]*>Total Stars:</text>', '', s, count=1)
s = re.sub(r'<text x="130" y="14"[^>]*>[^<]*</text>', '', s, count=1)
s = s.replace('<g transform="translate(30,20)">', '<g transform="translate(30,-5.2)">', 1)
s = s.replace('width="340" height="200" viewBox="0 0 340 200"', 'width="340" height="175" viewBox="0 0 340 175"', 1)
assert "Total Stars" not in s
open(dst, "w", encoding="utf-8").write(s)
