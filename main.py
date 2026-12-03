import tkinter as tk
from tkinter import ttk

APP_NAME = "YOUR AAMIR DOWNLOADX PRO"

root = tk.Tk()
root.title(APP_NAME)
root.geometry("1100x700")
root.configure(bg="#101522")

sidebar = tk.Frame(root, bg="#171F30", width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar, text="YOUR AAMIR",
    bg="#171F30", fg="#55B8FF",
    font=("Segoe UI", 20, "bold")
).pack(pady=(30, 5))

tk.Label(
    sidebar, text="DOWNLOADX PRO",
    bg="#171F30", fg="white",
    font=("Segoe UI", 11, "bold")
).pack(pady=(0, 35))

for name in [
    "All Downloads",
    "Downloading",
    "Completed",
    "Video Downloads",
    "Audio Downloads",
    "Documents",
    "Failed Downloads",
    "Download Queue",
    "Settings"
]:
    tk.Button(
        sidebar, text="   " + name,
        bg="#171F30", fg="white",
        activebackground="#263B59",
        relief="flat", anchor="w",
        font=("Segoe UI", 11),
        padx=12, pady=12
    ).pack(fill="x", padx=8)

main = tk.Frame(root, bg="#101522")
main.pack(side="left", fill="both", expand=True)

header = tk.Frame(main, bg="#101522")
header.pack(fill="x", padx=25, pady=25)

tk.Label(
    header, text="Download Center",
    bg="#101522", fg="white",
    font=("Segoe UI", 24, "bold")
).pack(side="left")

tk.Label(
    main, text="PASTE DOWNLOAD LINK",
    bg="#101522", fg="#8EA8C8",
    font=("Segoe UI", 10, "bold")
).pack(anchor="w", padx=25, pady=(20, 5))

link = tk.Entry(
    main, bg="#1B2638", fg="white",
    insertbackground="white",
    relief="flat", font=("Segoe UI", 13)
)
link.pack(fill="x", padx=25, ipady=14)

tk.Button(
    main, text="⬇  DOWNLOAD NOW",
    bg="#1687F8", fg="white",
    font=("Segoe UI", 12, "bold"),
    relief="flat", padx=25, pady=13
).pack(anchor="e", padx=25, pady=18)

columns = ("name", "size", "progress", "speed", "status")

table = ttk.Treeview(
    main, columns=columns, show="headings"
)

for col, title in zip(
    columns,
    ["FILE NAME", "SIZE", "PROGRESS", "SPEED", "STATUS"]
):
    table.heading(col, text=title)

table.pack(fill="both", expand=True, padx=25, pady=15)

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background="#1B2638",
    foreground="white",
    fieldbackground="#1B2638",
    rowheight=38
)
style.configure(
    "Treeview.Heading",
    background="#263B59",
    foreground="white"
)

tk.Label(
    main,
    text="YOUR AAMIR  |  DOWNLOADX PRO",
    bg="#171F30", fg="#55B8FF",
    anchor="w", padx=15, pady=12
).pack(fill="x", side="bottom")

root.mainloop()
