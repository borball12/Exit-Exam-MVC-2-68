from unittest import result
from models.rumour import Rumour
from models.report import Report
from datetime import datetime

class RumourController:
    """Controller สำหรับจัดการ Business Logic ของข่าวลือ"""
    
    def __init__(self):
        self.rumour_model = Rumour()
        self.report_model = Report()
    
    def get_all_rumours_sorted(self):
        """ดึงข่าวลือทั้งหมดและเรียงตามจำนวนรายงาน"""
        rumours = self.rumour_model.get_all_rumours()
        report_counts = self.report_model.get_rumours_by_report_count()
        
        # สร้าง dictionary สำหรับการค้นหาจำนวนรายงานเร็วขึ้น
        count_dict = {str(rumour_id): count for rumour_id, count in report_counts}
        
        # เพิ่มจำนวนรายงานเข้าไปในข้อมูลข่าวลือ
        for rumour in rumours:
            rumour['report_count'] = count_dict.get(str(rumour['id']), 0)
        
        # เรียงลำดับตามจำนวนรายงาน (มากไปน้อย)
        rumours_sorted = sorted(rumours, key=lambda x: x['report_count'], reverse=True)
        
        return rumours_sorted
    
    def get_rumour_detail(self, rumour_id):
        """ดึงรายละเอียดของข่าวลือพร้อมข้อมูลเพิ่มเติม"""
        rumour = self.rumour_model.get_rumour_by_id(rumour_id)
        if rumour:
            # เพิ่มจำนวนรายงานและรายการรายงาน
            rumour['report_count'] = self.report_model.get_report_count(rumour_id)
            rumour['reports'] = self.report_model.get_reports_by_rumour(rumour_id)
        return rumour
    
    def create_rumour(self, title, source, credibility_score):
        """สร้างข่าวลือใหม่"""
        # สร้าง ID ใหม่ (8 หลัก ไม่ขึ้นต้นด้วย 0)
        all_rumours = self.rumour_model.get_all_rumours()
        if all_rumours:
            last_id = max([int(r['id']) for r in all_rumours])
            new_id = str(last_id + 1)
        else:
            new_id = "10000001"
        
        rumour_data = {
            'id': new_id,
            'title': title,
            'source': source,
            'created_date': datetime.now().strftime('%Y-%m-%d'),
            'credibility_score': credibility_score,
            'status': 'normal',
            'verified': False
        }
        
        self.rumour_model.add_rumour(rumour_data)
        return new_id
    
    def verify_rumour(self, rumour_id):
        """ยืนยันข่าวลือ (สำหรับ verifier เท่านั้น)"""
        return self.rumour_model.set_verified(rumour_id, True)
    
    def get_panic_rumours(self):
        """ดึงข่าวลือที่อยู่ในสถานะ panic"""
        return self.rumour_model.get_panic_rumours()
    
    def get_verified_rumours(self):
        """ดึงข่าวลือที่ได้รับการยืนยันแล้ว"""
        return self.rumour_model.get_verified_rumours()
    
    def update_rumour_status_if_needed(self, rumour_id):
        """อัพเดทสถานะข่าวลือเป็น panic หากมีรายงานเกินเกณฑ์"""
        report_count = self.report_model.get_report_count(rumour_id)
        if report_count >= self.report_model.PANIC_THRESHOLD:
            self.rumour_model.update_status(rumour_id, 'panic')
            return True
        return False
    def set_verification_result(self, rumour_id, result):
        """กำหนดผลการยืนยัน (จริง/เท็จ)"""
        print("controller set_verification_result called")
        return self.rumour_model.set_verification_result(rumour_id, result)