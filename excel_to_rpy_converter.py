
import pandas as pd
import re

voice_on = False

# ==== 角色名映射表 ====
SPEAKER_MAP = {
    "动作": "#",
    "？？？": "u",
    "主角": "m",
    "旁白": None,
    "法师": "magic",
    "双刀使": "solider",
    "女生": "girl",
    "泉苏白": "suzu",
    "小晴": "qing",
    "小霞": "xia",
    "老涂": "tu",
    "校长": "principal",
    "夏江心": "xinxin"
}

def convert_to_rpy(input_excel, output_rpy):
    voice_line = 0
    # 强制指定列名，无论是否有表头
    df = pd.read_excel(input_excel, engine='openpyxl')  # 不写 header，不强制 names

    df = df.dropna(subset=["speaker", "text"])
    
    print("实际列名：", df.columns.tolist())  # 打印列名
    print(df.head(10))

    lines = []

    for _, row in df.iterrows():
        speaker = str(row['speaker']).strip()
        text = str(row['text']).strip()

        # 去掉「」引号
        text = text.replace('「', '').replace('」', '')

        
        character = SPEAKER_MAP.get(speaker, None)
        if (character == None) & (speaker != "旁白"):
            character = "error_name"

        if character:
            if voice_on & (character != "#"):
                voice_line += 1
                line_id = "Line"+str(voice_line).zfill(3)
                voice_path = f'voice/{character}/{line_id}.ogg'
                lines.append(f'voice "{voice_path}"')

            lines.append(f'{character} "{text}"')
        elif character is None:
            lines.append(f'"{text}"')

    # 写入到 rpy 文件，每句分行
    with open(output_rpy, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"✅ 成功生成 Ren'Py 剧本：{output_rpy}")

# 调用示例
convert_to_rpy("s1.xlsx", "s1.txt")
