from models.user import User

class UserController:
    """Controller สำหรับจัดการ Business Logic ของผู้ใช้"""
    
    def __init__(self):
        self.user_model = User()
        self.current_user = None
    
    def login(self, user_id, password):
        """เข้าสู่ระบบ"""
        user = self.user_model.authenticate(user_id, password)
        if user:
            self.current_user = user
            return True, f"ยินดีต้อนรับ {user['name']}"
        return False, "รหัสผู้ใช้หรือรหัสผ่านไม่ถูกต้อง"
    
    def logout(self):
        """ออกจากระบบ"""
        self.current_user = None
    
    def get_current_user(self):
        """ดึงข้อมูลผู้ใช้ปัจจุบัน"""
        return self.current_user
    
    def is_logged_in(self):
        """ตรวจสอบว่าได้เข้าสู่ระบบแล้วหรือไม่"""
        return self.current_user is not None
    
    def is_verifier(self):
        """ตรวจสอบว่าผู้ใช้ปัจจุบันเป็น verifier หรือไม่"""
        if self.current_user:
            return self.current_user.get('role') == 'verifier'
        return False
    
    def get_all_users(self):
        """ดึงข้อมูลผู้ใช้ทั้งหมด"""
        return self.user_model.get_all_users()
    
    def create_user(self, user_id, name, role, password):
        """สร้างผู้ใช้ใหม่"""
        # ตรวจสอบว่า user_id ซ้ำหรือไม่
        if self.user_model.get_user_by_id(user_id):
            return False, "รหัสผู้ใช้นี้มีอยู่ในระบบแล้ว"
        
        user_data = {
            'id': user_id,
            'name': name,
            'role': role,
            'password': password
        }
        
        self.user_model.add_user(user_data)
        return True, "สร้างผู้ใช้สำเร็จ"
