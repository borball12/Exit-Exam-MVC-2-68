import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# เพิ่ม path สำหรับ import modules
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from controllers.rumour_controller import RumourController
from controllers.user_controller import UserController
from controllers.report_controller import ReportController
from views.rumour_list_view import RumourListView
from views.rumour_detail_view import RumourDetailView
from views.summary_view import SummaryView


class RumourTrackingApp:
    """แอปพลิเคชันหลักสำหรับระบบติดตามข่าวลือ"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("ระบบติดตามข่าวลือบนสื่อสังคมออนไลน์")
        self.root.geometry("1200x800")
        
        # สร้าง Controllers
        self.rumour_controller = RumourController()
        self.user_controller = UserController()
        self.report_controller = ReportController()
        
        # ตัวแปรสำหรับเก็บ View ปัจจุบัน
        self.current_view = None
        
        # สร้าง UI
        self.create_ui()
        
        # แสดงหน้าแรก
        self.show_rumour_list()
    
    def create_ui(self):
        """สร้าง UI หลักของโปรแกรม"""
        # สร้าง Menu Bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # เมนู Navigation
        nav_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="เมนู", menu=nav_menu)
        nav_menu.add_command(label="รายการข่าวลือ", command=self.show_rumour_list)
        nav_menu.add_command(label="สรุปผล", command=self.show_summary)
        nav_menu.add_separator()
        nav_menu.add_command(label="ออกจากโปรแกรม", command=self.root.quit)
        
        # เมนูผู้ใช้
        user_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="ผู้ใช้", menu=user_menu)
        user_menu.add_command(label="เข้าสู่ระบบ", command=self.show_login)
        user_menu.add_command(label="ออกจากระบบ", command=self.logout)
        
        # สร้าง Header
        header_frame = ttk.Frame(self.root, style='Header.TFrame')
        header_frame.pack(fill='x', padx=5, pady=5)
        
        # Title
        title_label = ttk.Label(header_frame, 
                               text="🔍 ระบบติดตามข่าวลือบนสื่อสังคมออนไลน์",
                               font=('Arial', 18, 'bold'))
        title_label.pack(side='left', padx=10)
        
        # User Info
        self.user_info_label = ttk.Label(header_frame, text="ยังไม่ได้เข้าสู่ระบบ",
                                         font=('Arial', 10))
        self.user_info_label.pack(side='right', padx=10)
        
        # สร้าง Navigation Bar
        nav_frame = ttk.Frame(self.root)
        nav_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Button(nav_frame, text="📋 รายการข่าวลือ", 
                  command=self.show_rumour_list).pack(side='left', padx=5)
        ttk.Button(nav_frame, text="📊 สรุปผล", 
                  command=self.show_summary).pack(side='left', padx=5)
        
        # สร้าง Main Content Area
        self.content_frame = ttk.Frame(self.root)
        self.content_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        # สร้าง Footer
        footer_frame = ttk.Frame(self.root)
        footer_frame.pack(fill='x', padx=5, pady=5)
        
        footer_label = ttk.Label(footer_frame, 
                                text="© 2024 Rumor Tracking System | MVC Design Pattern",
                                font=('Arial', 8))
        footer_label.pack()
        
        # กำหนด Styles
        style = ttk.Style()
        style.configure('Header.TFrame', background='#e0e0e0')
    
    def update_user_info(self):
        """อัพเดทข้อมูลผู้ใช้ที่แสดงบน header"""
        if self.user_controller.is_logged_in():
            user = self.user_controller.get_current_user()
            role_text = "ผู้ตรวจสอบ" if user['role'] == 'verifier' else "ผู้ใช้ทั่วไป"
            self.user_info_label.config(
                text=f"👤 {user['name']} ({role_text})"
            )
        else:
            self.user_info_label.config(text="ยังไม่ได้เข้าสู่ระบบ")
    
    def clear_content(self):
        """ล้างเนื้อหาใน content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        if self.current_view:
            self.current_view.destroy()
            self.current_view = None
    
    def show_rumour_list(self):
        """แสดงหน้ารายการข่าวลือ"""
        self.clear_content()
        self.current_view = RumourListView(
            self.content_frame, 
            self.rumour_controller,
            self.show_rumour_detail
        )
        self.current_view.create_view()
    
    def show_rumour_detail(self, rumour_id):
        """แสดงหน้ารายละเอียดข่าวลือ"""
        self.clear_content()
        self.current_view = RumourDetailView(
            self.content_frame,
            self.rumour_controller,
            self.report_controller,
            self.user_controller
        )
        self.current_view.create_view(rumour_id)
    
    def show_summary(self):
        """แสดงหน้าสรุปผล"""
        self.clear_content()
        self.current_view = SummaryView(
            self.content_frame,
            self.rumour_controller
        )
        self.current_view.create_view()
    
    def show_login(self):
        """แสดงหน้าต่างเข้าสู่ระบบ"""
        # สร้างหน้าต่าง login
        login_window = tk.Toplevel(self.root)
        login_window.title("เข้าสู่ระบบ")
        login_window.geometry("400x300")
        login_window.resizable(False, False)
        
        # ตรงกลางหน้าจอ
        login_window.transient(self.root)
        login_window.grab_set()
        
        # หัวข้อ
        ttk.Label(login_window, text="🔐 เข้าสู่ระบบ", 
                 font=('Arial', 16, 'bold')).pack(pady=20)
        
        # ฟอร์ม
        form_frame = ttk.Frame(login_window)
        form_frame.pack(pady=20)
        
        ttk.Label(form_frame, text="รหัสผู้ใช้:").grid(row=0, column=0, sticky='w', padx=10, pady=10)
        user_id_entry = ttk.Entry(form_frame, width=25)
        user_id_entry.grid(row=0, column=1, padx=10, pady=10)
        
        ttk.Label(form_frame, text="รหัสผ่าน:").grid(row=1, column=0, sticky='w', padx=10, pady=10)
        password_entry = ttk.Entry(form_frame, width=25, show='*')
        password_entry.grid(row=1, column=1, padx=10, pady=10)
        
        # คำแนะนำ
        hint_text = "ตัวอย่าง: U001, U002, ... (รหัสผ่าน: 1234)"
        ttk.Label(login_window, text=hint_text, 
                 font=('Arial', 8), foreground='gray').pack()
        
        def do_login():
            user_id = user_id_entry.get().strip()
            password = password_entry.get().strip()
            
            if not user_id or not password:
                messagebox.showwarning("คำเตือน", "กรุณากรอกข้อมูลให้ครบถ้วน")
                return
            
            success, message = self.user_controller.login(user_id, password)
            
            if success:
                messagebox.showinfo("สำเร็จ", message)
                self.update_user_info()
                login_window.destroy()
            else:
                messagebox.showerror("ข้อผิดพลาด", message)
                password_entry.delete(0, tk.END)
        
        # ปุ่มเข้าสู่ระบบ
        ttk.Button(login_window, text="เข้าสู่ระบบ", 
                  command=do_login).pack(pady=10)
        
        # กด Enter เพื่อ login
        password_entry.bind('<Return>', lambda e: do_login())
        
        # Focus ที่ user_id_entry
        user_id_entry.focus()
    
    def logout(self):
        """ออกจากระบบ"""
        if self.user_controller.is_logged_in():
            result = messagebox.askyesno("ยืนยัน", "คุณต้องการออกจากระบบหรือไม่?")
            if result:
                self.user_controller.logout()
                self.update_user_info()
                messagebox.showinfo("สำเร็จ", "ออกจากระบบเรียบร้อยแล้ว")
        else:
            messagebox.showinfo("แจ้งเตือน", "คุณยังไม่ได้เข้าสู่ระบบ")


def main():
    """ฟังก์ชันหลักสำหรับรันโปรแกรม"""
    root = tk.Tk()
    app = RumourTrackingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
