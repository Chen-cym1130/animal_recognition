from aip import AipImageClassify
import os
import json
from datetime import datetime

# ============================================
# 第一步：在这里填入你的三个钥匙！！！
# 去百度AI控制台 -> 应用列表 -> 复制过来
# ============================================
APP_ID = '122587880'
API_KEY = 'BUrZ8xIBAQp1c5Kpsagumq14'
SECRET_KEY = 'X4gHVjBZIUQqUYlmisuQzP6kmYcR4L7G'
# ============================================

# 创建客户端（连接百度AI）
client = AipImageClassify(APP_ID, API_KEY, SECRET_KEY)


def recognize_animal(image_path):
    """
    识别图片中的动物
    参数：image_path - 图片文件路径
    返回：识别结果列表
    """
    # 1. 读取图片文件
    with open(image_path, 'rb') as f:
        image = f.read()

    # 2. 调用百度AI动物识别接口
    result = client.animalDetect(image)

    # 3. 处理返回结果
    if 'result' in result and len(result['result']) > 0:
        print("\n" + "=" * 50)
        print("🐾 动物识别结果 🐾")
        print("=" * 50)
        print(f"📷 图片：{os.path.basename(image_path)}")
        print("-" * 50)

        for i, item in enumerate(result['result'], 1):
            name = item['name']  # 动物名称
            score = float(item['score'])  # 置信度

            # 显示时乘以100变成百分比
            percent = score * 100

            # 根据置信度给出星级评价
            if percent >= 80:
                stars = "⭐⭐⭐⭐⭐ 非常确定"
            elif percent >= 60:
                stars = "⭐⭐⭐⭐ 比较确定"
            elif percent >= 40:
                stars = "⭐⭐⭐ 可能正确"
            elif percent >= 20:
                stars = "⭐⭐ 不太确定"
            else:
                stars = "⭐ 疑似"

            print(f"  {i}. {name}  →  置信度：{score * 100:.2f}%  {stars}")

        print("=" * 50)
        return result['result']
    else:
        print("❌ 未识别出动物，请确保：")
        print("   1. 图片清晰，动物主体明显")
        print("   2. 图片中确实有动物")
        print("   3. 尝试换一张图片")
        return None


def save_result_to_file(image_path, result):
    """保存识别结果到文件"""
    if result is None:
        return

    # 记录文件
    with open('识别历史.txt', 'a', encoding='utf-8') as f:
        f.write(f"\n{'=' * 50}\n")
        f.write(f"时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"图片：{image_path}\n")
        f.write("识别结果：\n")
        for item in result:
            score = float(item['score'])
            f.write(f"  - {item['name']}: {score * 100:.2f}%\n")
        f.write(f"{'=' * 50}\n")

    print("✅ 结果已保存到 识别历史.txt")


def batch_recognize(folder_path):
    """批量识别文件夹中的所有图片"""
    # 支持的图片格式
    extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.JPG', '.JPEG', '.PNG')

    # 获取所有图片文件
    images = [f for f in os.listdir(folder_path) if f.endswith(extensions)]

    if not images:
        print("❌ 该文件夹中没有图片文件")
        return

    print(f"\n📁 找到 {len(images)} 张图片，开始批量识别...")
    print("-" * 50)

    for filename in images:
        file_path = os.path.join(folder_path, filename)
        print(f"\n🖼️ 正在识别：{filename}")
        result = recognize_animal(file_path)
        save_result_to_file(file_path, result)


def show_history():
    """显示历史识别记录"""
    if not os.path.exists('识别历史.txt'):
        print("📭 暂无识别历史，请先识别一些图片")
        return

    print("\n" + "=" * 50)
    print("📜 识别历史记录")
    print("=" * 50)
    with open('识别历史.txt', 'r', encoding='utf-8') as f:
        content = f.read()
        print(content)
    print("=" * 50)


def main():
    """主程序入口"""
    print("\n" + "🐕" * 8 + " 动物识别小项目 " + "🐈" * 8)
    print("基于百度AI开放平台 - 动物识别API")
    print("=" * 40)

    while True:
        print("\n请选择功能：")
        print("┌─────────────────────────────────┐")
        print("│ 1. 识别单张图片中的动物          │")
        print("│ 2. 批量识别文件夹中的所有图片    │")
        print("│ 3. 查看历史识别记录              │")
        print("│ 4. 退出程序                      │")
        print("└─────────────────────────────────┘")

        choice = input("请输入数字（1-4）：").strip()

        if choice == '1':
            # 单张识别
            path = input("请输入图片路径：")
            path = path.strip().strip('"').strip("'")

            if not os.path.exists(path):
                print(f"❌ 文件不存在：{path}")
                continue

            result = recognize_animal(path)
            if result:
                save_result_to_file(path, result)

        elif choice == '2':
            # 批量识别
            folder = input("请输入文件夹路径：")
            folder = folder.strip().strip('"').strip("'")

            if not os.path.exists(folder):
                print(f"❌ 文件夹不存在：{folder}")
                continue

            if not os.path.isdir(folder):
                print("❌ 路径不是文件夹")
                continue

            batch_recognize(folder)

        elif choice == '3':
            # 查看历史
            show_history()

        elif choice == '4':
            print("\n👋 谢谢使用，再见！")
            break

        else:
            print("❌ 请输入 1、2、3 或 4")


# 程序入口
if __name__ == '__main__':
    main()