import tkinter as tk
from tkinter import filedialog, messagebox
from utils.file_scanner import scan_pdfs



def select_folder():
    folder = filedialog.askdirectory(title="Select Folder")
    if folder:
        pdfs = scan_pdfs(folder)
        if pdfs:
            messagebox.showinfo("PDFs Found", f"Found{len(pdfs)}PDFs")
            for pdf in pdfs:
                print(pdf)

    else:
        messagebox.showwarning("No PDFs", "No PDF files found in this folder")



root = tk.Tk()
root.title("File Sorter")
root.geometry("800x500")
root.resizable(False, False)

label = tk.Label(root, text="File Sorter")
font=("Arial", 20)
label.pack(pady=20)


btn_scan = tk.Button(root, text="Select Folder",
                     command=select_folder, width=20, height=2)
btn_scan.pack(pady=20)



root.mainloop()