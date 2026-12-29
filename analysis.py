"""可解释的配料关注度规则。"""
from knowledge import retrieve

def analyze(text):
    text = text.strip()
    if len(text) < 4:
        raise ValueError("请填写完整配料表。")
    refs = retrieve(text)
    flags = []
    sugar = [w for w in ["白砂糖","蔗糖","果糖","葡萄糖","糖浆","蜂蜜","砂糖","糖"] if w in text]
    salt = [w for w in ["食盐","酱油","味精","谷氨酸钠","碳酸氢钠"] if w in text]
    allergens = [w for w in ["牛奶","乳粉","乳清","大豆","花生","鸡蛋","蛋清","小麦","坚果","杏仁","虾","鱼"] if w in text]
    if sugar:
        flags.append("识别到糖相关词，请结合营养成分表核对含量。")
    if salt:
        flags.append("识别到含钠相关配料，请查看钠含量。")
    if allergens:
        flags.append("可能涉及过敏原："+"、".join(allergens)+"。已知过敏者应核对完整标签。")
    if any(r["id"] in ("additive","standard") for r in refs):
        flags.append("存在添加剂相关线索，需结合食品类别和用量核对标准。")
    # 分数仅为配料关注度规则，不能用于判定食品安全。
    score = max(0, 100 - (20 if sugar else 0) - (15 if salt else 0) - (10 if any(r["id"]=="fat" for r in refs) else 0))
    return {"score":score,"flags":flags or ["未匹配到关注词，仍需核对完整标签。"],
            "sources":refs,"text":text,
            "rule":"基础 100 分；出现糖相关词减 20，含钠相关词减 15，油脂相关词减 10。每类仅扣一次。此为演示用配料关注度评分，不代表安全性、营养质量或合规结论。"}
