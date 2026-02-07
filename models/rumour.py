import json
import os

class Rumour:
    """Model สำหรับจัดการข้อมูลข่าวลือ"""
    
    DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'rumours.json')
    
    def __init__(self):
        self.rumours = self.load_data()
    
    def load_data(self):
        """โหลดข้อมูลข่าวลือจากไฟล์ JSON"""
        try:
            with open(self.DATA_FILE, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            return []
    
    def save_data(self):
        """บันทึกข้อมูลข่าวลือลงไฟล์ JSON"""
        with open(self.DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(self.rumours, file, ensure_ascii=False, indent=2)
    
    def get_all_rumours(self):
        """ดึงข้อมูลข่าวลือทั้งหมด"""
        self.rumours = self.load_data()
        return self.rumours
    
    def get_rumour_by_id(self, rumour_id):
        """ดึงข้อมูลข่าวลือตาม ID"""
        # แปลง rumour_id เป็น string เพื่อเปรียบเทียบ
        rumour_id = str(rumour_id)
        self.rumours = self.load_data()
        for rumour in self.rumours:
            if str(rumour['id']) == rumour_id:
                return rumour
        return None
    
    def add_rumour(self, rumour_data):
        """เพิ่มข่าวลือใหม่"""
        self.rumours.append(rumour_data)
        self.save_data()
    
    def update_rumour(self, rumour_id, updated_data):
        """อัพเดทข้อมูลข่าวลือ"""
        rumour_id = str(rumour_id)
        for i, rumour in enumerate(self.rumours):
            if str(rumour['id']) == rumour_id:
                self.rumours[i].update(updated_data)
                self.save_data()
                return True
        return False
    
    def update_status(self, rumour_id, status):
        """อัพเดทสถานะข่าวลือ"""
        return self.update_rumour(rumour_id, {'status': status})
    
    def set_verified(self, rumour_id, verified=True):
        """ตั้งค่าสถานะการยืนยันข่าวลือ"""
        return self.update_rumour(rumour_id, {'verified': verified})
    
    def get_panic_rumours(self):
        """ดึงข่าวลือที่อยู่ในสถานะ panic"""
        self.rumours = self.load_data()
        return [r for r in self.rumours if r['status'] == 'panic']
    
    def get_verified_rumours(self):
        """ดึงข่าวลือที่ได้รับการยืนยันแล้ว"""
        self.rumours = self.load_data()
        return [r for r in self.rumours if r.get('verified', False)]
    def set_verification_result(self, rumour_id, result):
        """กำหนดผลการยืนยัน result: ผลการยืนยัน ('จริง' หรือ 'เท็จ')"""
        return self.update_rumour(rumour_id, {'verification_result': result})
    
