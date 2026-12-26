import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import qrcode
from PIL import ImageTk


class QRCodeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QR 코드 만들기")
        self.root.geometry("440x520")
        self.root.minsize(360, 420)

        self.qr_image = None
        self.preview_image = None

        frame = ttk.Frame(root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="주소").pack(anchor="w")
        self.address = ttk.Entry(frame)
        self.address.pack(fill="x", pady=(6, 12))
        self.address.insert(0, "https://sudo2100.github.io/mysite/")
        self.address.bind("<Return>", lambda _event: self.make_qr())

        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(0, 14))
        ttk.Button(buttons, text="만들기", command=self.make_qr).pack(side="left")
        ttk.Button(buttons, text="저장", command=self.save_qr).pack(side="left", padx=8)

        self.preview = ttk.Label(frame, text="주소를 입력하고 [만들기]를 눌러 주세요.", anchor="center")
        self.preview.pack(fill="both", expand=True)

    def make_qr(self):
        address = self.address.get().strip()
        if not address:
            messagebox.showwarning("주소 입력", "QR 코드로 만들 주소를 입력해 주세요.", parent=self.root)
            self.address.focus_set()
            return

        try:
            self.qr_image = qrcode.make(address)
            display = self.qr_image.copy()
            display.thumbnail((340, 340))
            self.preview_image = ImageTk.PhotoImage(display)
            self.preview.configure(image=self.preview_image, text="")
        except Exception as exc:
            messagebox.showerror("QR 코드 생성 실패", str(exc), parent=self.root)

    def save_qr(self):
        if self.qr_image is None:
            messagebox.showinfo("저장할 QR 코드 없음", "먼저 [만들기]를 눌러 QR 코드를 만들어 주세요.", parent=self.root)
            return

        path = filedialog.asksaveasfilename(
            parent=self.root,
            title="QR 코드 저장",
            defaultextension=".png",
            initialfile="qr_code.png",
            filetypes=[("PNG 그림", "*.png")],
        )
        if not path:
            return

        try:
            self.qr_image.save(path, format="PNG")
            messagebox.showinfo("저장 완료", f"PNG 파일로 저장했습니다.\n{path}", parent=self.root)
        except OSError as exc:
            messagebox.showerror("저장 실패", str(exc), parent=self.root)


if __name__ == "__main__":
    root = tk.Tk()
    QRCodeApp(root)
    root.mainloop()
