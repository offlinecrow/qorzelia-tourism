from http.server import HTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
import os,json
os.chdir(Path(__file__).parent)
allowed={'/'+p.name for p in Path('.').glob('*.html')}|{'/site.js','/style.css','/dunes.png','/tours.png','/collection.png','/experiences.png','/qorzelia-mark.png'}
class Handler(SimpleHTTPRequestHandler):
 def send_head(self):
  self.path=self.path.split('?')[0]
  if self.path=='/':self.path='/index.html'
  if self.path in allowed:return super().send_head()
  self.send_error(404)
 def do_POST(self):
  if self.path!='/inquiry' or self.headers.get('Origin')!='http://127.0.0.1:8765' or self.headers.get('Content-Type')!='application/json':return self.send_error(403)
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<16000:raise ValueError()
   data=json.loads(self.rfile.read(n))
   if not isinstance(data,dict) or not all(isinstance(v,str) for v in data.values()) or not data.get('name','').strip() or '@' not in data.get('email',''):raise ValueError()
  except ValueError:return self.send_error(400)
  with open('inbox.jsonl','a') as f:f.write(json.dumps(data)+'\n')
  self.send_response(201)
  self.end_headers()
if __name__=='__main__':HTTPServer(('127.0.0.1',8765),Handler).serve_forever()
