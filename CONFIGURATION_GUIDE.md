# راهنمای پیکربندی AWX برای پروژه Ansible

سلام!
این فایل به شما کمک می‌کند تا AWX را برای مدیریت زیرساخت خود از طریق پلی‌بوک‌های ایجاد شده، پیکربندی کنید. لطفاً مراحل را به ترتیب دنبال کرده و مقادیری که داخل `[...]` قرار دارند را با اطلاعات واقعی خود جایگزین کنید.

---

### مرحله ۱: راه‌اندازی مخزن Git

۱.  یک **مخزن خصوصی (Private Repository)** جدید در GitHub یا GitLab ایجاد کنید.
۲.  تمام محتویات پوشه `ansible` که برایتان ایجاد کرده‌ام را به این مخزن `push` کنید.
۳.  آدرس URL مخزن خود را یادداشت کنید.
    *   **مقدار مورد نیاز:** `[YOUR_GIT_REPOSITORY_URL]` (مثلاً: `git@github.com:your-user/awx-playbooks.git`)

---

### مرحله ۲: ایجاد کلید SSH برای دسترسی به مخزن Git

۱.  یک جفت کلید SSH جدید برای استفاده AWX ایجاد کنید:
    ```bash
    ssh-keygen -t rsa -b 4096 -f ~/.ssh/awx_git_key -N ""
    ```
    این دستور دو فایل `awx_git_key` (کلید خصوصی) و `awx_git_key.pub` (کلید عمومی) را ایجاد می‌کند.

۲.  محتویات **کلید عمومی** (`awx_git_key.pub`) را کپی کرده و در بخش **Deploy Keys** مخزن گیت خود با دسترسی خواندن (Read-only) اضافه کنید.

۳.  محتویات **کلید خصوصی** (`awx_git_key`) را برای مرحله بعد نگه دارید.
    *   **مقدار مورد نیاز:** `[YOUR_GIT_PRIVATE_SSH_KEY]`

---

### مرحله ۳: پیکربندی کامل AWX

وارد محیط وب AWX خود شوید و مراحل زیر را انجام دهید:

#### بخش ۱: ایجاد Credential برای Git

۱.  به بخش `Credentials` رفته و روی `Add` کلیک کنید.
۲.  فرم را با اطلاعات زیر پر کنید:
    *   **Name:** `Git Repository SSH Key`
    *   **Credential Type:** `Source Control`
    *   **SCM Private Key:** محتویات کلید خصوصی `[YOUR_GIT_PRIVATE_SSH_KEY]` را اینجا وارد کنید.
۳.  ذخیره کنید.

#### بخش ۲: ایجاد Project

۱.  به بخش `Projects` رفته و روی `Add` کلیک کنید.
۲.  فرم را پر کنید:
    *   **Name:** `Ansible Core Infrastructure`
    *   **Organization:** `Default` (یا سازمان مورد نظر خود)
    *   **Source Control Credential:** `Git Repository SSH Key` را که در مرحله قبل ساختید، انتخاب کنید.
    *   **Source Control URL:** آدرس `[YOUR_GIT_REPOSITORY_URL]` را وارد کنید.
    *   **Playbook Directory:** مقدار `ansible` را وارد کنید.
۳.  ذخیره کرده و صبر کنید تا پروژه برای اولین بار با موفقیت `Sync` شود. با این کار، AWX پلی‌بوک‌ها و کالکشن‌های مورد نیاز را دانلود می‌کند.

#### بخش ۳: ایجاد Credentials برای دسترسی به سرورها

شما به دو Credential مجزا برای سرورهای لینوکس و میکروتیک نیاز دارید.

*   **برای سرورهای لینوکس (SSH Key):**
    ۱.  در بخش `Credentials` یک مورد جدید ایجاد کنید.
    ۲.  **Name:** `Linux Servers - SSH`
    ۳.  **Credential Type:** `Machine`
    ۴.  **Username:** `[YOUR_LINUX_SSH_USER]` (کاربری که با آن به سرورهای لینوکسی متصل می‌شوید، مثلا `root` یا `ansible`)
    ۵.  **Private Key:** کلید خصوصی SSH که برای دسترسی به سرورهای لینوکسی استفاده می‌کنید را وارد کنید. `[YOUR_LINUX_SERVER_PRIVATE_KEY]`

*   **برای روترهای میکروتیک (Username/Password):**
    ۱.  در بخش `Credentials` یک مورد جدید ایجاد کنید.
    ۲.  **Name:** `MikroTik Routers - Credentials`
    ۳.  **Credential Type:** `Machine`
    ۴.  **Username:** `[YOUR_MIKROTIK_USER]` (مثلاً `admin`)
    ۵.  **Password:** `[YOUR_MIKROTIK_PASSWORD]`

#### بخش ۴: ایجاد Inventories (موجودی‌ها)

*   **موجودی برای سرورهای لینوکس:**
    ۱.  به بخش `Inventories` رفته، `Add` و سپس `Add inventory` را بزنید.
    ۲.  **Name:** `Linux Servers`
    ۳.  وارد تب `Hosts` شوید و با کلیک روی `Add`، آدرس IP یا دامنه‌ی سرورهای لینوکسی خود را اضافه کنید. `[LIST_OF_LINUX_SERVER_IPs]`

*   **موجودی برای روترهای میکروتیک:**
    ۱.  یک Inventory جدید به نام `MikroTik Routers` ایجاد کنید.
    ۲.  وارد تب `Hosts` شوید و آدرس IP روترهای میکروتیک خود را اضافه کنید. `[LIST_OF_MIKROTIK_ROUTER_IPs]`

---

### مرحله ۴: ایجاد Job Templates (قالب‌های اجرا)

حالا می‌توانید برای هر پلی‌بوک یک Job Template بسازید. به عنوان مثال:

*   **برای پلی‌بوک "نصب پکیج‌های پایه":**
    *   **Name:** `Linux - Install Base Packages`
    *   **Job Type:** `Run`
    *   **Inventory:** `Linux Servers`
    *   **Project:** `Ansible Core Infrastructure`
    *   **Playbook:** `playbooks/linux/install_base_packages.yml`
    *   **Credentials:** `Linux Servers - SSH` را انتخاب کنید.
    *   گزینه `Privilege Escalation` را فعال کنید تا پلی‌بوک با دسترسی `sudo` اجرا شود.

*   **برای پلی‌بوک "دریافت اطلاعات میکروتیک":**
    *   **Name:** `MikroTik - Get System Info`
    *   **Inventory:** `MikroTik Routers`
    *   **Project:** `Ansible Core Infrastructure`
    *   **Playbook:** `playbooks/mikrotik/get_system_info.yml`
    *   **Credentials:** `MikroTik Routers - Credentials` را انتخاب کنید.

**اکنون همه چیز آماده است!** می‌توانید با اجرای Job Templateها از طریق AWX، زیرساخت خود را مدیریت کنید.
