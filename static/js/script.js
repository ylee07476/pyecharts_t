function updateHeartRates() {
    fetch('/api/heart_rate')
        .then(response => response.json())
        .then(data => {
            const grid = document.querySelector('.heart-rate-grid');
            if (grid) {
                grid.innerHTML = '';
                
                data.forEach(student => {
                    const card = document.createElement('div');
                    card.className = `student-card ${student.status}`;
                    
                    card.innerHTML = `
                        <div class="student-name">${student.name}</div>
                        <div class="heart-rate">${student.heart_rate}</div>
                        <div class="bpm">BPM</div>
                        <div class="status ${student.status}">${student.status}</div>
                        <div class="update-time">更新: ${student.last_update}</div>
                    `;
                    
                    grid.appendChild(card);
                });
            }
        })
        .catch(error => console.error('Error updating heart rates:', error));
}

// 仪表板数据更新
function updateDashboard() {
    fetch('/api/heart_rate')
        .then(response => response.json())
        .then(data => {
            // 更新最后更新时间
            const updateTimeElement = document.getElementById('update-time');
            if (updateTimeElement) {
                updateTimeElement.textContent = new Date().toLocaleTimeString();
            }
            
            // 更新迷你心率网格
            const miniGrid = document.querySelector('.mini-heart-grid');
            if (miniGrid) {
                miniGrid.innerHTML = '';
                
                data.slice(0, 10).forEach(student => {
                    const card = document.createElement('div');
                    card.className = `mini-student-card ${student.status}`;
                    
                    card.innerHTML = `
                        <div class="mini-name">${student.name}</div>
                        <div class="mini-heart-rate">${student.heart_rate}</div>
                        <div class="mini-status ${student.status}">${student.status}</div>
                    `;
                    
                    miniGrid.appendChild(card);
                });
            }
        })
        .catch(error => console.error('Error updating dashboard:', error));
}

// 如果是仪表板页面，每10秒更新一次数据
if (document.querySelector('.dashboard')) {
    setInterval(updateDashboard, 5000);
}

if (document.querySelector('.heart-rate-grid')) {
    setInterval(updateHeartRates, 5000);
}

document.addEventListener('DOMContentLoaded', function() {
    // 可以添加其他交互功能
});

// 设备管理功能
function addDevice() {
    document.getElementById('addDeviceModal').style.display = 'block';
}

function closeModal() {
    document.getElementById('addDeviceModal').style.display = 'none';
    document.getElementById('deviceForm').reset();
}

function saveDevice() {
    const form = document.getElementById('deviceForm');
    const formData = new FormData(form);
    
    // 这里可以添加保存设备的AJAX请求
    alert('设备添加功能待实现');
    closeModal();
}

function editDevice(deviceId) {
    alert(`编辑设备 ${deviceId} - 功能待实现`);
}

function deleteDevice(deviceId) {
    if (confirm('确定要删除这个设备吗？')) {
        alert(`删除设备 ${deviceId} - 功能待实现`);
    }
}

function batchCheck() {
    alert('批量检查设备 - 功能待实现');
}

function exportDevices() {
    alert('导出设备列表 - 功能待实现');
}

function batchReboot() {
    if (confirm('确定要批量重启选中的设备吗？')) {
        alert('批量重启设备 - 功能待实现');
    }
}

// 设备数据自动更新
function updateDevices() {
    fetch('/api/devices')
        .then(response => response.json())
        .then(data => {
            // 这里可以添加设备列表的实时更新逻辑
            console.log('设备数据已更新', data);
        })
        .catch(error => console.error('Error updating devices:', error));
}

// 如果是设备管理页面，每30秒更新一次设备状态
if (document.querySelector('.device-management')) {
    setInterval(updateDevices, 30000);
}

// 点击模态框外部关闭
window.onclick = function(event) {
    const modal = document.getElementById('addDeviceModal');
    if (event.target === modal) {
        closeModal();
    }
}

// 初始化电池指示器
function initializeBatteryIndicators() {
    document.querySelectorAll('.battery-level').forEach(indicator => {
        const batteryLevel = indicator.getAttribute('data-battery');
        indicator.style.width = batteryLevel + '%';
        
        // 根据电量设置颜色
        if (batteryLevel > 50) {
            indicator.style.background = '#2ecc71'; // 绿色
        } else if (batteryLevel > 20) {
            indicator.style.background = '#f39c12'; // 橙色
        } else {
            indicator.style.background = '#e74c3c'; // 红色
        }
    });
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', function() {
    initializeBatteryIndicators();
});