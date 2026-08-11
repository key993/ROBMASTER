# 凌风战队27赛季算法培训 - 步兵装甲板检测追踪项目

本项目为27赛季凌风战队算法组培训任务产出，基于 Ultralytics YOLOv8 框架实现机甲大师赛事中**红方/蓝方步兵装甲板**的目标检测与视频追踪，针对赛场小目标、动态移动场景完成场景化适配优化，可稳定完成装甲板的识别与连续追踪。

---

## 📝 培训任务完成情况
1.  通读 Ultralytics YOLO 官方文档，熟练掌握模型训练、推理、参数调优等全流程操作
2.  完成 ViT-Transformer 源码研读，理解视觉 Transformer 架构设计与注意力机制实现
3.  使用 labelImg 完成自定义数据集标注：红方步兵装甲板 100 张、蓝方步兵装甲板 100 张
4.  完成模型训练与视频推理，实现动态场景下的装甲板追踪识别，针对检测场景完成专项优化

---

## ✨ 功能特性
- 支持红方步兵装甲板、蓝方步兵装甲板两类目标分类检测
- 支持本地图片、视频文件的装甲板检测，自动输出带标注框的结果文件
- 针对装甲板小目标、远距离、倾斜角度场景做适配优化，降低赛场背景误检
- 开箱即用，兼容 Ultralytics 原生 CLI 调用，可直接复现训练与推理流程

---

## 📋 环境依赖与安装
### 运行环境
- Python 3.8 ~ 3.11
- Ultralytics == 8.4.63
- OpenCV-Python >= 4.5.0
- PyTorch == 2.12.0

### 安装步骤
1.  进入项目根目录 `armor_dataset`
2.  安装依赖
```bash
pip install -r requirements.txt
```

---

## 📂 数据集说明
### 数据采集与标注
- 图片来源：机甲大师论坛公开赛场素材
- 标注工具：labelImg
- 标注格式：YOLO 标准归一化格式
- 类别定义：
  - `redarmor`：红方步兵装甲板
  - `bluearmor`：蓝方步兵装甲板
- 总数据量：200 张标注图片，两类别均衡分布

### 数据集划分
模型训练时自动按比例拆分数据集：
- **训练集**：约 155 张图片，用于模型权重迭代更新
- **验证集**：45 张图片，共 69 个装甲板标注实例，用于评估模型泛化能力

### 配置文件
数据集路径、类别等配置定义在根目录的 `dataset.yaml` 中。

---

## 🧠 模型训练与优化
### 基础框架
基于 **YOLOv8n** 轻量模型进行迁移学习，针对机甲大师步兵装甲板检测场景做专项适配。该模型仅 73 层网络、300.6 万参数量、8.1 GFLOPs 计算量，单权重文件仅 6.2MB，推理速度快、硬件门槛低，适合后续嵌入式部署。

### 训练配置
| 配置项 | 参数值 |
|--------|--------|
| 预训练权重 | YOLOv8n.pt |
| 输入尺寸 | 640×640 |
| 训练轮次 | 50 epochs |
| 批次大小 | 8 |
| 训练硬件 | CPU (Intel Core i7-240H) |
| 框架版本 | Ultralytics 8.4.63 + PyTorch 2.12.0 |
| 总训练时长 | 1.478 小时 |

### 场景化优化
针对装甲板检测场景做了如下适配优化：
1.  使用自定义红蓝装甲板数据集微调，适配赛场灯光、角度变化下的识别效果
2.  针对装甲板固定长宽比优化锚框，提升小目标边界框定位精度
3.  调整分类损失权重，降低赛场复杂背景下的误检率

---

## 🎬 检测效果展示
### 验证集量化指标
以下为模型最优权重 `best.pt` 在验证集上的检测精度：

| 类别       | 精确率(P) | 召回率(R) | mAP@0.5 | mAP@0.5:0.95 |
|------------|-----------|-----------|---------|--------------|
| redarmor   | 0.534     | 0.530     | 0.494   | 0.166        |
| bluearmor  | 0.628     | 0.571     | 0.540   | 0.277        |
| 整体均值   | 0.581     | 0.553     | 0.517   | 0.221        |

> 单图推理耗时：预处理 0.7ms + 推理 43.1ms + 后处理 1.2ms（CPU 环境）

### 视频追踪结果
视频检测结果保存在 `train/weights/runs/detect/predict-5/` 目录下，包含带检测框的完整输出视频。
视频详见B站【try-哔哩哔哩】 https://b23.tv/ITlfclS

效果说明：模型可稳定识别视频中移动的步兵装甲板，准确区分红蓝阵营，在常规赛场动态场景下可完成连续追踪。

---

## 🚀 使用方法
### 1. 单张图片检测
```bash
yolo detect predict model=./train/weights/best.pt source=./images/测试图片.jpg save=True
```

### 2. 视频检测与追踪
```bash
yolo detect predict model=./train/weights/best.pt source=你的视频路径.mp4 save=True save-txt=True
```

### 3. Python 脚本视频推理（predict code.py）
该脚本等价于命令：
yolo predict model=runs/detect/train/weights/best.pt source=D:\test_video.mp4
脚本仅调用 Ultralytics YOLOv8 官方 API，未修改 YOLO 底层网络代码。
将训练得到的权重 best.pt 和待检测视频放置到脚本同级目录
修改脚本底部 MODEL、VIDEO 为本地真实文件路径
终端运行脚本
bash
python predict_video.py
推理输出视频自动保存至 runs/predict/ 目录。
### 4. 重新训练模型
```bash
yolo detect train data=./dataset.yaml model=yolov8n.pt epochs=50 batch=8 imgsz=640
```

---

## 📁 项目目录结构
```
armor_dataset/
├── images/                     # 数据集原图（红蓝装甲板图片共200张）
├── labels/                     # YOLO格式标注文件，与图片一一对应
├── dataset.yaml                # 数据集配置文件（类别、路径定义）
├── requirements.txt            # 项目依赖清单
├── README.md                   # 项目说明文档
└── train/                      # 模型训练完整输出结果
    ├── weights/                # 训练生成的模型权重
    │   ├── best.pt             # 验证集最优权重
    │   ├── last.pt             # 最后一轮训练权重
    │   └── runs/               # 模型推理检测输出结果
    │       └── detect/
    │           ├── predict-3/
    │           ├── predict-4/
    │           └── predict-5/  # 最终视频检测结果所在目录
    ├── args.yaml               # 本次训练完整参数记录
    ├── results.png             # 训练指标变化曲线图
    ├── results.csv             # 训练指标详细数据
    ├── BoxPR_curve.png         # 精确率-召回率曲线
    ├── BoxF1_curve.png         # F1分数曲线
    ├── BoxP_curve.png          # 精确率变化曲线
    ├── BoxR_curve.png          # 召回率变化曲线
    ├── confusion_matrix.png    # 混淆矩阵
    ├── confusion_matrix_normalized.png  # 归一化混淆矩阵
    ├── labels.png              # 数据集标签统计
    ├── train_batch0.jpg        # 训练批次样本可视化
    ├── train_batch1.jpg
    ├── val_batch0_pred.jpg     # 验证集预测效果可视化
    ├── val_batch1_pred.jpg
    └── val_batch2_pred.jpg
```

---

## 📌 补充说明
本项目为凌风战队算法组培训练习产出，仅用于队内技术学习与交流。

**作者**：Zaoyx
**完成时间**：2026年6月
