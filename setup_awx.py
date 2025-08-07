#!/usr/bin/env python3
"""
AWX Configuration Script
This script configures AWX with all the playbooks and job templates
"""

import requests
import json
import os
import sys
from urllib3.exceptions import InsecureRequestWarning
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

class AWXConfigurator:
    def __init__(self, base_url="http://localhost", username="tedadmin", password="TedA@dmI!nNn"):
        self.base_url = base_url
        self.username = username
        self.password = password
        self.session = requests.Session()
        self.session.verify = False
        self.csrf_token = None
        
    def login(self):
        """Login to AWX and get CSRF token"""
        try:
            # Get CSRF token
            response = self.session.get(f"{self.base_url}/api/login/")
            if response.status_code == 200:
                # Extract CSRF token from response
                import re
                csrf_match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', response.text)
                if csrf_match:
                    self.csrf_token = csrf_match.group(1)
            
            # Login
            login_data = {
                'username': self.username,
                'password': self.password,
                'csrfmiddlewaretoken': self.csrf_token
            }
            
            headers = {
                'Referer': f"{self.base_url}/api/login/",
                'Content-Type': 'application/x-www-form-urlencoded'
            }
            
            response = self.session.post(f"{self.base_url}/api/login/", data=login_data, headers=headers)
            
            if response.status_code == 200:
                print("✅ Successfully logged in to AWX")
                return True
            else:
                print(f"❌ Login failed: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
    
    def create_project(self, name, description, local_path):
        """Create a project in AWX"""
        try:
            project_data = {
                'name': name,
                'description': description,
                'scm_type': 'manual',
                'local_path': local_path,
                'organization': 1  # Default organization
            }
            
            headers = {
                'Content-Type': 'application/json',
                'X-CSRFToken': self.csrf_token
            }
            
            response = self.session.post(
                f"{self.base_url}/api/v2/projects/",
                json=project_data,
                headers=headers
            )
            
            if response.status_code in [200, 201]:
                print(f"✅ Project '{name}' created successfully")
                return response.json()['id']
            else:
                print(f"❌ Failed to create project '{name}': {response.status_code}")
                print(f"Response: {response.text}")
                return None
                
        except Exception as e:
            print(f"❌ Error creating project '{name}': {e}")
            return None
    
    def create_credential(self, name, credential_type, inputs, organization=1):
        """Create a credential in AWX"""
        try:
            credential_data = {
                'name': name,
                'credential_type': credential_type,
                'organization': organization,
                'inputs': inputs
            }
            
            headers = {
                'Content-Type': 'application/json',
                'X-CSRFToken': self.csrf_token
            }
            
            response = self.session.post(
                f"{self.base_url}/api/v2/credentials/",
                json=credential_data,
                headers=headers
            )
            
            if response.status_code in [200, 201]:
                print(f"✅ Credential '{name}' created successfully")
                return response.json()['id']
            else:
                print(f"❌ Failed to create credential '{name}': {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Error creating credential '{name}': {e}")
            return None
    
    def create_inventory(self, name, description, organization=1):
        """Create an inventory in AWX"""
        try:
            inventory_data = {
                'name': name,
                'description': description,
                'organization': organization
            }
            
            headers = {
                'Content-Type': 'application/json',
                'X-CSRFToken': self.csrf_token
            }
            
            response = self.session.post(
                f"{self.base_url}/api/v2/inventories/",
                json=inventory_data,
                headers=headers
            )
            
            if response.status_code in [200, 201]:
                print(f"✅ Inventory '{name}' created successfully")
                return response.json()['id']
            else:
                print(f"❌ Failed to create inventory '{name}': {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Error creating inventory '{name}': {e}")
            return None
    
    def create_job_template(self, name, playbook, project_id, inventory_id, credential_ids, description=""):
        """Create a job template in AWX"""
        try:
            job_template_data = {
                'name': name,
                'playbook': playbook,
                'project': project_id,
                'inventory': inventory_id,
                'credential': credential_ids[0] if credential_ids else None,
                'description': description,
                'job_type': 'run',
                'become_enabled': True
            }
            
            headers = {
                'Content-Type': 'application/json',
                'X-CSRFToken': self.csrf_token
            }
            
            response = self.session.post(
                f"{self.base_url}/api/v2/job_templates/",
                json=job_template_data,
                headers=headers
            )
            
            if response.status_code in [200, 201]:
                print(f"✅ Job Template '{name}' created successfully")
                return response.json()['id']
            else:
                print(f"❌ Failed to create job template '{name}': {response.status_code}")
                print(f"Response: {response.text}")
                return None
                
        except Exception as e:
            print(f"❌ Error creating job template '{name}': {e}")
            return None
    
    def configure_awx(self):
        """Main configuration method"""
        print("🚀 Starting AWX Configuration...")
        
        # Login
        if not self.login():
            return False
        
        # Create Project
        project_id = self.create_project(
            name="Core Infrastructure Playbooks",
            description="Comprehensive playbooks for system administration, security hardening, and infrastructure management",
            local_path="/var/lib/awx/projects/ansible"
        )
        
        if not project_id:
            print("❌ Failed to create project. Exiting.")
            return False
        
        # Create Credentials
        linux_credential_id = self.create_credential(
            name="Linux Servers - SSH",
            credential_type=1,  # Machine credential type
            inputs={
                'username': 'admin',
                'ssh_key_data': 'PLACEHOLDER_KEY - EDIT ME IN AWX UI'
            }
        )
        
        windows_credential_id = self.create_credential(
            name="Windows Servers - WinRM",
            credential_type=1,  # Machine credential type
            inputs={
                'username': 'Administrator',
                'password': 'PLACEHOLDER_PASSWORD - EDIT ME IN AWX UI'
            }
        )
        
        mikrotik_credential_id = self.create_credential(
            name="MikroTik Routers - Credentials",
            credential_type=1,  # Machine credential type
            inputs={
                'username': 'admin',
                'password': 'PLACEHOLDER_PASSWORD - EDIT ME IN AWX UI'
            }
        )
        
        # Create Inventories
        linux_inventory_id = self.create_inventory(
            name="Linux Servers",
            description="Linux servers inventory"
        )
        
        windows_inventory_id = self.create_inventory(
            name="Windows Servers",
            description="Windows servers inventory"
        )
        
        mikrotik_inventory_id = self.create_inventory(
            name="MikroTik Routers",
            description="MikroTik routers inventory"
        )
        
        # Create Job Templates
        job_templates = [
            # OS Installation Playbooks
            {
                'name': 'Install Ubuntu Server',
                'playbook': 'playbooks/os_installation/install_ubuntu.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Automated Ubuntu server installation and configuration'
            },
            {
                'name': 'Install Debian Server',
                'playbook': 'playbooks/os_installation/install_debian.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Automated Debian server installation and configuration'
            },
            {
                'name': 'Install CentOS Server',
                'playbook': 'playbooks/os_installation/install_centos.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Automated CentOS server installation and configuration'
            },
            {
                'name': 'Install Alma Linux Server',
                'playbook': 'playbooks/os_installation/install_alma_linux.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Automated Alma Linux server installation and configuration'
            },
            {
                'name': 'Configure Windows Server',
                'playbook': 'playbooks/os_installation/install_windows.yml',
                'inventory_id': windows_inventory_id,
                'credential_ids': [windows_credential_id],
                'description': 'Windows server configuration and hardening'
            },
            
            # Hardening Playbooks
            {
                'name': 'Harden Ubuntu Server',
                'playbook': 'playbooks/hardening_ubuntu/main.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Standard Ubuntu security hardening'
            },
            {
                'name': 'Enhanced Ubuntu Hardening',
                'playbook': 'playbooks/hardening_ubuntu/enhanced_hardening.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Comprehensive Ubuntu server security hardening'
            },
            
            # Disk Management Playbooks
            {
                'name': 'Expand LVM Disk Ubuntu',
                'playbook': 'playbooks/disk_management/expand_lvm_ubuntu.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Automated LVM disk space expansion'
            },
            
            # Maintenance Playbooks
            {
                'name': 'System Maintenance',
                'playbook': 'playbooks/maintenance/system_maintenance.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Regular system maintenance and health checks'
            },
            
            # Network Device Playbooks
            {
                'name': 'MikroTik - Get System Info',
                'playbook': 'playbooks/mikrotik/get_system_info.yml',
                'inventory_id': mikrotik_inventory_id,
                'credential_ids': [mikrotik_credential_id],
                'description': 'MikroTik router information gathering'
            },
            
            # Testing Playbooks
            {
                'name': 'Validate Playbooks',
                'playbook': 'playbooks/testing/validate_playbooks.yml',
                'inventory_id': linux_inventory_id,
                'credential_ids': [linux_credential_id],
                'description': 'Validate all playbook configurations'
            }
        ]
        
        # Create all job templates
        for template in job_templates:
            self.create_job_template(
                name=template['name'],
                playbook=template['playbook'],
                project_id=project_id,
                inventory_id=template['inventory_id'],
                credential_ids=template['credential_ids'],
                description=template['description']
            )
        
        print("\n🎉 AWX Configuration completed successfully!")
        print("\n📋 Next Steps:")
        print("1. Access AWX web interface at http://localhost")
        print("2. Login with username: tedadmin, password: TedA@dmI!nNn")
        print("3. Update credentials with actual SSH keys and passwords")
        print("4. Add hosts to inventories")
        print("5. Test job templates")
        
        return True

def main():
    configurator = AWXConfigurator()
    configurator.configure_awx()

if __name__ == "__main__":
    main() 