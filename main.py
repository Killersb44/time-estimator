import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("records.json")


def load_records():
    if not DATA_FILE.exists():
        return []

    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        print("records.json 读取失败，将从空记录开始。")
        return []


def save_records(records):
    DATA_FILE.write_text(
        json.dumps(records, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


records = load_records()

while True:
    task = input("任务名(输入 q 结束):").strip()
    if task.lower() == "q":
        break


    expected = float(input("预计分钟:"))
    actual = float(input("实际分钟:"))

    if expected <= 0:
        print("预计分钟必须大于0，这条不记录。")
        continue

    ratio = actual / expected
    record = {
        "task": task,
        "expected": expected,
        "actual": actual,
        "ratio": ratio,
    }
    records.append(record)
    save_records(records)
    print(f"已记录：{task}，偏差倍率 {ratio:.2f}")

print("\n全部记录：")
for record in records:
    print(
        f"- {record['task']}：预计 {record['expected']:.1f} 分钟，"
        f"实际 {record['actual']:.1f} 分钟，倍率 {record['ratio']:.2f}"
    )