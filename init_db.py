from app import app, db
from models import User, ShiftConfig
from datetime import time
import os

try:
    with app.app_context():
        db_path = 'database.db'
        if os.path.exists(db_path):
            os.remove(db_path)
            print("Đã xóa database cũ")

        db.create_all()
        print("Đã tạo database mới")

        if not User.query.filter_by(username='admin').first():
            admin = User(
                username='admin',
                role='admin',
                full_name='Administrator',
                is_active=True
            )
            admin.set_password('admin123')
            db.session.add(admin)

        for i in range(1, 20):
            username = f'employee{i}'
            if not User.query.filter_by(username=username).first():
                employee = User(
                    username=username,
                    role='employee',
                    full_name=f'Nhân Viên {i}',
                    is_active=True
                )
                employee.set_password('123')
                db.session.add(employee)

        if not ShiftConfig.query.first():
            default_config = ShiftConfig(
                morning_start=time(7, 30),
                morning_end=time(11, 30),
                afternoon_min=time(14, 0),
                afternoon_max=time(19, 30),
                afternoon_hours=4
            )
            db.session.add(default_config)

        db.session.commit()
        print("Tạo tài khoản và thiết lập ca làm thành công:")
        print("- Admin: username='admin', password='admin123'")
        print("- 20 nhân viên: username='employee1' đến 'employee20', password='pass123'")
        print("- Thiết lập ca làm mặc định: Sáng 7:30-11:30, Chiều min 4h từ 14:00-19:30")

except Exception as e:
    print(f"Lỗi khi khởi tạo database: {str(e)}")