# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

import glob
import os


def remove_samples_with_high_class_labels(dataset_root):
    """删除YOLO数据集中标签ID大于等于10的样本."""
    # 定义数据集路径
    labels_root = os.path.join(dataset_root, "labels")
    images_root = os.path.join(dataset_root, "images")

    # 数据集划分目录
    splits = ["train", "val", "test"]

    # 统计删除的文件数量
    removed_count = 0

    # 遍历每个数据集划分
    for split in splits:
        labels_dir = os.path.join(labels_root, split)
        images_dir = os.path.join(images_root, split)

        if not os.path.exists(labels_dir):
            print(f"标签目录不存在: {labels_dir}")
            continue

        if not os.path.exists(images_dir):
            print(f"图像目录不存在: {images_dir}")
            continue

        # 获取所有标签文件
        label_files = glob.glob(os.path.join(labels_dir, "person*.txt"))

        for label_file in label_files:
            should_remove = False

            # 检查标签文件中是否有类别ID >= 10
            try:
                with open(label_file) as f:
                    lines = f.readlines()

                for line in lines:
                    parts = line.strip().split()
                    if len(parts) > 0:
                        class_id = int(parts[0])
                        if class_id == 2:
                            should_remove = True
                            break

            except Exception as e:
                print(f"读取标签文件出错 {label_file}: {e}")
                continue

            # 如果需要删除，则删除标签文件和对应的图像文件
            if should_remove:
                # 获取文件名（不含扩展名）
                base_name = os.path.splitext(os.path.basename(label_file))[0]

                # 删除标签文件
                os.remove(label_file)
                print(f"已删除标签文件: {label_file}")

                # 删除对应的图像文件（尝试常见的图像格式）
                image_extensions = [".jpg", ".jpeg", ".png", ".bmp", ".tiff"]
                image_removed = False

                for ext in image_extensions:
                    image_file = os.path.join(images_dir, base_name + ext)
                    if os.path.exists(image_file):
                        os.remove(image_file)
                        print(f"已删除图像文件: {image_file}")
                        image_removed = True
                        break

                if not image_removed:
                    print(f"警告: 找不到对应的图像文件: {base_name}")

                removed_count += 1

    print(f"总共删除了 {removed_count} 个样本")


# 使用示例
if __name__ == "__main__":
    # 设置数据集根目录
    dataset_path = "dataset"

    # 删除包含类别ID>=10的样本
    remove_samples_with_high_class_labels(dataset_path)
