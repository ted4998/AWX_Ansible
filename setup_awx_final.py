#!/usr/bin/env python3
"""
Final AWX Configuration Script
This script creates job templates using existing credentials and inventories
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
    session.auth = (username, password)
    
    print("🚀 Starting Final AWX Configuration...")
    
    # Get project
    try:
        response = session.get(f"{base_url}/api/v2/projects/")
        if response.status_code == 200:
            projects = response.json().get('results', [])
            if projects:
                project_id = projects[0]['id']
                project_name = projects[0]['name']
                print(f"✅ Using project '{project_name}' with ID: {project_id}")
            else:
                print("❌ No projects found")
                return False
        else:
            print(f"❌ Failed to get projects: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting project: {e}")
        return False
    
    # Get existing credentials
    try:
        response = session.get(f"{base_url}/api/v2/credentials/")
        if response.status_code == 200:
            credentials = response.json().get('results', [])
            credential_ids = {}
            for cred in credentials:
                credential_ids[cred['name']] = cred['id']
            print(f"✅ Found {len(credentials)} credentials")
        else:
            print(f"❌ Failed to get credentials: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting credentials: {e}")
        return False
    
    # Get or create inventories
    try:
        response = session.get(f"{base_url}/api/v2/inventories/")
        if response.status_code == 200:
            inventories = response.json().get('results', [])
            inventory_ids = {}
            for inv in inventories:
                inventory_ids[inv['name']] = inv['id']
            print(f"✅ Found {len(inventories)} inventories")
        else:
            print(f"❌ Failed to get inventories: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error getting inventories: {e}")
        return False
    
    # Create missing inventories if needed
    required_inventories = ['Linux Servers', 'Windows Servers', 'MikroTik Routers']
    for inv_name in required_inventories:
        if inv_name not in inventory_ids:
            try:
                inventory_data = {
                    'name': inv_name,
                    'description': f'{inv_name} inventory',
                    'organization': 1
                }
                response = session.post(f"{base_url}/api/v2/inventories/", json=inventory_data)
                if response.status_code in [200, 201]:
                    inventory_ids[inv_name] = response.json()['id']
                    print(f"✅ Created inventory '{inv_name}'")
                else:
                    print(f"❌ Failed to create inventory '{inv_name}': {response.status_code}")
            except Exception as e:
                print(f"❌ Error creating inventory '{inv_name}': {e}")
    
    # Create job templates
    job_templates = [
        # OS Installation Playbooks
        {
            'name': 'Install Ubuntu Server',
            'playbook': 'playbooks/os_installation/install_ubuntu.yml',
            'inventory': 'Linux Servers',
            'credential': 'Demo Credential',
            'description': 'Automated Ubuntu server installation and configuration'
        },
        {
            'name': 'Install Debian Server',
            'playbook': 'playbooks/os_installation/install_debian.yml',
            'inventory': 'Linux Servers',
            'credential': 'Demo Credential',
            'description': 'Automated Debian server installation and configuration'
        },
        {
            'name': 'Install CentOS Server',
            'playbook': 'playbooks/os_installation/install_centos.yml',
            'inventory': 'Linux Servers',
            'credential': 'Demo Credential',
            'description': 'Automated CentOS server installation and configuration'
        },
        {
            'name': 'Install Alma Linux Server',
            'playbook': 'playbooks/os_installation/install_alma_linux.yml',
            'inventory': 'Linux Servers',
            'credential': 'Demo Credential',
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
            'credential': 'Demo Credential',
            'description': 'Standard Ubuntu security hardening'
        },
        {
            'name': 'Enhanced Ubuntu Hardening',
            'playbook': 'playbooks/hardening_ubuntu/enhanced_hardening.yml',
            'inventory': 'Linux Servers',
            'credential': 'Demo Credential',
            'description': 'Comprehensive Ubuntu server security hardening'
        },
        
        # Disk Management Playbooks
        {
            'name': 'Expand LVM Disk Ubuntu',
            'playbook': 'playbooks/disk_management/expand_lvm_ubuntu.yml',
            'inventory': 'Linux Servers',
            'credential': 'Demo Credential',
            'description': 'Automated LVM disk space expansion'
        },
        
        # Maintenance Playbooks
        {
            'name': 'System Maintenance',
            'playbook': 'playbooks/maintenance/system_maintenance.yml',
            'inventory': 'Linux Servers',
            'credential': 'Demo Credential',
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
            'credential': 'Demo Credential',
            'description': 'Validate all playbook configurations'
        }
    ]
    
    created_templates = 0
    
    for template in job_templates:
        try:
            inventory_id = inventory_ids.get(template['inventory'])
            credential_id = credential_ids.get(template['credential'])
            
            if not inventory_id:
                print(f"⚠️ Skipping '{template['name']}' - inventory '{template['inventory']}' not found")
                continue
                
            if not credential_id:
                print(f"⚠️ Skipping '{template['name']}' - credential '{template['credential']}' not found")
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
                created_templates += 1
            else:
                print(f"❌ Failed to create job template '{template['name']}': {response.status_code}")
                print(f"Response: {response.text}")
                
        except Exception as e:
            print(f"❌ Error creating job template '{template['name']}': {e}")
    
    print(f"\n🎉 AWX Configuration completed! Created {created_templates} job templates.")
    print("\n📋 Next Steps:")
    print("1. Access AWX web interface at http://localhost")
    print("2. Login with username: tedadmin, password: TedA@dmI!nNn")
    print("3. Update credentials with actual SSH keys and passwords")
    print("4. Add hosts to inventories")
    print("5. Test job templates")
    
    return True

if __name__ == "__main__":
    main() 