import tkinter as tk
from tkinter import ttk, messagebox

class RumourDetailView:
    """View สำหรับแสดงรายละเอียดข่าวลือ"""
    
    def __init__(self, parent, rumour_controller, report_controller, user_controller):
        self.parent = parent
        self.rumour_controller = rumour_controller
        self.report_controller = report_controller
        self.user_controller = user_controller
        self.frame = None
        self.current_rumour_id = None
        
    def create_view(self, rumour_id):
        """สร้างหน้าจอรายละเอียดข่าวลือ"""
        self.current_rumour_id = rumour_id
        
        # ล้างหน้าจอเดิม
        if self.frame:
            self.frame.destroy()
        
        self.frame = ttk.Frame(self.parent)
        self.frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # ดึงข้อมูลข่าวลือ
        rumour = self.rumour_controller.get_rumour_detail(rumour_id)
        
        if not rumour:
            messagebox.showerror("ข้อผิดพลาด", "ไม่พบข่าวลือนี้ในระบบ")
            return
        
        # หัวข้อ
        title_label = ttk.Label(self.frame, text="📄 รายละเอียดข่าวลือ", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # ข้อมูลข่าวลือ
        info_frame = ttk.LabelFrame(self.frame, text="ข้อมูลพื้นฐาน", padding=10)
        info_frame.pack(fill='x', pady=10)
        
        info_data = [
            ("รหัสข่าวลือ:", rumour['id']),
            ("หัวข้อข่าว:", rumour['title']),
            ("แหล่งที่มา:", rumour['source']),
            ("วันที่สร้าง:", rumour['created_date']),
            ("คะแนนความน่าเชื่อถือ:", str(rumour['credibility_score'])),
            ("สถานะ:", "🔴 PANIC" if rumour['status'] == 'panic' else "🟢 ปกติ"),
            ("ได้รับการยืนยัน:", "✓ ใช่" if rumour.get('verified', False) else "✗ ยังไม่ได้รับการยืนยัน"),
            ("จำนวนรายงาน:", str(rumour['report_count']))
        ]
        
        for i, (label, value) in enumerate(info_data):
            ttk.Label(info_frame, text=label, font=('Arial', 10, 'bold')).grid(
                row=i, column=0, sticky='w', padx=5, pady=3)
            ttk.Label(info_frame, text=value, font=('Arial', 10)).grid(
                row=i, column=1, sticky='w', padx=5, pady=3)
        
        # สถิติการรายงาน
        stats_frame = ttk.LabelFrame(self.frame, text="สถิติการรายงาน", padding=10)
        stats_frame.pack(fill='x', pady=10)
        
        stats = self.report_controller.get_report_statistics(rumour_id)
        
        stat_text = f"บิดเบือน: {stats['บิดเบือน']}  |  ปลุกปั่น: {stats['ปลุกปั่น']}  |  ข้อมูลเท็จ: {stats['ข้อมูลเท็จ']}"
        ttk.Label(stats_frame, text=stat_text, font=('Arial', 10)).pack()
        
        # รายการรายงาน
        reports_frame = ttk.LabelFrame(self.frame, text="รายการรายงานทั้งหมด", padding=10)
        reports_frame.pack(fill='both', expand=True, pady=10)
        
        # Treeview สำหรับรายงาน
        columns = ('ผู้รายงาน', 'วันที่รายงาน', 'ประเภท')
        
        tree_frame = ttk.Frame(reports_frame)
        tree_frame.pack(fill='both', expand=True)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.report_tree = ttk.Treeview(tree_frame, columns=columns, show='headings',
                                       yscrollcommand=scrollbar.set, height=8)
        scrollbar.config(command=self.report_tree.yview)
        
        self.report_tree.heading('ผู้รายงาน', text='รหัสผู้รายงาน')
        self.report_tree.heading('วันที่รายงาน', text='วันที่รายงาน')
        self.report_tree.heading('ประเภท', text='ประเภทรายงาน')
        
        self.report_tree.column('ผู้รายงาน', width=150)
        self.report_tree.column('วันที่รายงาน', width=150)
        self.report_tree.column('ประเภท', width=200)
        
        self.report_tree.pack(fill='both', expand=True)
        
        # แสดงรายงาน
        for report in rumour['reports']:
            self.report_tree.insert('', 'end', values=(
                report['user_id'],
                report['report_date'],
                report['report_type']
            ))
        
        # ปุ่มต่างๆ
        btn_frame = ttk.Frame(self.frame)
        btn_frame.pack(pady=10)
        
        # ปุ่มรายงาน (ถ้ายังไม่ verified)
        if not rumour.get('verified', False):
            report_btn = ttk.Button(btn_frame, text="รายงานข่าวลือนี้", 
                                   command=self.show_report_dialog)
            report_btn.pack(side='left', padx=5)
        
        # ปุ่มยืนยัน (สำหรับ verifier เท่านั้น)
        if self.user_controller.is_verifier() and not rumour.get('verified', False):
            verify_btn = ttk.Button(btn_frame, text="ยืนยันข่าวลือ", 
                                   command=self.verify_rumour,
                                   style='Accent.TButton')
            verify_btn.pack(side='left', padx=5)
    
    def show_report_dialog(self):
        """แสดงหน้าต่างสำหรับรายงานข่าวลือ"""
        if not self.user_controller.is_logged_in():
            messagebox.showwarning("คำเตือน", "กรุณาเข้าสู่ระบบก่อนรายงาน")
            return
        
        # สร้างหน้าต่าง dialog
        dialog = tk.Toplevel(self.parent)
        dialog.title("รายงานข่าวลือ")
        dialog.geometry("400x250")
        dialog.resizable(False, False)
        
        # ตรงกลางหน้าจอ
        dialog.transient(self.parent)
        dialog.grab_set()
        
        ttk.Label(dialog, text="เลือกประเภทการรายงาน", 
                 font=('Arial', 12, 'bold')).pack(pady=20)
        
        report_type_var = tk.StringVar(value="ข้อมูลเท็จ")
        
        types = ["บิดเบือน", "ปลุกปั่น", "ข้อมูลเท็จ"]
        for type_name in types:
            ttk.Radiobutton(dialog, text=type_name, value=type_name, 
                           variable=report_type_var).pack(anchor='w', padx=50, pady=5)
        
        def submit_report():
            user = self.user_controller.get_current_user()
            success, message = self.report_controller.create_report(
                user['id'], 
                self.current_rumour_id, 
                report_type_var.get()
            )
            
            if success:
                messagebox.showinfo("สำเร็จ", message)
                dialog.destroy()
                # รีเฟรชหน้าจอ
                self.create_view(self.current_rumour_id)
            else:
                messagebox.showerror("ข้อผิดพลาด", message)
        
        ttk.Button(dialog, text="ยืนยันการรายงาน", 
                  command=submit_report).pack(pady=20)
    
    def verify_rumour(self):
        """ยืนยันข่าวลือ"""
        # สร้างหน้าต่าง dialog
        dialog = tk.Toplevel(self.parent)
        dialog.title("ยืนยันข่าวลือ")
        dialog.geometry("400x260")
        dialog.resizable(False, False)
        
        # ตรงกลางหน้าจอ
        dialog.transient(self.parent)
        dialog.grab_set()
        
        # ข้อความแจ้งเตือน
        ttk.Label(
            dialog,
            text="⚠️ หลังจากยืนยันแล้วจะไม่สามารถรายงานเพิ่มได้",
            font=('Arial', 9, 'italic'),
            foreground='red'
        ).pack(pady=(15, 10))
        
        # หัวข้อ
        ttk.Label(
            dialog,
            text="เลือกผลการยืนยัน",
            font=('Arial', 12, 'bold')
        ).pack(pady=15)
        
        # ตัวแปรเก็บผลการเลือก
        verification_result_var = tk.StringVar(value="จริง")
        
        # ตัวเลือก
        results = [
            ("✅ ข้อมูลจริง", "จริง"),
            ("❌ ข้อมูลเท็จ", "เท็จ")
        ]
        
        for text, value in results:
            ttk.Radiobutton(
                dialog,
                text=text,
                value=value,
                variable=verification_result_var
            ).pack(anchor='w', padx=50, pady=5)
        
        def submit_verification():
            """ฟังก์ชันเมื่อกดยืนยัน"""
            selected_result = verification_result_var.get()
            
            # บันทึกการยืนยัน
            self.rumour_controller.verify_rumour(self.current_rumour_id)
            self.rumour_controller.set_verification_result(
                self.current_rumour_id,
                selected_result
            )
            
            # แสดงข้อความสำเร็จ
            result_text = "ข้อมูลจริง" if selected_result == "จริง" else "ข้อมูลเท็จ"
            messagebox.showinfo(
                "สำเร็จ",
                f"ยืนยันข่าวลือเรียบร้อยแล้ว\nผลการยืนยัน: {result_text}"
            )
            
            dialog.destroy()
            # รีเฟรชหน้าจอ
            self.create_view(self.current_rumour_id)
        
        # ปุ่มยืนยัน
        ttk.Button(
            dialog,
            text="✓ ยืนยันการตรวจสอบ",
            command=submit_verification
        ).pack(pady=20)
    
    def destroy(self):
        """ทำลาย view"""
        if self.frame:
            self.frame.destroy()
