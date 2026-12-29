"""基于营养成分表数值的每 100g/ml 分级。"""
import math

SOURCE = "https://assets.publishing.service.gov.uk/media/69b3f02a9d8b52961a62b3c7/fop-guidance_0.pdf"
# 英国包装正面营养标签指南表 2、表 3，盐由钠换算。
METRICS = {
    "sugar": ("总糖", (5,22.5), (2.5,11.25), "g",
              "长期摄入过多游离糖与龋齿和能量摄入过多有关。总糖包含天然糖，不能直接等同游离糖。"),
    "fat": ("脂肪", (3,17.5), (1.5,8.75), "g",
            "脂肪提供能量，摄入量和脂肪类型都重要。低脂并不一定意味着低热量。"),
    "saturated": ("饱和脂肪", (1.5,5), (0.75,2.5), "g",
                  "较高摄入可能升高 LDL 胆固醇。可结合整体饮食考虑用不饱和脂肪替代部分饱和脂肪。"),
    "sodium": ("钠", (120,600), (120,300), "mg",
               "长期钠摄入过多与血压升高有关。可结合食用量和其他食物中的钠一起判断。")
}

def assess(values, basis):
    if basis not in ("g","ml"):
        raise ValueError("请选择每 100 克或每 100 毫升。")
    result=[]
    for key,(name,solid,liquid,unit,effect) in METRICS.items():
        raw=values.get(key)
        if raw is None or raw == "":
            continue
        try:
            value=float(raw)
        except (ValueError,TypeError):
            raise ValueError(f"{name}请输入数字。") from None
        if not math.isfinite(value) or value < 0 or value > (100000 if unit=="mg" else 100):
            raise ValueError(f"{name}数值超出可接受范围。")
        low,high=solid if basis=="g" else liquid
        level="低" if value<=low else "高" if value>high else "中"
        result.append({"name":name,"value":value,"unit":unit,"level":level,
                       "effect":effect,"threshold":f"低 ≤ {low:g}，高 > {high:g} {unit}"})
    return result
