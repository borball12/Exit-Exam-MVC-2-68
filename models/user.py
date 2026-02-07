import json
import os

class User:
    """Model สำหรับจัดการข้อมูลผู้ใช้งาน"""
    
    DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'users.json')
    
    def __init__(self):
        self.users = self.load_data()
    
    def load_data(self):
        """โหลดข้อมูลผู้ใช้จากไฟล์ JSON"""
        try:
            with open(self.DATA_FILE, 'r', encoding='utf-8') as file:
                return json.load(file)
        except FileNotFoundError:
            return []
    
    def save_data(self):
        """บันทึกข้อมูลผู้ใช้ลงไฟล์ JSON"""
        with open(self.DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(self.users, file, ensure_ascii=False, indent=2)
    
    def get_all_users(self):
        """ดึงข้อมูลผู้ใช้ทั้งหมด"""
        self.users = self.load_data()
        return self.users
    
    def get_user_by_id(self, user_id):
        """ดึงข้อมูลผู้ใช้ตาม ID"""
        self.users = self.load_data()
        for user in self.users:
            if user['id'] == user_id:
                return user
        return None
    
    def add_user(self, user_data):
        """เพิ่มผู้ใช้ใหม่"""
        self.users.append(user_data)
        self.save_data()
    
    def authenticate(self, user_id, password):
        """ตรวจสอบการเข้าสู่ระบบ"""
        user = self.get_user_by_id(user_id)
        if user and user.get('password') == password:
            return user
        return None
    
    def is_verifier(self, user_id):
        """ตรวจสอบว่าผู้ใช้เป็น verifier หรือไม่"""
        user = self.get_user_by_id(user_id)
        return user and user.get('role') == 'verifier'
