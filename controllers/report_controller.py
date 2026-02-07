from models.report import Report
from models.rumour import Rumour
from datetime import datetime

class ReportController:
    """Controller สำหรับจัดการ Business Logic ของการรายงาน"""
    
    def __init__(self):
        self.report_model = Report()
        self.rumour_model = Rumour()
    
    def create_report(self, user_id, rumour_id, report_type):
        """สร้างรายงานใหม่"""
        # ตรวจสอบว่าข่าวลือถูก verified แล้วหรือไม่
        rumour = self.rumour_model.get_rumour_by_id(rumour_id)
        if not rumour:
            return False, "ไม่พบข่าวลือนี้ในระบบ"
        
        if rumour.get('verified', False):
            return False, "ข่าวลือนี้ได้รับการยืนยันแล้ว ไม่สามารถรายงานเพิ่มได้"
        
        # สร้างรายงาน
        report_data = {
            'user_id': user_id,
            'rumour_id': rumour_id,
            'report_date': datetime.now().strftime('%Y-%m-%d'),
            'report_type': report_type
        }
        
        success, message = self.report_model.add_report(report_data)
        
        if success:
            # ตรวจสอบว่าควรเปลี่ยนสถานะเป็น panic หรือไม่
            if message:  # message เป็น True ถ้าควรเปลี่ยนเป็น panic
                self.rumour_model.update_status(rumour_id, 'panic')
                return True, "รายงานสำเร็จ! ข่าวลือนี้เข้าสู่สถานะ PANIC"
            return True, "รายงานสำเร็จ"
        else:
            return False, message
    
    def get_reports_by_rumour(self, rumour_id):
        """ดึงรายงานทั้งหมดของข่าวลือหนึ่งข่าว"""
        return self.report_model.get_reports_by_rumour(rumour_id)
    
    def get_report_count(self, rumour_id):
        """ดึงจำนวนรายงานของข่าวลือหนึ่งข่าว"""
        return self.report_model.get_report_count(rumour_id)
    
    def get_report_statistics(self, rumour_id):
        """ดึงสถิติการรายงานแยกตามประเภท"""
        reports = self.get_reports_by_rumour(rumour_id)
        stats = {
            'บิดเบือน': 0,
            'ปลุกปั่น': 0,
            'ข้อมูลเท็จ': 0
        }
        
        for report in reports:
            report_type = report['report_type']
            if report_type in stats:
                stats[report_type] += 1
        
        return stats
