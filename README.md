# AWX Ansible Playbooks Collection

This collection contains comprehensive Ansible playbooks for system administration, security hardening, and infrastructure management through AWX/Ansible Tower.

## 📋 Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Playbook Categories](#playbook-categories)
- [Usage](#usage)
- [Security Considerations](#security-considerations)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## 🎯 Overview

This collection provides automated solutions for:
- **Operating System Installation** (Ubuntu, Debian, CentOS, Alma Linux, Windows)
- **Security Hardening** (Comprehensive security configurations)
- **Disk Management** (LVM expansion, disk monitoring)
- **System Maintenance** (Regular maintenance tasks)
- **Network Device Management** (MikroTik routers)

## 🔧 Prerequisites

### System Requirements
- AWX/Ansible Tower installed and configured
- Target systems accessible via SSH (Linux) or WinRM (Windows)
- Appropriate credentials configured in AWX

### Required Credentials
- **Linux Servers - SSH**: SSH key-based authentication
- **Windows Servers - WinRM**: Windows credentials with administrative privileges
- **MikroTik Routers - Credentials**: Router admin credentials

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd awx/ansible
   ```

2. **Configure AWX**:
   ```bash
   ansible-playbook configure_awx.yml
   ```

3. **Set up credentials in AWX UI**:
   - Navigate to Credentials in AWX
   - Update the placeholder credentials with actual values
   - Ensure SSH keys are properly configured

## 📁 Playbook Categories

### 🖥️ Operating System Installation

#### Ubuntu Server Installation
- **File**: `playbooks/os_installation/install_ubuntu.yml`
- **Purpose**: Automated Ubuntu server installation and configuration
- **Features**:
  - Base system configuration
  - Security packages installation
  - User management
  - Firewall configuration
  - Automatic security updates

#### Debian Server Installation
- **File**: `playbooks/os_installation/install_debian.yml`
- **Purpose**: Automated Debian server installation and configuration
- **Features**: Similar to Ubuntu with Debian-specific optimizations

#### CentOS Server Installation
- **File**: `playbooks/os_installation/install_centos.yml`
- **Purpose**: Automated CentOS server installation and configuration
- **Features**:
  - EPEL repository configuration
  - SELinux configuration
  - Firewalld setup
  - DNF automatic updates

#### Alma Linux Server Installation
- **File**: `playbooks/os_installation/install_alma_linux.yml`
- **Purpose**: Automated Alma Linux server installation and configuration
- **Features**:
  - Cockpit web management interface
  - Enhanced security features
  - SELinux and firewalld configuration

#### Windows Server Configuration
- **File**: `playbooks/os_installation/install_windows.yml`
- **Purpose**: Windows server configuration and hardening
- **Features**:
  - Windows features installation
  - Security policy configuration
  - Windows Defender setup
  - Automatic updates configuration

### 🔒 Security Hardening

#### Enhanced Ubuntu Hardening
- **File**: `playbooks/hardening_ubuntu/enhanced_hardening.yml`
- **Purpose**: Comprehensive Ubuntu server security hardening
- **Features**:
  - Advanced SSH security configuration
  - AppArmor profiles
  - Audit logging
  - Password policies
  - Kernel hardening
  - Fail2ban configuration
  - AIDE file integrity monitoring

#### Basic Ubuntu Hardening
- **File**: `playbooks/hardening_ubuntu/main.yml`
- **Purpose**: Standard Ubuntu security hardening
- **Features**:
  - Basic security configurations
  - Firewall setup
  - SSH hardening
  - System service security

### 💾 Disk Management

#### LVM Disk Expansion (Ubuntu)
- **File**: `playbooks/disk_management/expand_lvm_ubuntu.yml`
- **Purpose**: Automated LVM disk space expansion
- **Features**:
  - Safe disk expansion procedures
  - Backup creation
  - Filesystem resizing
  - Verification and reporting

### 🔧 System Maintenance

#### Comprehensive System Maintenance
- **File**: `playbooks/maintenance/system_maintenance.yml`
- **Purpose**: Regular system maintenance and health checks
- **Features**:
  - System health monitoring
  - Package updates
  - Log cleanup
  - Performance analysis
  - Security monitoring
  - Detailed reporting

### 🌐 Network Device Management

#### MikroTik Router Management
- **File**: `playbooks/mikrotik/get_system_info.yml`
- **Purpose**: MikroTik router information gathering
- **Features**:
  - System information collection
  - Configuration backup
  - Status monitoring

## 📖 Usage

### Running Playbooks via AWX

1. **Access AWX Web Interface**
2. **Navigate to Templates**
3. **Select desired playbook**
4. **Configure variables if needed**
5. **Launch the job**

### Running Playbooks via Command Line

```bash
# Example: Run Ubuntu installation
ansible-playbook -i inventory playbooks/os_installation/install_ubuntu.yml

# Example: Run system maintenance
ansible-playbook -i inventory playbooks/maintenance/system_maintenance.yml

# Example: Run enhanced hardening
ansible-playbook -i inventory playbooks/hardening_ubuntu/enhanced_hardening.yml
```

### Variables Configuration

Create a `group_vars` or `host_vars` file to customize playbook behavior:

```yaml
# Example: group_vars/all.yml
vault_admin_password: "YourSecurePassword123!"
vault_root_password: "YourSecureRootPassword123!"
timezone: "Asia/Tehran"
locale: "fa_IR.UTF-8"
```

## 🔐 Security Considerations

### Password Management
- Use Ansible Vault for sensitive data
- Implement strong password policies
- Regular password rotation

### Access Control
- Use SSH key-based authentication
- Implement proper user permissions
- Regular access review

### Network Security
- Configure firewalls appropriately
- Use VPN for remote access
- Monitor network traffic

### Audit and Monitoring
- Enable comprehensive logging
- Regular security scans
- Monitor system changes

## 🛠️ Troubleshooting

### Common Issues

1. **SSH Connection Issues**
   - Verify SSH keys are properly configured
   - Check firewall settings
   - Ensure target system is accessible

2. **Permission Denied Errors**
   - Verify sudo privileges
   - Check file permissions
   - Ensure proper user configuration

3. **Package Installation Failures**
   - Check internet connectivity
   - Verify repository configuration
   - Update package cache

4. **LVM Expansion Issues**
   - Verify disk availability
   - Check backup procedures
   - Ensure proper disk partitioning

### Debug Mode

Run playbooks with verbose output for debugging:

```bash
ansible-playbook -i inventory playbook.yml -vvv
```

### Log Files

Check the following log files for troubleshooting:
- `/var/log/maintenance/maintenance.log`
- `/var/log/audit/audit.log`
- `/var/log/fail2ban.log`

## 🤝 Contributing

### Adding New Playbooks

1. Create playbook in appropriate directory
2. Follow naming conventions
3. Include comprehensive documentation
4. Test thoroughly before submission

### Code Standards

- Use YAML linting
- Follow Ansible best practices
- Include proper error handling
- Add comprehensive comments

### Testing

- Test on multiple operating systems
- Verify idempotency
- Check for security implications
- Validate functionality

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review log files
3. Consult Ansible documentation
4. Create an issue in the repository

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🔄 Version History

- **v1.0.0**: Initial release with basic playbooks
- **v1.1.0**: Added OS installation playbooks
- **v1.2.0**: Enhanced security hardening
- **v1.3.0**: Added disk management and maintenance
- **v1.4.0**: Comprehensive documentation and improvements

---

**Note**: Always test playbooks in a non-production environment before deploying to production systems. 