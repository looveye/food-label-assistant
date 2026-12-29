"""教学用知识条目，来源为公开资料的概述。"""
KNOWLEDGE = [
 {"id":"sugar","terms":["白砂糖","蔗糖","果糖","葡萄糖","糖浆","蜂蜜","砂糖"],"title":"糖与饮食","text":"添加糖可增加游离糖摄入。仅凭配料顺序无法确定糖的实际含量，可结合营养成分表和食用量判断。","url":"https://www.who.int/zh/news-room/fact-sheets/detail/healthy-diet"},
 {"id":"salt","terms":["食盐","盐","酱油","味精","谷氨酸钠","碳酸氢钠","苯甲酸钠"],"title":"钠含量关注","text":"钠可来自食盐和其他含钠成分。判断摄入量应查看营养成分表中的钠含量及实际食用量。","url":"https://www.who.int/zh/news-room/fact-sheets/detail/sodium-reduction"},
 {"id":"additive","terms":["食品添加剂","香精","色素","防腐剂","苯甲酸钠","山梨酸钾","柠檬酸","黄原胶","阿斯巴甜","甜味剂","乳化剂"],"title":"食品添加剂","text":"食品添加剂具有工艺用途。安全性与具体物质、食品类别、使用量和摄入量有关，名称本身不能证明违规或有害。","url":"https://www.who.int/news-room/fact-sheets/detail/food-additives/"},
 {"id":"standard","terms":["食品添加剂","防腐剂","色素","香精","甜味剂","山梨酸钾","苯甲酸钠"],"title":"中国添加剂标准核对","text":"核对添加剂是否符合规定，需要查适用食品类别、允许品种和使用限量。可从国家卫健委标准目录查找 GB 2760-2024，并核对适用条款。","url":"https://www.nhc.gov.cn/sps/c100087/202601/b8bc7bf0fd6243c1914d8c0708d9929a.shtml"},
 {"id":"allergen","terms":["牛奶","乳粉","乳清","大豆","花生","鸡蛋","蛋清","小麦","坚果","杏仁","虾","鱼"],"title":"过敏原提示","text":"已知食物过敏者应核对配料及可能交叉接触的标识，必要时联系生产商。不能仅凭照片排除过敏风险。","url":"https://www.who.int/health-topics/food-safety"},
 {"id":"fat","terms":["棕榈油","猪油","黄油","起酥油","植物油","椰子油"],"title":"脂肪来源","text":"脂肪类型和摄入量需要结合营养信息判断。部分油脂含较多饱和脂肪，配料表不能提供准确含量。","url":"https://www.who.int/zh/news-room/fact-sheets/detail/healthy-diet"}
]

def retrieve(text):
    hits = []
    for item in KNOWLEDGE:
        matched = [t for t in item["terms"] if t in text]
        if matched:
            hits.append({**item, "matched":matched})
    return hits
