# 简单的 TODO 应用
tasks = []

def add_task(task):
    """添加任务"""
    tasks.append(task)
    print(f"✅ 已添加任务：{task}")

def list_tasks():
    """列出所有任务"""
    if not tasks:
        print("📋 没有任务")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def remove_task(index):
    """删除任务"""
    if 0 < index <= len(tasks):
        task = tasks.pop(index - 1)
        print(f"❌ 已删除：{task}")
    else:
        print("❌ 任务不存在")

# 主程序
if __name__ == "__main__":
    add_task("学习 Git")
    add_task("完成项目")
    list_tasks()