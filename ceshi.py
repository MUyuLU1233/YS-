# simple_test.py
import cv2
import tkinter as tk
from PIL import Image, ImageTk


class SimpleCameraTest:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("摄像头测试")

        self.label = tk.Label(self.root, text="等待摄像头...", bg="gray", width=80, height=30)
        self.label.pack()

        self.btn = tk.Button(self.root, text="启动摄像头", command=self.start_camera)
        self.btn.pack()

        self.cap = None
        self.is_running = False

    def start_camera(self):
        if self.cap is not None:
            self.cap.release()

        camera_id = 2  # 尝试0, 1, 2
        self.cap = cv2.VideoCapture(camera_id, cv2.CAP_DSHOW)

        if not self.cap.isOpened():
            print(f"无法打开摄像头 {camera_id}")
            return

        self.is_running = True
        self.update_frame()

    def update_frame(self):
        if self.is_running and self.cap:
            ret, frame = self.cap.read()
            if ret:
                # 转换颜色
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                # 调整大小
                h, w = frame.shape[:2]
                if w > 1000:
                    frame = cv2.resize(frame, (w // 2, h // 2))
                # 显示
                img = Image.fromarray(frame)
                imgtk = ImageTk.PhotoImage(image=img)
                self.label.config(image=imgtk)
                self.label.image = imgtk

        if self.is_running:
            self.root.after(30, self.update_frame)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = SimpleCameraTest()
    app.run()