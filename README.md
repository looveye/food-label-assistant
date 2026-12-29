# 食品配料分析助手

上传配料照片，识别配料和营养成分，检索参考资料并生成分析。

## Render 部署

将本目录内容上传到 GitHub 仓库根目录。Render 新建 Web Service，连接仓库，选择 Python、Free（如可用）。

Build Command 填 pip install -r requirements.txt

Start Command 填 python app.py

在 Environment 中添加 DEEPSEEK_API_KEY，值填写 DeepSeek 密钥。VISION_MODEL 和 LLM_MODEL 可设为 deepseek-flash。

部署成功后使用 Render 分配的 onrender.com 地址访问。不要把密钥提交到仓库。公网模型调用会产生费用，注意控制用量。
