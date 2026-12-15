notes = [
    {"title": "高等数学", "done": False, "tags": ["数学"]},
    {"title": "Python 类型标注", "done": True, "tags": ["Python", "基础"]},
    {"title": "线性代数", "done": True, "tags": ["数学", "线代"]},
]


def show_notes(items: list[dict]) -> None:
    for item in items:
        status = "已完成" if item["done"] else "未完成"
        tag_text = "、".join(item["tags"])
        print(f"{item['title']} [{status}] 标签：{tag_text}")


print("全部笔记：")
show_notes(notes)

print("已完成的标题：")
for item in notes:
    if item["done"]:
        print(item["title"])

print("未完成的标题：")
for item in notes:
    if not item["done"]:
        print(item["title"])