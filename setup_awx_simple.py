#!/usr/bin/env python3
"""
Simple AWX Configuration Script
This script configures AWX with all the playbooks using direct API calls
"""

import requests
import json
import os
import sys
from urllib3.exceptions import InsecureRequestWarning
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

def main():
    base_url = "http://localhost"
    username = "tedadmin"
    password = "TedA@dmI!nNn"
    
    session = requests.Session()
    session.verify = False
    
    print("🚀 Starting AWX Configuration...")
    
    # First, let's check if we can access the API
    try:
        response = session.get(f"{base_url}/api/v2/")
        if response.status_code == 200:
            print("✅ AWX API is accessible")
        else:
            print(f"❌ AWX API not accessible: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error accessing AWX API: {e}")
        return False
    
    # Try to get authentication token
    try:
        auth_response = session.post(
            f"{base_url}/api/v2/auth/",
            json={"username": username, "password": password}
        )
        
        if auth_response.status_code == 200:
            print("✅ Authentication successful")
            token = auth_response.json().get('token')
            if token:
                session.headers.update({'Authorization': f'Bearer {token}'})
        else:
            print(f"❌ Authentication failed: {auth_response.status_code}")
            print("Trying alternative authentication method...")
            
            # Try basic auth
            session.auth = (username, password)
            
    except Exception as e:
        print(f"❌ Authentication error: {e}")
        return False
    
    # Get existing project
    try:
        # Get the first available project
        response = session.get(f"{base_url}/api/v2/projects/")
        
        if response.status_code == 200:
            projects = response.json().get('results', [])
            if projects:
                project_id = projects[0]['id']
                project_name = projects[0]['name']
                print(f"✅ Using existing project '{project_name}' with ID: {project_id}")
            else:
                print("❌ No projects found")
                return False
        else:
            print(f"❌ Failed to get projects: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Error with project: {e}")
        return False
    
    # Create credentials
    credentials = {
        'Linux Servers - SSH': {
            'credential_type': 1,
            'inputs': {
                'username': 'admin',
                'ssh_key_data': 'PLACEHOLDER_KEY - EDIT ME IN AWX UI'
            }
        },
        'Windows Servers - WinRM': {
            'credential_type': 1,
            'inputs': {
                'username': 'Administrator',
                'password': 'PLACEHOLDER_PASSWORD - EDIT ME IN AWX UI'
            }
        },
        'MikroTik Routers - Credentials': {
            'credential_type': 1,
            'inputs': {
                'username': 'admin',
                'password': 'PLACEHOLDER_PASSWORD - EDIT ME IN AWX UI'
            }
        }
    }
    
    credential_ids = {}
    
    for name, data in credentials.items():
        try:
            credential_data = {
                'name': name,
                'credential_type': data['credential_type'],
                'organization': 1,
                'inputs': data['inputs']
            }
            
            response = session.post(f"{base_url}/api/v2/credentials/", json=credential_data)
            
            if response.status_code in [200, 201]:
                credential_ids[name] = response.json()['id']
                print(f"✅ Credential '{name}' created")
            else:
                print(f"❌ Failed to create credential '{name}': {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error creating credential '{name}': {e}")
    
    # Create inventories
    inventories = {
        'Linux Servers': 'Linux servers inventory',
        'Windows Servers': 'Windows servers inventory',
        'MikroTik Routers': 'MikroTik routers inventory'
    }
    
    inventory_ids = {}
    
    for name, description in inventories.items():
        try:
            inventory_data = {
                'name': name,
                'description': description,
                'organization': 1
            }
            
            response = session.post(f"{base_url}/api/v2/inventories/", json=inventory_data)
            
            if response.status_code in [200, 201]:
                inventory_ids[name] = response.json()['id']
                print(f"✅ Inventory '{name}' created")
            else:
                print(f"❌ Failed to create inventory '{name}': {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error creating inventory '{name}': {e}")
    
    # Create job templates
    job_templates = [
        # OS Installation Playbooks
        {
            'name': 'Install Ubuntu Server',
            'playbook': 'playbooks/os_installation/install_ubuntu.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Automated Ubuntu server installation and configuration'
        },
        {
            'name': 'Install Debian Server',
            'playbook': 'playbooks/os_installation/install_debian.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Automated Debian server installation and configuration'
        },
        {
            'name': 'Install CentOS Server',
            'playbook': 'playbooks/os_installation/install_centos.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Automated CentOS server installation and configuration'
        },
        {
            'name': 'Install Alma Linux Server',
            'playbook': 'playbooks/os_installation/install_alma_linux.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Automated Alma Linux server installation and configuration'
        },
        {
            'name': 'Configure Windows Server',
            'playbook': 'playbooks/os_installation/install_windows.yml',
            'inventory': 'Windows Servers',
            'credential': 'Windows Servers - WinRM',
            'description': 'Windows server configuration and hardening'
        },
        
        # Hardening Playbooks
        {
            'name': 'Harden Ubuntu Server',
            'playbook': 'playbooks/hardening_ubuntu/main.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Standard Ubuntu security hardening'
        },
        {
            'name': 'Enhanced Ubuntu Hardening',
            'playbook': 'playbooks/hardening_ubuntu/enhanced_hardening.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Comprehensive Ubuntu server security hardening'
        },
        
        # Disk Management Playbooks
        {
            'name': 'Expand LVM Disk Ubuntu',
            'playbook': 'playbooks/disk_management/expand_lvm_ubuntu.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Automated LVM disk space expansion'
        },
        
        # Maintenance Playbooks
        {
            'name': 'System Maintenance',
            'playbook': 'playbooks/maintenance/system_maintenance.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Regular system maintenance and health checks'
        },
        
        # Network Device Playbooks
        {
            'name': 'MikroTik - Get System Info',
            'playbook': 'playbooks/mikrotik/get_system_info.yml',
            'inventory': 'MikroTik Routers',
            'credential': 'MikroTik Routers - Credentials',
            'description': 'MikroTik router information gathering'
        },
        
        # Testing Playbooks
        {
            'name': 'Validate Playbooks',
            'playbook': 'playbooks/testing/validate_playbooks.yml',
            'inventory': 'Linux Servers',
            'credential': 'Linux Servers - SSH',
            'description': 'Validate all playbook configurations'
        }
    ]
    
    for template in job_templates:
        try:
            inventory_id = inventory_ids.get(template['inventory'])
            credential_id = credential_ids.get(template['credential'])
            
            if not inventory_id or not credential_id:
                print(f"⚠️ Skipping '{template['name']}' - missing inventory or credential")
                continue
            
            job_template_data = {
                'name': template['name'],
                'playbook': template['playbook'],
                'project': project_id,
                'inventory': inventory_id,
                'credential': credential_id,
                'description': template['description'],
                'job_type': 'run',
                'become_enabled': True
            }
            
            response = session.post(f"{base_url}/api/v2/job_templates/", json=job_template_data)
            
            if response.status_code in [200, 201]:
                print(f"✅ Job Template '{template['name']}' created successfully")
            else:
                print(f"❌ Failed to create job template '{template['name']}': {response.status_code}")
                print(f"Response: {response.text}")
                
        except Exception as e:
            print(f"❌ Error creating job template '{template['name']}': {e}")
    
    print("\n🎉 AWX Configuration completed!")
    print("\n📋 Next Steps:")
    print("1. Access AWX web interface at http://localhost")
    print("2. Login with username: tedadmin, password: TedA@dmI!nNn")
    print("3. Update credentials with actual SSH keys and passwords")
    print("4. Add hosts to inventories")
    print("5. Test job templates")
    
    return True

if __name__ == "__main__":
    main() 