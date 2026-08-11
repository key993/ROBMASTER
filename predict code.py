from ultralytics import YOLO

def video_infer(weight_path, video_path):
    """
    YOLOv8视频推理函数
    等价于命令行：
    yolo predict model=./train/weights/best.pt source=你的视频路径.mp4 save=True save-txt=True
    :param weight_path: 训练完成的模型权重路径
    :param video_path: 需要检测的输入视频路径
    """
    model = YOLO(weight_path)
    model.predict(
        source=video_path,
        save=True,        # 保存绘制检测框后的输出视频
        save_txt=True,    # 输出检测框txt标签文件，对应命令行 save‑txt=True
        imgsz=640,
        conf=0.25
    )

if __name__ == "__main__":
    # =========使用者需要自行修改下面两个路径=========
    MODEL = "best.pt"
    VIDEO = "test_video.mp4"

    video_infer(MODEL, VIDEO)
