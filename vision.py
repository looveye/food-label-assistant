"""调用视觉模型转录标签。"""
import json
import os
import urllib.request
import urllib.error

DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")

def transcribe(data_url):
    key = DEEPSEEK_API_KEY.strip()
    if not key or key == "在这里填写你的新API密钥":
        raise ValueError("请先配置 DEEPSEEK_API_KEY，或手动输入配料表。")
    body = {"model":os.environ.get("VISION_MODEL","deepseek-flash"),
            "messages":[{"role":"user","content":[
              {"type":"image_url","image_url":{"url":data_url}},
              {"type":"text","text":"请逐字转录图片中配料表的内容，保留顺序和括号。看不清处写[不清晰]。只输出配料表文字。"}
            ]}],"max_tokens":700,"temperature":0.1}
    req=urllib.request.Request("https://api.deepseek.com/chat/completions",
        data=json.dumps(body).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
    return request_model(req, 90)

def explain(text, sources):
    """使用检索结果生成带编号的说明。"""
    key=DEEPSEEK_API_KEY.strip()
    if not key or not sources:
        return None
    context="\n".join(f"[{i}] {s['title']}：{s['text']}" for i,s in enumerate(sources,1))
    payload={"model":os.environ.get("LLM_MODEL","deepseek-flash"),
      "messages":[{"role":"system","content":"你是食品配料信息整理助手。仅依据给定参考资料解释配料关注点，用 [1] 等编号引用。不得凭名称断定有害、合规或适合特定患者，缺少用量时明确说明。"},
      {"role":"user","content":f"配料表：{text}\n参考资料：\n{context}"}],"max_tokens":500,"temperature":0.2}
    req=urllib.request.Request("https://api.deepseek.com/chat/completions",
        data=json.dumps(payload).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
    return request_model(req, 60)

def request_model(req, timeout):
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return json.load(response)["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as exc:
        hints = {400:"检查图片格式和模型 ID", 401:"请检查 API Key 是否有效",
                 403:"账户可能没有模型访问权限", 404:"请核对模型 ID",
                 429:"请求频率或额度受限"}
        raise ValueError(f"模型接口 HTTP {exc.code}，{hints.get(exc.code, '请稍后重试')}。") from None
    except (urllib.error.URLError, TimeoutError):
        raise ValueError("连接模型接口失败或超时，请检查网络后重试。") from None

def transcribe_nutrition(data_url):
    key=DEEPSEEK_API_KEY.strip()
    if not key or key == "在这里填写你的新API密钥":
        raise ValueError("请先配置 DeepSeek API Key。")
    body={"model":os.environ.get("VISION_MODEL","deepseek-flash"),
          "messages":[{"role":"user","content":[
              {"type":"image_url","image_url":{"url":data_url}},
              {"type":"text","text":"读取营养成分表。只返回 JSON 对象，字段 basis 为 g 或 ml（仅当明确为每100克或100毫升），sugar、fat、saturated 为每100克或毫升的克数，sodium 为毫克数。未标示或看不清的字段填 null。不要把 NRV 百分比当含量，不要推测总糖或饱和脂肪。"}
          ]}],"max_tokens":500,"temperature":0.1}
    req=urllib.request.Request("https://api.deepseek.com/chat/completions",
        data=json.dumps(body).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
    answer=request_model(req,90)
    try:
        cleaned=answer.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        data=json.loads(cleaned)
        if data.get("basis") not in ("g","ml"):
            raise ValueError()
        return {k:data.get(k) for k in ("basis","sugar","fat","saturated","sodium")}
    except (ValueError,TypeError,AttributeError):
        raise ValueError("未能确认每100克或毫升的营养数值，请手动填写。") from None
