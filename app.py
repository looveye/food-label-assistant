"""食品配料表分析网页。"""
import base64
import json
import os
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from analysis import analyze
from vision import transcribe, explain, transcribe_nutrition
from nutrition import assess, SOURCE

ROOT=Path(__file__).resolve().parent

class Handler(BaseHTTPRequestHandler):
    def send_data(self, data, mime):
        self.send_response(200)
        self.send_header("Content-Type",mime)
        self.send_header("Content-Length",str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self.send_data((ROOT/"index.html").read_bytes(),"text/html; charset=utf-8")
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/analyze":
            self.send_error(404)
            return
        try:
            n=int(self.headers.get("Content-Length","0"))
            if not 0 < n <= 6*1024*1024:
                raise ValueError("图片不能超过 4 MB。")
            data=json.loads(self.rfile.read(n))
            text=str(data.get("text","")).strip()
            image=data.get("image","")
            if image:
                if not image.startswith(("data:image/png;base64,","data:image/jpeg;base64,","data:image/webp;base64,")):
                    raise ValueError("请上传 PNG、JPG 或 WEBP 图片。")
                base64.b64decode(image.split(",",1)[1],validate=True)
                if data.get("nutrition"):
                    self.send_data(json.dumps({"nutrition":transcribe_nutrition(image)},ensure_ascii=False).encode(),"application/json; charset=utf-8")
                    return
                text=transcribe(image)
                self.send_data(json.dumps({"transcript":text},ensure_ascii=False).encode(),"application/json; charset=utf-8")
                return
            result=analyze(text[:5000])
            result["nutrition"]=assess(data.get("values",{}),data.get("basis","g"))
            result["nutrition_source"]=SOURCE
            if data.get("generate"):
                try:
                    result["explanation"]=explain(result["text"],result["sources"]) or "未配置模型或未找到参考资料。"
                except Exception:
                    result["explanation"]="模型解释暂不可用，以下参考资料仍可查看。"
        except ValueError as exc:
            result={"error":str(exc)}
        except Exception:
            result={"error":"识别或请求失败，请检查模型名称、网络和额度，也可手动输入配料表。"}
        self.send_data(json.dumps(result,ensure_ascii=False).encode(),"application/json; charset=utf-8")

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    port=int(os.environ.get("PORT","7861"))
    host="0.0.0.0" if "PORT" in os.environ else "127.0.0.1"
    print(f"食品配料分析助手已启动，端口 {port}",flush=True)
    ThreadingHTTPServer((host,port),Handler).serve_forever()
