
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from download_engine import DownloadEngine
import queue
import os

APP_NAME = "YOUR AAMIR DOWNLOADX PRO"

class AamirDownloadX:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("1100x700")
        self.root.configure(bg="#101522")

        self.folder = os.path.join(
            os.path.expanduser("~"), "Downloads"
        )
        os.makedirs(self.folder, exist_ok=True)

        self.events = queue.Queue()
        self.engines = {}
        self.build_ui()
        self.check_events()

    def build_ui(self):
        side = tk.Frame(self.root, bg="#171F30", width=220)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)

        tk.Label(
            side, text="YOUR AAMIR",
            bg="#171F30", fg="#55B8FF",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=(30, 5))

        tk.Label(
            side, text="DOWNLOADX PRO",
            bg="#171F30", fg="white",
            font=("Segoe UI", 11, "bold")
        ).pack(pady=(0, 30))

        for name in [
            "All Downloads", "Downloading",
            "Completed", "Video Downloads",
            "Audio Downloads", "Documents",
            "Failed Downloads", "Settings"
        ]:
            tk.Label(
                side, text="  " + name,
                bg="#171F30", fg="white",
                font=("Segoe UI", 11),
                anchor="w", padx=15, pady=12
            ).pack(fill="x")

        main = tk.Frame(self.root, bg="#101522")
        main.pack(side="left", fill="both", expand=True)

        tk.Label(
            main, text="Download Center",
            bg="#101522", fg="white",
            font=("Segoe UI", 24, "bold")
        ).pack(anchor="w", padx=25, pady=25)

        self.url = tk.Entry(
            main, bg="#263449", fg="white",
            insertbackground="white",
            font=("Segoe UI", 12), relief="flat"
        )
        self.url.pack(fill="x", padx=25, ipady=12)

        bar = tk.Frame(main, bg="#101522")
        bar.pack(fill="x", padx=25, pady=12)

        tk.Button(
            bar, text="DOWNLOAD NOW",
            command=self.start_download,
            bg="#1687F8", fg="white",
            relief="flat", padx=18, pady=10
        ).pack(side="left")

        tk.Button(
            bar, text="PAUSE",
            command=self.pause_download
        ).pack(side="left", padx=5)

        tk.Button(
            bar, text="RESUME",
            command=self.resume_download
        ).pack(side="left", padx=5)

        tk.Button(
            bar, text="STOP",
            command=self.stop_download
        ).pack(side="left", padx=5)

        tk.Button(
            bar, text="CHOOSE FOLDER",
            command=self.choose_folder
        ).pack(side="right")

        columns = ("name", "size", "progress", "speed", "status")
        self.table = ttk.Treeview(
            main, columns=columns, show="headings"
        )

        for col, title in zip(
            columns,
            ["FILE NAME", "SIZE", "PROGRESS", "SPEED", "STATUS"]
        ):
            self.table.heading(col, text=title)

        self.table.pack(
            fill="both", expand=True, padx=25, pady=15
        )

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#1B2638",
            foreground="white",
            fieldbackground="#1B2638",
            rowheight=35
        )
        style.configure(
            "Treeview.Heading",
            background="#263B59",
            foreground="white"
        )

        tk.Label(
            main, text="YOUR AAMIR | DOWNLOADX PRO",
            bg="#171F30", fg="#55B8FF",
            anchor="w", padx=15, pady=10
        ).pack(fill="x", side="bottom")

    def choose_folder(self):
        folder = filedialog.askdirectory(
            initialdir=self.folder
        )
        if folder:
            self.folder = folder

    def start_download(self):
        url = self.url.get().strip()

        if not url.startswith(("http://", "https://")):
            messagebox.showerror(
                "Invalid Link",
                "Please enter a valid HTTP or HTTPS link."
            )
            return

        item = self.table.insert(
            "", "end",
            values=("Starting...", "0 MB", "0%", "0 KB/s", "Starting")
        )

        engine = DownloadEngine(
            url,
            self.folder,
            callback=lambda *data: self.events.put((item, data))
        )

        self.engines[item] = engine
        engine.start()
        self.url.delete(0, "end")

    def selected_engine(self):
        selected = self.table.selection()
        if selected:
            return self.engines.get(selected[0])
        return None

    def pause_download(self):
        engine = self.selected_engine()
        if engine:
            engine.pause()

    def resume_download(self):
        engine = self.selected_engine()
        if engine:
            engine.resume()

    def stop_download(self):
        engine = self.selected_engine()
        if engine:
            engine.stop()

    def check_events(self):
        try:
            while True:
                item, data = self.events.get_nowait()
                status, downloaded, total, speed = data

                size = f"{downloaded / 1048576:.2f} MB"
                progress = (
                    f"{downloaded * 100 / total:.1f}%"
                    if total else "Unknown"
                )
                speed_text = f"{speed / 1024:.1f} KB/s"

                if status.startswith("Failed:"):
                    status = "Failed"

                self.table.item(
                    item,
                    values=(
                        self.table.item(item, "values")[0],
                        size, progress, speed_text, status
                    )
                )

        except queue.Empty:
            pass

        self.root.after(150, self.check_events)


if __name__ == "__main__":
    root = tk.Tk()
    app = AamirDownloadX(root)
    root.mainloop()
        
