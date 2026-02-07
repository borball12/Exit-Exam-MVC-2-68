import tkinter as tk
from tkinter import ttk

class SummaryView:
    """View สำหรับแสดงสรุปผลข่าวลือ"""
    
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.frame = None
        
    def create_view(self):
        """สร้างหน้าจอสรุปผล"""
        # ล้างหน้าจอเดิม
        if self.frame:
            self.frame.destroy()
        
        self.frame = ttk.Frame(self.parent)
        self.frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # หัวข้อ
        title_label = ttk.Label(self.frame, text="📊 สรุปผลข่าวลือ", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # แบ่งออกเป็น 2 ส่วน
        # ส่วนที่ 1: ข่าวลือที่เข้าสู่สถานะ PANIC
        panic_frame = ttk.LabelFrame(self.frame, text="🔴 ข่าวลือที่เข้าสู่สถานะ PANIC", 
                                     padding=10)
        panic_frame.pack(fill='both', expand=True, pady=10)
        
        # Treeview สำหรับ panic
        panic_columns = ('ID', 'หัวข้อข่าว', 'แหล่งที่มา', 'จำนวนรายงาน', 'คะแนน')
        
        panic_tree_frame = ttk.Frame(panic_frame)
        panic_tree_frame.pack(fill='both', expand=True)
        
        panic_scrollbar = ttk.Scrollbar(panic_tree_frame)
        panic_scrollbar.pack(side='right', fill='y')
        
        self.panic_tree = ttk.Treeview(panic_tree_frame, columns=panic_columns, 
                                      show='headings', yscrollcommand=panic_scrollbar.set,
                                      height=8)
        panic_scrollbar.config(command=self.panic_tree.yview)
        
        self.panic_tree.heading('ID', text='รหัสข่าวลือ')
        self.panic_tree.heading('หัวข้อข่าว', text='หัวข้อข่าว')
        self.panic_tree.heading('แหล่งที่มา', text='แหล่งที่มา')
        self.panic_tree.heading('จำนวนรายงาน', text='จำนวนรายงาน')
        self.panic_tree.heading('คะแนน', text='คะแนนความน่าเชื่อถือ')
        
        self.panic_tree.column('ID', width=100)
        self.panic_tree.column('หัวข้อข่าว', width=300)
        self.panic_tree.column('แหล่งที่มา', width=120)
        self.panic_tree.column('จำนวนรายงาน', width=100)
        self.panic_tree.column('คะแนน', width=80)
        
        self.panic_tree.pack(fill='both', expand=True)
        
        # ส่วนที่ 2: ข่าวลือที่ได้รับการยืนยัน
        verified_frame = ttk.LabelFrame(self.frame, text="✓ ข่าวลือที่ได้รับการยืนยัน", 
                                       padding=10)
        verified_frame.pack(fill='both', expand=True, pady=10)
        
        # Treeview สำหรับ verified - เพิ่มคอลัมน์ "ผลการยืนยัน"
        verified_columns = ('ID', 'หัวข้อข่าว', 'สถานะ', 'ผลการยืนยัน', 'วันที่สร้าง')
        
        verified_tree_frame = ttk.Frame(verified_frame)
        verified_tree_frame.pack(fill='both', expand=True)
        
        verified_scrollbar = ttk.Scrollbar(verified_tree_frame)
        verified_scrollbar.pack(side='right', fill='y')
        
        self.verified_tree = ttk.Treeview(verified_tree_frame, columns=verified_columns,
                                         show='headings', yscrollcommand=verified_scrollbar.set,
                                         height=8)
        verified_scrollbar.config(command=self.verified_tree.yview)
        
        self.verified_tree.heading('ID', text='รหัสข่าวลือ')
        self.verified_tree.heading('หัวข้อข่าว', text='หัวข้อข่าว')
        self.verified_tree.heading('สถานะ', text='สถานะปัจจุบัน')
        self.verified_tree.heading('ผลการยืนยัน', text='ผลการยืนยัน')
        self.verified_tree.heading('วันที่สร้าง', text='วันที่สร้าง')
        
        self.verified_tree.column('ID', width=100)
        self.verified_tree.column('หัวข้อข่าว', width=280)
        self.verified_tree.column('สถานะ', width=100)
        self.verified_tree.column('ผลการยืนยัน', width=120)
        self.verified_tree.column('วันที่สร้าง', width=100)
        
        self.verified_tree.pack(fill='both', expand=True)
        
        # เพิ่ม tag สำหรับสีพื้นหลัง
        self.verified_tree.tag_configure('true', background='#ccffcc')  # เขียว - ข้อมูลจริง
        self.verified_tree.tag_configure('false', background='#ffcccc')  # แดง - ข้อมูลเท็จ
        
        # ปุ่มรีเฟรช
        btn_frame = ttk.Frame(self.frame)
        btn_frame.pack(pady=10)
        
        refresh_btn = ttk.Button(btn_frame, text="รีเฟรชข้อมูล", 
                                command=self.refresh_data)
        refresh_btn.pack()
        
        # โหลดข้อมูล
        self.refresh_data()
    
    def refresh_data(self):
        """รีเฟรชข้อมูลในตาราง"""
        # ลบข้อมูลเก่า
        for item in self.panic_tree.get_children():
            self.panic_tree.delete(item)
        
        for item in self.verified_tree.get_children():
            self.verified_tree.delete(item)
        
        # ดึงข้อมูลข่าวลือ panic
        panic_rumours = self.controller.get_panic_rumours()
        
        # คำนวณจำนวนรายงานสำหรับแต่ละข่าว
        for rumour in panic_rumours:
            detail = self.controller.get_rumour_detail(rumour['id'])
            self.panic_tree.insert('', 'end', values=(
                rumour['id'],
                rumour['title'],
                rumour['source'],
                detail['report_count'],
                rumour['credibility_score']
            ))
        
        # จัดสีพื้นหลัง
        self.panic_tree.tag_configure('panic', background='#ffcccc')
        
        # ดึงข้อมูลข่าวลือที่ verified
        verified_rumours = self.controller.get_verified_rumours()
        
        for rumour in verified_rumours:
            status_text = "🔴 PANIC" if rumour['status'] == 'panic' else "🟢 ปกติ"
            
            # กำหนดผลการยืนยัน
            verification_result = rumour.get('verification_result', 'ไม่ระบุ')
            
            # แสดงผลด้วยไอคอน
            if verification_result == 'จริง':
                result_display = "✅ ข้อมูลจริง"
                tag = 'true'
            elif verification_result == 'เท็จ':
                result_display = "❌ ข้อมูลเท็จ"
                tag = 'false'
            else:
                result_display = "⚠️ ไม่ระบุ"
                tag = ''
            
            self.verified_tree.insert('', 'end', values=(
                rumour['id'],
                rumour['title'],
                status_text,
                result_display,
                rumour['created_date']
            ), tags=(tag,))
        
        # อัพเดทจำนวนในหัวข้อ
        panic_count = len(panic_rumours)
        verified_count = len(verified_rumours)
        
        # หาก LabelFrame และอัพเดทข้อความ
        for widget in self.frame.winfo_children():
            if isinstance(widget, ttk.LabelFrame):
                if "PANIC" in widget.cget("text"):
                    widget.configure(text=f"🔴 ข่าวลือที่เข้าสู่สถานะ PANIC ({panic_count} ข่าว)")
                elif "ยืนยัน" in widget.cget("text"):
                    widget.configure(text=f"✓ ข่าวลือที่ได้รับการยืนยัน ({verified_count} ข่าว)")
    
    def destroy(self):
        """ทำลาย view"""
        if self.frame:
            self.frame.destroy()