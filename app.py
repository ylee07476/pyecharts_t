from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import random
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# 模拟用户数据
users = {
    'admin': 'password123',
    'teacher': 'teacher123'
}

# 模拟学生数据
students = []
for i in range(1, 26):
    students.append({
        'id': i,
        'name': f'学生{i}',
        'heart_rate': random.randint(60, 100),
        'status': '正常' if random.random() > 0.1 else '异常',
        'last_update': datetime.now().strftime('%H:%M:%S')
    })

# 模拟班级数据
classes = [
    {'id': 1, 'name': '计算机科学1班', 'teacher': '张老师', 'student_count': 25},
    {'id': 2, 'name': '计算机科学2班', 'teacher': '李老师', 'student_count': 23},
    {'id': 3, 'name': '软件工程1班', 'teacher': '王老师', 'student_count': 28}
]

# 模拟设备数据
devices = [
    {
        'id': 1,
        'name': '心率监测手环-001',
        'type': '手环',
        'mac_address': 'AA:BB:CC:DD:EE:01',
        'status': '在线',
        'battery': 85,
        'student': '学生1',
        'last_active': '2024-01-15 14:30:25'
    },
    {
        'id': 2,
        'name': '心率监测手环-002',
        'type': '手环',
        'mac_address': 'AA:BB:CC:DD:EE:02',
        'status': '在线',
        'battery': 72,
        'student': '学生2',
        'last_active': '2024-01-15 14:29:18'
    },
    {
        'id': 3,
        'name': '心率监测手环-003',
        'type': '手环',
        'mac_address': 'AA:BB:CC:DD:EE:03',
        'status': '离线',
        'battery': 15,
        'student': '学生3',
        'last_active': '2024-01-15 10:15:42'
    },
    {
        'id': 4,
        'name': '心率监测手环-004',
        'type': '手环',
        'mac_address': 'AA:BB:CC:DD:EE:04',
        'status': '在线',
        'battery': 95,
        'student': '学生4',
        'last_active': '2024-01-15 14:31:05'
    },
    {
        'id': 5,
        'name': '基站-001',
        'type': '基站',
        'mac_address': 'AA:BB:CC:DD:EE:10',
        'status': '在线',
        'battery': 100,
        'student': 'N/A',
        'last_active': '2024-01-15 14:25:33'
    }
]

@app.route('/')
def index():
    return render_template('index.html', students=students)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('admin_dashboard'))
        else:
            return render_template('admin/login.html', error='用户名或密码错误')
    
    return render_template('admin/login.html')

@app.route('/admin')
def admin_dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    return render_template('admin/dashboard.html', students=students)

@app.route('/admin/class_management')
def class_management():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    return render_template('admin/class_management.html', classes=classes)

@app.route('/admin/device_management')
def device_management():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('admin/device_management.html', devices=devices)


@app.route('/admin/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('index'))

@app.route('/api/heart_rate')
def get_heart_rate():
    # 更新学生心率数据
    for student in students:
        student['heart_rate'] = random.randint(60, 100)
        student['status'] = '正常' if student['heart_rate'] < 90 else '注意' if student['heart_rate'] < 100 else '异常'
        student['last_update'] = datetime.now().strftime('%H:%M:%S')
    
    return jsonify(students)

@app.route('/api/devices')
def get_devices():
    # 模拟设备状态更新
    for device in devices:
        if device['status'] == '在线':
            # 随机改变设备状态
            if random.random() < 0.1:  # 10%的几率离线
                device['status'] = '离线'
            # 更新电量
            device['battery'] = max(0, device['battery'] - random.randint(0, 5))
            if device['battery'] < 10:
                device['status'] = '低电量'
        else:
            # 离线设备有30%几率重新上线
            if random.random() < 0.3:
                device['status'] = '在线'
                device['battery'] = random.randint(20, 100)
        
        # 更新最后活动时间
        if device['status'] == '在线':
            device['last_active'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    return jsonify(devices)

if __name__ == '__main__':
    app.run(debug=True)