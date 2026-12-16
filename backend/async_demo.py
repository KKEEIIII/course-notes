import asyncio
import time


async def read_note(note_id: int) -> str:
    print(f"开始读取笔记 {note_id}")
    await asyncio.sleep(1)
    print(f"读取完成 {note_id}")
    return f"笔记 {note_id} 的内容"


async def main() -> None:
    start = time.perf_counter()
    results = await asyncio.gather(
        read_note(1),
        read_note(2),
        read_note(3),
    )
    elapsed = time.perf_counter() - start
    print("结果：", results)
    print(f"总用时：{elapsed:.2f} 秒")


if __name__ == "__main__":
    asyncio.run(main())