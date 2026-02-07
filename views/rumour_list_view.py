import tkinter as tk
from tkinter import ttk, messagebox

class RumourListView:
    """View สำหรับแสดงรายการข่าวลือทั้งหมด"""
    
    def __init__(self, parent, controller, on_detail_click):
        self.parent = parent
        self.controller = controller
        self.on_detail_click = on_detail_click
        self.frame = None
        
    def create_view(self):
        """สร้างหน้าจอรายการข่าวลือ"""
        # ล้างหน้าจอเดิม
        if self.frame:
            self.frame.destroy()
        
        self.frame = ttk.Frame(self.parent)
        self.frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # หัวข้อ
        title_label = ttk.Label(self.frame, text="📋 รายการข่าวลือทั้งหมด", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # คำอธิบาย
        desc_label = ttk.Label(self.frame, text="เรียงลำดับตามจำนวนรายงาน (มาก → น้อย)", 
                              font=('Arial', 10))
        desc_label.pack(pady=5)
        
        # สร้าง Treeview
        columns = ('ID', 'หัวข้อข่าว', 'แหล่งที่มา', 'วันที่', 'คะแนน', 'สถานะ', 'จำนวนรายงาน')
        
        tree_frame = ttk.Frame(self.frame)
        tree_frame.pack(fill='both', expand=True, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings', 
                                yscrollcommand=scrollbar.set, height=15)
        scrollbar.config(command=self.tree.yview)
        
        # กำหนดหัวตาราง
        self.tree.heading('ID', text='รหัสข่าวลือ')
        self.tree.heading('หัวข้อข่าว', text='หัวข้อข่าว')
        self.tree.heading('แหล่งที่มา', text='แหล่งที่มา')
        self.tree.heading('วันที่', text='วันที่สร้าง')
        self.tree.heading('คะแนน', text='คะแนนความน่าเชื่อถือ')
        self.tree.heading('สถานะ', text='สถานะ')
        self.tree.heading('จำนวนรายงาน', text='จำนวนรายงาน')
        
        # กำหนดความกว้างคอลัมน์
        self.tree.column('ID', width=100)
        self.tree.column('หัวข้อข่าว', width=300)
        self.tree.column('แหล่งที่มา', width=120)
        self.tree.column('วันที่', width=100)
        self.tree.column('คะแนน', width=80)
        self.tree.column('สถานะ', width=80)
        self.tree.column('จำนวนรายงาน', width=100)
        
        self.tree.pack(fill='both', expand=True)
        
        # ปุ่มดูรายละเอียด
        btn_frame = ttk.Frame(self.frame)
        btn_frame.pack(pady=10)
        
        detail_btn = ttk.Button(btn_frame, text="ดูรายละเอียด", 
                               command=self.show_detail)
        detail_btn.pack(side='left', padx=5)
        
        refresh_btn = ttk.Button(btn_frame, text="รีเฟรช", 
                                command=self.refresh_data)
        refresh_btn.pack(side='left', padx=5)
        
        # โหลดข้อมูล
        self.refresh_data()
        
        # Bind events สำหรับเปิดรายละเอียด
        self.tree.bind('<Double-1>', lambda e: self.show_detail())  # Double-click
        self.tree.bind('<Return>', lambda e: self.show_detail())     # กด Enter
        
        # เพิ่มคำแนะนำ
        hint_label = ttk.Label(self.frame, 
                              text="💡 ทิป: Double-click ที่แถว หรือเลือกแถวแล้วกดปุ่ม 'ดูรายละเอียด'", 
                              font=('Arial', 9), foreground='gray')
        hint_label.pack(pady=5)
    
    def refresh_data(self):
        """รีเฟรชข้อมูลในตาราง"""
        # ลบข้อมูลเก่า
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # ดึงข้อมูลใหม่
        rumours = self.controller.get_all_rumours_sorted()
        
        # แสดงข้อมูล
        for rumour in rumours:
            status_text = "🔴 PANIC" if rumour['status'] == 'panic' else "🟢 ปกติ"
            
            self.tree.insert('', 'end', values=(
                rumour['id'],
                rumour['title'],
                rumour['source'],
                rumour['created_date'],
                rumour['credibility_score'],
                status_text,
                rumour['report_count']
            ), tags=(rumour['status'],))
        
        # จัดสีแถว
        self.tree.tag_configure('panic', background='#ffcccc')
        self.tree.tag_configure('normal', background='#ccffcc')
    
    def show_detail(self):
        """แสดงรายละเอียดข่าวลือที่เลือก"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("คำเตือน", "กรุณาเลือกข่าวลือที่ต้องการดูรายละเอียด")
            return
        
        item = self.tree.item(selection[0])
        rumour_id = item['values'][0]
        
        # เรียก callback
        if self.on_detail_click:
            self.on_detail_click(rumour_id)
    
    def destroy(self):
        """ทำลาย view"""
        if self.frame:
            self.frame.destroy()
