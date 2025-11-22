import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, scrolledtext
import time
import os
import sys
from PIL import Image, ImageDraw, ImageTk 

# === Configuration & Setup ===
SAVE_DIR = "david_os_files"
os.makedirs(SAVE_DIR, exist_ok=True)
OS_BUILD = "2.0 (Build 25H2, Rev. 1021)"
DEVELOPER = "Sam"
BG_IMAGE_PATH = os.path.join(SAVE_DIR, "bg.jpg")

# === Simulated Window Base Class ===
class SimulatedWindow(tk.Toplevel):
    def __init__(self, parent, title, geometry_str="400x300", bg_color="#222"):
        super().__init__(parent)
        self.title(title)
        self.geometry(geometry_str)
        self.configure(bg=bg_color)
        self.grab_set() # Grab focus for the simulated OS environment

# === Application Implementations (Notepad, Calculator, Explorer, Office Suite Apps, Settings, Dosver, Installer) ===
# These remain the same as the previous response, organized as classes.
# The full code below includes them.

class NotepadApp(SimulatedWindow):
    def __init__(self, parent):
        super().__init__(parent, "Notepad", "400x300", bg_color="#fff")
        self.text_area = tk.Text(self, wrap="word", font=("Segoe UI", 12), bg="#fff", fg="#000")
        self.text_area.pack(expand=True, fill="both")
        tk.Button(self, text="Save", command=self.save_file, bg="#444", fg="white").pack(side="bottom", fill="x")
    def save_file(self):
        file_path = filedialog.asksaveasfilename(initialdir=SAVE_DIR, defaultextension=".txt", filetypes=[("Text Files", "*.txt")], parent=self)
        if file_path:
            with open(file_path, "w") as file: file.write(self.text_area.get("1.0", tk.END))
            messagebox.showinfo("Saved", f"File saved.", parent=self)

class CalculatorApp(SimulatedWindow):
    def __init__(self, parent):
        super().__init__(parent, "Calculator", "250x300", bg_color="#222")
        self.expr = ""
        self.equation = tk.StringVar()
        entry = tk.Entry(self, textvariable=self.equation, font=("Segoe UI", 14), bd=5, relief="ridge")
        entry.grid(row=0, column=0, columnspan=4, ipadx=5, ipady=5)
        buttons = [
            ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3), ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
            ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3), ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
        ]
        for (text, row, col) in buttons:
            action = lambda x=text: self.press(x) if x != '=' else self.equalpress()
            tk.Button(self, text=text, command=action, width=5, height=2, font=("Segoe UI", 12)).grid(row=row, column=col)
        tk.Button(self, text='C', command=self.clear, width=22, height=2, font=("Segoe UI", 12)).grid(row=5, column=0, columnspan=4)
    def press(self, num): self.expr += str(num); self.equation.set(self.expr)
    def equalpress(self):
        try: total = str(eval(self.expr)); self.equation.set(total); self.expr = total
        except: self.equation.set("Error"); self.expr = ""
    def clear(self): self.expr = ""; self.equation.set("")

class FileExplorerApp(SimulatedWindow):
    def __init__(self, parent):
        super().__init__(parent, "File Explorer", "300x300", bg_color="#222")
        tk.Label(self, text="Saved Files", bg="#222", fg="white", font=("Segoe UI", 12)).pack(pady=5)
        self.file_list = tk.Listbox(self, bg="#fff", fg="#000", font=("Segoe UI", 10))
        self.file_list.pack(fill="both", expand=True, padx=5, pady=5)
        self.refresh_file_list()
        tk.Button(self, text="Open Selected File", command=self.open_selected_file, bg="#444", fg="white").pack(fill="x")
    def refresh_file_list(self):
        self.file_list.delete(0, tk.END)
        for file in os.listdir(SAVE_DIR): self.file_list.insert(tk.END, file)
    def open_selected_file(self):
        selected = self.file_list.get(tk.ACTIVE)
        if selected:
            with open(os.path.join(SAVE_DIR, selected), "r") as f: content = f.read()
            viewer = SimulatedWindow(self, selected, "300x200", "#fff")
            text = tk.Text(viewer, wrap="word", font=("Segoe UI", 10), bg="#fff", fg="#000")
            text.insert("1.0", content); text.pack(expand=True, fill="both")

class DavidWordApp(SimulatedWindow):
    def __init__(self, parent):
        super().__init__(parent, "David Office Word", "600x400", bg_color="#fff")
        self.text_widget = tk.Text(self, wrap=tk.WORD, undo=True, padx=10, pady=10)
        self.text_widget.pack(expand=True, fill=tk.BOTH)
        tk.Button(self, text="Save As TXT", command=self.save_file, bg="#444", fg="white").pack(side="bottom", fill="x")
    def save_file(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Documents", "*.txt")], initialdir=os.path.abspath(SAVE_DIR), parent=self)
        if file_path:
            with open(file_path, "w") as file: file.write(self.text_widget.get("1.0", tk.END))
            messagebox.showinfo("Save Successful", "File saved.", parent=self)

class DavidPaintApp(SimulatedWindow):
    def __init__(self, parent):
        super().__init__(parent, "David Paint Board", "500x400", bg_color="#fff")
        self.canvas = tk.Canvas(self, bg="white", highlightthickness=0)
        self.canvas.pack(expand=tk.YES, fill=tk.BOTH)
        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<ButtonRelease-1>", lambda e: (setattr(self, 'old_x', None), setattr(self, 'old_y', None)))
        self.old_x, self.old_y, self.penwidth, self.color = None, None, 5, "black"
        tk.Button(self, text="Save As PNG", command=self.save_image, bg="#444", fg="white").pack(side="bottom", fill="x")
    def paint(self, event):
        if self.old_x and self.old_y:
            self.canvas.create_line(self.old_x, self.old_y, event.x, event.y, width=self.penwidth, fill=self.color, capstyle=tk.ROUND, smooth=tk.TRUE, splinesteps=12)
        self.old_x, self.old_y = event.x, event.y
    def save_image(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")], initialdir=os.path.abspath(SAVE_DIR), parent=self)
        if file_path:
            try:
                temp_ps = "temp_drawing.ps"
                self.canvas.postscript(file=temp_ps, colormode='color')
                Image.open(temp_ps).save(file_path)
                os.remove(temp_ps)
                messagebox.showinfo("Save Successful", "Image saved.", parent=self)
            except Exception as e:
                messagebox.showerror("Error", f"An error occurred: {e}", parent=self)

class DavidSlidesApp(SimulatedWindow):
    def __init__(self, parent):
        super().__init__(parent, "David Office Slides", "600x400", bg_color="#eee")
        tk.Label(self, text="David Office Slides (Basic Viewer/Notes)", font=("Helvetica", 16), bg="#eee").pack(pady=20)
        self.notes_entry = tk.Text(self, height=15, width=60, padx=10, pady=10)
        self.notes_entry.pack(pady=10)
        self.notes_entry.insert(tk.END, "Enter presentation notes here...")
        tk.Button(self, text="Save Notes", command=self.save_slide_notes, bg="#444", fg="white").pack(side="bottom", fill="x")
    def save_slide_notes(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Documents", "*.txt")], initialdir=os.path.abspath(SAVE_DIR), initialfile="slide_notes.txt", parent=self)
        if file_path:
            with open(file_path, "w") as file: file.write(self.notes_entry.get("1.0", tk.END))
            messagebox.showinfo("Save Successful", "Slide notes saved.", parent=self)

class SettingsApp(SimulatedWindow):
    def __init__(self, parent, desktop_instance):
        super().__init__(parent, "User Settings", "400x350", bg_color="#222")
        self.desktop = desktop_instance
        tk.Label(self, text="David OS Settings", font=("Segoe UI", 16), bg="#222", fg="white").pack(pady=10)
        tk.Label(self, text="PC Name:", bg="#222", fg="white").pack()
        self.pcname_entry = tk.Entry(self, font=("Segoe UI", 12))
        self.pcname_entry.pack()
        tk.Button(self, text="Apply Name", command=self.apply_pcname, bg="#444", fg="white").pack(pady=5)
        tk.Button(self, text="View OS Details (Dosver)", command=self.view_os_details, bg="#444", fg="white").pack(pady=10)
    def apply_pcname(self):
        new_name = self.pcname_entry.get()
        if new_name: self.desktop.update_pc_name(new_name); messagebox.showinfo("Success", "PC name updated.", parent=self)
    def view_os_details(self): DosverApp(self.desktop.root)

class DosverApp(SimulatedWindow):
    def __init__(self, parent):
        super().__init__(parent, "Dosver (About David OS)", "350x200", bg_color="#1e3c72")
        tk.Label(self, text="David OS Simulator", font=("Segoe UI", 20, "bold"), fg="white", bg="#1e3c72").pack(pady=10)
        tk.Label(self, text=f"Version: {OS_BUILD}", fg="white", bg="#1e3c72").pack()
        tk.Label(self, text=f"Developer: {DEVELOPER}", fg="white", bg="#1e3c72").pack()
        tk.Label(self, text="© 2025 David Corporation.", fg="white", bg="#1e3c72").pack(pady=20)
        tk.Button(self, text="OK", command=self.destroy, width=10).pack()

class ExeInstallerApp(SimulatedWindow):
    def __init__(self, parent):
        super().__init__(parent, "Installing AwesomeApp v1.0", "400x150", bg_color="#eee")
        tk.Label(self, text="AwesomeApp v1.0 Installer (SIMULATED)", font=("Segoe UI", 14, "bold"), bg="#eee").pack(pady=10)
        self.progress_label = tk.Label(self, text="Starting installation...", bg="#eee")
        self.progress_label.pack()
        self.progress_bar_frame = tk.Frame(self, bg="#ccc", height=10, relief=tk.SUNKEN)
        self.progress_bar_frame.pack(fill="x", padx=20, pady=5)
        self.progress_bar = tk.Frame(self.progress_bar_frame, bg="green", height=10, width=0)
        self.progress_bar.pack(anchor="w")
        self.perform_installation(0)
    def perform_installation(self, width):
        if width < self.progress_bar_frame.winfo_width():
            width += 10
            self.progress_bar.config(width=width)
            if width < 100: self.progress_label.config(text="Copying files...")
            elif width < 250: self.progress_label.config(text="Configuring system...")
            else: self.progress_label.config(text="Finalizing...")
            self.after(100, self.perform_installation, width)
        else:
            self.progress_label.config(text="Installation complete!")
            messagebox.showinfo("Success", "AwesomeApp has been installed successfully (Simulated).", parent=self)
            self.after(2000, self.destroy)

# === Main Desktop/OS Class ===

class DavidOSDesktop:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("David OS 2.0")
        self.root.attributes("-fullscreen", True)
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()

        self.canvas = tk.Canvas(self.root, bg="#1e3c72")
        self.canvas.pack(fill="both", expand=True)
        self.load_background_image()
        self.pc_name_text_id = self.canvas.create_text(self.screen_width//2, self.screen_height//2 - 100,
                               text=f"DefaultPC - David OS {OS_BUILD}", font=("Segoe UI", 40, "bold"), fill="white")

        self.taskbar = tk.Frame(self.root, bg="#333", height=40)
        self.taskbar.place(x=0, y=self.screen_height - 40, width=self.screen_width)
        self.clock_label = tk.Label(self.taskbar, bg="#333", fg="white", font=("Segoe UI", 10))
        self.clock_label.place(x=self.screen_width - 80, y=10)
        self.update_clock()

        self.start_menu = tk.Frame(self.root, bg="#111", width=300, height=450)
        self.start_menu.place_forget()
        self.setup_start_menu()
        
        start_btn = tk.Button(self.taskbar, text="Start", bg="#444", fg="white", command=self.toggle_start_menu)
        start_btn.place(x=self.screen_width//2 - 30, y=5, width=60, height=30)
        self.root.bind("<Button-1>", self.click_outside)

    def load_background_image(self):
        if os.path.exists(BG_IMAGE_PATH):
            try:
                img = Image.open(BG_IMAGE_PATH)
                img = img.resize((self.screen_width, self.screen_height), Image.Resampling.LANCZOS)
                self.bg_photo = ImageTk.PhotoImage(img)
                self.canvas.create_image(0, 0, image=self.bg_photo, anchor=tk.NW)
                self.canvas.tag_raise(self.pc_name_text_id) 
            except Exception as e:
                print(f"Error loading background image: {e}")
        # Fallback to color is handled by initial canvas config

    def update_pc_name(self, name):
        self.canvas.itemconfig(self.pc_name_text_id, text=f"{name} - David OS {OS_BUILD}")
    def update_clock(self):
        self.clock_label.config(text=time.strftime("%H:%M:%S"))
        self.root.after(1000, self.update_clock)
    def toggle_start_menu(self):
        if self.start_menu.winfo_ismapped(): self.start_menu.place_forget()
        else: self.start_menu.place(x=self.screen_width//2 - 150, y=self.screen_height - 490)
    def click_outside(self, event):
        if self.start_menu.winfo_ismapped() and not self.start_menu.winfo_containing(event.x_root, event.y_root):
            self.start_menu.place_forget()

    # --- Power Actions Callbacks ---
    def shutdown(self): self.root.destroy()
    def reboot(self): messagebox.showinfo("Reboot", "System will reboot... (simulated)"); self.shutdown() # Destroys current window
    def lock(self): messagebox.showinfo("Lock", "System locked... (simulated)")
    def sleep(self): messagebox.showinfo("Sleep", "System sleeping... (simulated)")

    def setup_start_menu(self):
        tk.Label(self.start_menu, text="Pinned Apps", font=("Segoe UI", 12, "bold"), bg="#111", fg="white").pack(anchor="w", padx=20, pady=10)
        pinned_frame = tk.Frame(self.start_menu, bg="#111")
        pinned_frame.pack(pady=5)
        def icon_button(name, command, row, col):
            tk.Button(pinned_frame, text=name, width=10, height=2, bg="#333", fg="white", command=command).grid(row=row, column=col, padx=5, pady=5)

        # All Apps
        icon_button("Notepad", lambda: NotepadApp(self.root), 0, 0)
        icon_button("Explorer", lambda: FileExplorerApp(self.root), 0, 1)
        icon_button("Calc", lambda: CalculatorApp(self.root), 0, 2)
        icon_button("D. Word", lambda: DavidWordApp(self.root), 1, 0)
        icon_button("D. Paint", lambda: DavidPaintApp(self.root), 1, 1)
        icon_button("D. Slides", lambda: DavidSlidesApp(self.root), 1, 2)
        icon_button("Settings", lambda: SettingsApp(self.root, self), 2, 0)
        icon_button("Installer", lambda: ExeInstallerApp(self.root), 2, 1)
        icon_button("Dosver", lambda: DosverApp(self.root), 2, 2)

        tk.Frame(self.start_menu, bg="purple", height=2, width=280).pack(pady=10)
        
        # --- Power Options (Restored) ---
        power_frame = tk.Frame(self.start_menu, bg="#111")
        power_frame.pack(pady=5)
        def power_button(label, command):
            btn = tk.Label(power_frame, text=label, font=("Segoe UI", 12, "bold"), bg="#111", fg="white", cursor="hand2", pady=5)
            btn.pack(anchor="w", padx=20)
            btn.bind("<Button-1>", lambda e: [command(), self.start_menu.place_forget()])

        power_button("Shutdown", self.shutdown)
        power_button("Reboot", self.reboot)
        power_button("Lock", self.lock)
        power_button("Sleep", self.sleep)


    def run(self):
        self.root.mainloop()

# === Boot Screen (remains procedural for simplicity) ===
def boot_sequence():
    boot = tk.Tk()
    boot.title("Booting David OS 2.0")
    boot.attributes("-fullscreen", True)
    boot.configure(bg="#000")
    tk.Label(boot, text="DAVID OPERATING SYSTEM", font=("Segoe UI", 40, "bold"), fg="white", bg="#000").pack(pady=200)
    progress = tk.Label(boot, text="Initializing kernel...", font=("Segoe UI", 16), fg="lime", bg="#000")
    progress.pack(pady=30)
    def finish_boot():
        boot.destroy()
        desktop = DavidOSDesktop()
        desktop.run()
    boot.after(3000, finish_boot) 
    boot.mainloop()

if __name__ == "__main__":
    if not os.path.exists(BG_IMAGE_PATH):
         print(f"Warning: '{BG_IMAGE_PATH}' not found. Using solid color background.")
    boot_sequence()
