#!/usr/bin/env python3
"""
Create New AWX Project for Playbooks
This script creates a new project specifically for our playbooks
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
    
    print("🚀 Creating New AWX Project for Playbooks...")
    
    # Create new project
    try:
        project_data = {
            'name': 'Core Infrastructure Playbooks',
            'description': 'Comprehensive playbooks for system administration, security hardening, and infrastructure management',
            'scm_type': '',
            'local_path': '/var/lib/awx/projects/core_playbooks',
            'organization': 1
        }
        
        response = session.post(f"{base_url}/api/v2/projects/", json=project_data)
        
        if response.status_code in [200, 201]:
            project_id = response.json()['id']
            project_name = response.json()['name']
            print(f"✅ New project '{project_name}' created with ID: {project_id}")
        else:
            print(f"❌ Failed to create project: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error creating project: {e}")
        return False
    
    # Copy playbooks to the new project directory
    try:
        print("📁 Copying playbooks to project directory...")
        os.system(f"docker cp playbooks/ awx_task:/var/lib/awx/projects/core_playbooks/")
        print("✅ Playbooks copied successfully")
    except Exception as e:
        print(f"❌ Error copying playbooks: {e}")
        return False
    
    # Update the project to sync playbooks
    try:
        print("🔄 Syncing project...")
        response = session.post(f"{base_url}/api/v2/projects/{project_id}/update/")
        if response.status_code in [200, 201]:
            print("✅ Project sync initiated")
        else:
            print(f"❌ Failed to sync project: {response.status_code}")
    except Exception as e:
        print(f"❌ Error syncing project: {e}")
    
    # Create credentials if they don't exist
    try:
        print("🔐 Creating credentials...")
        
        # Linux SSH Credential
        linux_cred_data = {
            'name': 'Linux Servers - SSH',
            'credential_type': 1,
            'organization': 1,
            'inputs': {
                'username': 'admin',
                'ssh_key_data': 'PLACEHOLDER_KEY - EDIT ME IN AWX UI'
            }
        }
        
        response = session.post(f"{base_url}/api/v2/credentials/", json=linux_cred_data)
        if response.status_code in [200, 201]:
            linux_cred_id = response.json()['id']
            print("✅ Linux SSH credential created")
        else:
            print(f"⚠️ Linux credential already exists or failed: {response.status_code}")
            # Try to get existing credential
            cred_response = session.get(f"{base_url}/api/v2/credentials/?name=Linux Servers - SSH")
            if cred_response.status_code == 200:
                creds = cred_response.json().get('results', [])
                if creds:
                    linux_cred_id = creds[0]['id']
                    print("✅ Using existing Linux credential")
        
        # Windows WinRM Credential
        windows_cred_data = {
            'name': 'Windows Servers - WinRM',
            'credential_type': 1,
            'organization': 1,
            'inputs': {
                'username': 'Administrator',
                'password': 'PLACEHOLDER_PASSWORD - EDIT ME IN AWX UI'
            }
        }
        
        response = session.post(f"{base_url}/api/v2/credentials/", json=windows_cred_data)
        if response.status_code in [200, 201]:
            windows_cred_id = response.json()['id']
            print("✅ Windows WinRM credential created")
        else:
            print(f"⚠️ Windows credential already exists or failed: {response.status_code}")
            # Try to get existing credential
            cred_response = session.get(f"{base_url}/api/v2/credentials/?name=Windows Servers - WinRM")
            if cred_response.status_code == 200:
                creds = cred_response.json().get('results', [])
                if creds:
                    windows_cred_id = creds[0]['id']
                    print("✅ Using existing Windows credential")
        
        # MikroTik Credential
        mikrotik_cred_data = {
            'name': 'MikroTik Routers - Credentials',
            'credential_type': 1,
            'organization': 1,
            'inputs': {
                'username': 'admin',
                'password': 'PLACEHOLDER_PASSWORD - EDIT ME IN AWX UI'
            }
        }
        
        response = session.post(f"{base_url}/api/v2/credentials/", json=mikrotik_cred_data)
        if response.status_code in [200, 201]:
            mikrotik_cred_id = response.json()['id']
            print("✅ MikroTik credential created")
        else:
            print(f"⚠️ MikroTik credential already exists or failed: {response.status_code}")
            # Try to get existing credential
            cred_response = session.get(f"{base_url}/api/v2/credentials/?name=MikroTik Routers - Credentials")
            if cred_response.status_code == 200:
                creds = cred_response.json().get('results', [])
                if creds:
                    mikrotik_cred_id = creds[0]['id']
                    print("✅ Using existing MikroTik credential")
                    
    except Exception as e:
        print(f"❌ Error creating credentials: {e}")
    
    # Create inventories
    try:
        print("📋 Creating inventories...")
        
        inventories = [
            {'name': 'Linux Servers', 'description': 'Linux servers inventory'},
            {'name': 'Windows Servers', 'description': 'Windows servers inventory'},
            {'name': 'MikroTik Routers', 'description': 'MikroTik routers inventory'}
        ]
        
        inventory_ids = {}
        
        for inv in inventories:
            inventory_data = {
                'name': inv['name'],
                'description': inv['description'],
                'organization': 1
            }
            
            response = session.post(f"{base_url}/api/v2/inventories/", json=inventory_data)
            
            if response.status_code in [200, 201]:
                inventory_ids[inv['name']] = response.json()['id']
                print(f"✅ Inventory '{inv['name']}' created")
            else:
                print(f"⚠️ Inventory '{inv['name']}' already exists or failed: {response.status_code}")
                # Try to get existing inventory
                inv_response = session.get(f"{base_url}/api/v2/inventories/?name={inv['name']}")
                if inv_response.status_code == 200:
                    invs = inv_response.json().get('results', [])
                    if invs:
                        inventory_ids[inv['name']] = invs[0]['id']
                        print(f"✅ Using existing inventory '{inv['name']}'")
                        
    except Exception as e:
        print(f"❌ Error creating inventories: {e}")
    
    print(f"\n🎉 New project '{project_name}' created successfully!")
    print(f"📁 Project ID: {project_id}")
    print(f"📂 Local Path: /var/lib/awx/projects/core_playbooks")
    
    print("\n📋 Next Steps:")
    print("1. Access AWX web interface at http://localhost")
    print("2. Login with username: tedadmin, password: TedA@dmI!nNn")
    print("3. Go to Projects and verify the new project is synced")
    print("4. Create job templates using the new project")
    print("5. Update credentials with actual SSH keys and passwords")
    print("6. Add hosts to inventories")
    
    return True

if __name__ == "__main__":
    main() 