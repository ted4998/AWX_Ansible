#!/usr/bin/env python3
"""
Create Manual Project for Playbooks
This script creates a new manual project specifically for our playbooks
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
    
    print("🚀 Creating Manual Project for Playbooks...")
    
    # Create new manual project
    try:
        project_data = {
            'name': 'Manual Infrastructure Playbooks',
            'description': 'Manual project containing all infrastructure playbooks',
            'scm_type': '',  # Empty for manual project
            'local_path': '/var/lib/awx/projects/my_playbooks_manual',
            'organization': 1
        }
        
        response = session.post(f"{base_url}/api/v2/projects/", json=project_data)
        
        if response.status_code in [200, 201]:
            project_id = response.json()['id']
            project_name = response.json()['name']
            print(f"✅ New manual project '{project_name}' created with ID: {project_id}")
        else:
            print(f"❌ Failed to create project: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error creating project: {e}")
        return False
    
    # Create directory and copy playbooks
    try:
        print("📁 Creating project directory and copying playbooks...")
        
        # Create directory
        os.system(f"docker exec awx_task mkdir -p /var/lib/awx/projects/manual_infrastructure")
        
        # Copy all playbooks
        os.system(f"docker cp playbooks/ awx_task:/var/lib/awx/projects/manual_infrastructure/")
        
        # Copy additional files
        os.system(f"docker cp inventory/ awx_task:/var/lib/awx/projects/manual_infrastructure/")
        os.system(f"docker cp README.md awx_task:/var/lib/awx/projects/manual_infrastructure/")
        
        print("✅ Playbooks copied successfully")
        
        # Set proper permissions
        os.system(f"docker exec awx_task chown -R awx:awx /var/lib/awx/projects/manual_infrastructure")
        os.system(f"docker exec awx_task chmod -R 755 /var/lib/awx/projects/manual_infrastructure")
        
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
    
    # Create credentials
    try:
        print("🔐 Creating credentials...")
        
        credentials = [
            {
                'name': 'Linux Servers - SSH',
                'credential_type': 1,
                'inputs': {
                    'username': 'admin',
                    'ssh_key_data': 'PLACEHOLDER_KEY - EDIT ME IN AWX UI'
                }
            },
            {
                'name': 'Windows Servers - WinRM',
                'credential_type': 1,
                'inputs': {
                    'username': 'Administrator',
                    'password': 'PLACEHOLDER_PASSWORD - EDIT ME IN AWX UI'
                }
            },
            {
                'name': 'MikroTik Routers - Credentials',
                'credential_type': 1,
                'inputs': {
                    'username': 'admin',
                    'password': 'PLACEHOLDER_PASSWORD - EDIT ME IN AWX UI'
                }
            }
        ]
        
        for cred_data in credentials:
            credential_data = {
                'name': cred_data['name'],
                'credential_type': cred_data['credential_type'],
                'organization': 1,
                'inputs': cred_data['inputs']
            }
            
            response = session.post(f"{base_url}/api/v2/credentials/", json=credential_data)
            
            if response.status_code in [200, 201]:
                print(f"✅ Credential '{cred_data['name']}' created")
            else:
                print(f"⚠️ Credential '{cred_data['name']}' already exists or failed: {response.status_code}")
                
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
        
        for inv in inventories:
            inventory_data = {
                'name': inv['name'],
                'description': inv['description'],
                'organization': 1
            }
            
            response = session.post(f"{base_url}/api/v2/inventories/", json=inventory_data)
            
            if response.status_code in [200, 201]:
                print(f"✅ Inventory '{inv['name']}' created")
            else:
                print(f"⚠️ Inventory '{inv['name']}' already exists or failed: {response.status_code}")
                
    except Exception as e:
        print(f"❌ Error creating inventories: {e}")
    
    print(f"\n🎉 Manual project '{project_name}' created successfully!")
    print(f"📁 Project ID: {project_id}")
    print(f"📂 Local Path: /var/lib/awx/projects/manual_infrastructure")
    
    print("\n📋 Next Steps:")
    print("1. Access AWX web interface at http://localhost")
    print("2. Login with username: tedadmin, password: TedA@dmI!nNn")
    print("3. Go to Projects and verify 'Manual Infrastructure Playbooks' is synced")
    print("4. Create job templates using the new project")
    print("5. Update credentials with actual SSH keys and passwords")
    print("6. Add hosts to inventories")
    
    return True

if __name__ == "__main__":
    main() 