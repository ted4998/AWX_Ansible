# 🚀 راهنمای کامل پیکربندی AWX

## 📋 خلاصه
تمام پلی‌بوک‌های مورد نیاز شما ایجاد شده و در AWX آماده هستند. این راهنما مراحل پیکربندی AWX را توضیح می‌دهد.

## 🌐 دسترسی به AWX
```
URL: http://localhost
Username: tedadmin
Password: TedA@dmI!nNn
```

## 📁 پلی‌بوک‌های موجود
تمام پلی‌بوک‌ها در پروژه **Demo Project** قرار دارند:

### 🖥️ **نصب سیستم‌عامل:**
- `playbooks/os_installation/install_ubuntu.yml`
- `playbooks/os_installation/install_debian.yml`
- `playbooks/os_installation/install_centos.yml`
- `playbooks/os_installation/install_alma_linux.yml`
- `playbooks/os_installation/install_windows.yml`

### 🔒 **هاردنینگ امنیتی:**
- `playbooks/hardening_ubuntu/main.yml`
- `playbooks/hardening_ubuntu/enhanced_hardening.yml`

### 💾 **مدیریت دیسک:**
- `playbooks/disk_management/expand_lvm_ubuntu.yml`

### 🔧 **نگهداری سیستم:**
- `playbooks/maintenance/system_maintenance.yml`

### 🌐 **مدیریت شبکه:**
- `playbooks/mikrotik/get_system_info.yml`

### ✅ **تست و اعتبارسنجی:**
- `playbooks/testing/validate_playbooks.yml`

## 🛠️ مراحل پیکربندی AWX

### مرحله 1: ورود به AWX
1. مرورگر را باز کنید
2. به آدرس `http://localhost` بروید
3. با اطلاعات زیر وارد شوید:
   - **Username:** `tedadmin`
   - **Password:** `TedA@dmI!nNn`

### مرحله 2: بررسی پروژه
1. از منوی سمت چپ **Projects** را انتخاب کنید
2. پروژه **Demo Project** را پیدا کنید
3. روی آن کلیک کنید
4. در بخش **Playbooks** باید تمام پلی‌بوک‌های بالا را ببینید

### مرحله 3: ایجاد Job Templates

#### مثال: ایجاد Job Template برای نصب Ubuntu

1. از منوی سمت چپ **Templates** را انتخاب کنید
2. روی **Add** → **Add job template** کلیک کنید
3. اطلاعات زیر را وارد کنید:

```
Name: Install Ubuntu Server
Job Type: Run
Inventory: Demo Inventory
Project: Demo Project
Playbook: playbooks/os_installation/install_ubuntu.yml
Credentials: Demo Credential
Become Enabled: ✓ (تیک بزنید)
```

4. روی **Save** کلیک کنید

#### سایر Job Templates:

**نصب سیستم‌عامل:**
- `Install Debian Server` → `playbooks/os_installation/install_debian.yml`
- `Install CentOS Server` → `playbooks/os_installation/install_centos.yml`
- `Install Alma Linux Server` → `playbooks/os_installation/install_alma_linux.yml`
- `Configure Windows Server` → `playbooks/os_installation/install_windows.yml`

**هاردنینگ:**
- `Harden Ubuntu Server` → `playbooks/hardening_ubuntu/main.yml`
- `Enhanced Ubuntu Hardening` → `playbooks/hardening_ubuntu/enhanced_hardening.yml`

**مدیریت دیسک:**
- `Expand LVM Disk Ubuntu` → `playbooks/disk_management/expand_lvm_ubuntu.yml`

**نگهداری:**
- `System Maintenance` → `playbooks/maintenance/system_maintenance.yml`

**شبکه:**
- `MikroTik - Get System Info` → `playbooks/mikrotik/get_system_info.yml`

**تست:**
- `Validate Playbooks` → `playbooks/testing/validate_playbooks.yml`

### مرحله 4: تنظیم Credentials

1. از منوی سمت چپ **Credentials** را انتخاب کنید
2. روی **Demo Credential** کلیک کنید
3. **Edit** را کلیک کنید
4. SSH key واقعی را اضافه کنید
5. **Save** را کلیک کنید

### مرحله 5: اضافه کردن Hosts

1. از منوی سمت چپ **Inventories** را انتخاب کنید
2. روی **Demo Inventory** کلیک کنید
3. روی **Hosts** کلیک کنید
4. **Add** → **Add new host** را کلیک کنید
5. اطلاعات سرور را وارد کنید:
   ```
   Name: ubuntu-server-01
   Description: Ubuntu Server 22.04
   Variables:
     ansible_host: 192.168.1.10
     ansible_user: admin
     ansible_ssh_private_key_file: /path/to/your/key
   ```

### مرحله 6: تست Job Templates

1. به **Templates** برگردید
2. روی یکی از job templates کلیک کنید
3. روی **Launch** کلیک کنید
4. نتیجه را بررسی کنید

## 🔧 تنظیمات پیشرفته

### متغیرهای مهم:
```yaml
# در Inventory Variables
timezone: "Asia/Tehran"
locale: "en_US.UTF-8"
admin_user: "admin"
admin_password: "YourSecurePassword"

# برای Windows
ansible_connection: winrm
ansible_winrm_server_cert_validation: ignore
ansible_winrm_transport: basic
```

### تنظیمات امنیتی:
- تمام پلی‌بوک‌ها شامل هاردنینگ امنیتی هستند
- SSH key authentication فعال است
- فایروال پیکربندی شده است
- Audit logging فعال است

## 📊 نظارت و گزارش‌دهی

### لاگ‌ها:
- تمام job ها در AWX لاگ می‌شوند
- می‌توانید stdout و stderr را مشاهده کنید
- گزارش‌های تفصیلی در دسترس است

### نگهداری:
- پلی‌بوک `System Maintenance` برای نگهداری خودکار
- پلی‌بوک `Validate Playbooks` برای اعتبارسنجی

## 🚨 عیب‌یابی

### مشکلات رایج:

**1. پلی‌بوک پیدا نمی‌شود:**
- پروژه را sync کنید
- مسیر پلی‌بوک را بررسی کنید

**2. اتصال SSH مشکل دارد:**
- SSH key را بررسی کنید
- Credentials را تنظیم کنید

**3. Permission denied:**
- Become Enabled را فعال کنید
- Sudo permissions را بررسی کنید

## 📞 پشتیبانی

اگر مشکلی داشتید:
1. لاگ‌های AWX را بررسی کنید
2. پلی‌بوک `Validate Playbooks` را اجرا کنید
3. تنظیمات را دوباره بررسی کنید

---

## 🎉 نتیجه
با پیروی از این راهنما، تمام پلی‌بوک‌های مورد نیاز شما در AWX آماده استفاده خواهند بود! 