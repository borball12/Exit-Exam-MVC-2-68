import json
import os

class Report:
    """Model สำหรับจัดการข้อมูลการรายงานข่าวลือ"""
    
    DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'reports.json')
    PANIC_THRESHOLD = 5  # จำนวนรายงานที่ทำให้เข้าสู่สถานะ panic
    
    def __init__(self):
        self.reports = self.load_data()
    
    def load_data(self):
        """โหลดข้อมูลรายงานจากไฟล์ JSON"""
        try:
            with open(self.DATA_FILE, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            return []
    
    def save_data(self):
        """บันทึกข้อมูลรายงานลงไฟล์ JSON"""
        with open(self.DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(self.reports, file, ensure_ascii=False, indent=2)
    
    def get_all_reports(self):
        """ดึงข้อมูลรายงานทั้งหมด"""
        self.reports = self.load_data()
        return self.reports
    
    def get_reports_by_rumour(self, rumour_id):
        """ดึงรายงานทั้งหมดของข่าวลือหนึ่งข่าว"""
        rumour_id = str(rumour_id)
        self.reports = self.load_data()
        return [r for r in self.reports if str(r['rumour_id']) == rumour_id]
    
    def get_report_count(self, rumour_id):
        """นับจำนวนรายงานของข่าวลือหนึ่งข่าว"""
        self.reports = self.load_data()
        return len(self.get_reports_by_rumour(rumour_id))
    
    def has_user_reported(self, user_id, rumour_id):
        """ตรวจสอบว่าผู้ใช้เคยรายงานข่าวลือนี้แล้วหรือไม่"""
        user_id = str(user_id)
        rumour_id = str(rumour_id)
        for report in self.reports:
            if str(report['user_id']) == user_id and str(report['rumour_id']) == rumour_id:
                return True
        return False
    
    def add_report(self, report_data):
        """เพิ่มรายงานใหม่"""
        # ตรวจสอบว่าผู้ใช้เคยรายงานข่าวนี้แล้วหรือไม่
        if self.has_user_reported(report_data['user_id'], report_data['rumour_id']):
            return False, "คุณได้รายงานข่าวลือนี้ไปแล้ว"
        
        self.reports.append(report_data)
        self.save_data()
        
        # ตรวจสอบว่าควรเปลี่ยนสถานะเป็น panic หรือไม่
        report_count = self.get_report_count(report_data['rumour_id'])
        should_panic = report_count >= self.PANIC_THRESHOLD
        
        return True, should_panic
    
    def get_rumours_by_report_count(self):
        """จัดกลุ่มข่าวลือพร้อมจำนวนรายงาน เรียงจากมากไปน้อย"""
        rumour_counts = {}
        self.reports = self.load_data()
        for report in self.reports:
            rumour_id = str(report['rumour_id'])
            rumour_counts[rumour_id] = rumour_counts.get(rumour_id, 0) + 1
        
        # เรียงตามจำนวนรายงานจากมากไปน้อย
        sorted_rumours = sorted(rumour_counts.items(), key=lambda x: x[1], reverse=True)
        return sorted_rumours
