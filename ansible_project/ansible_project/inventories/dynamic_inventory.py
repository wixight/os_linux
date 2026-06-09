#!/usr/bin/env python3
import json
import sys

def main():
    inventory = {
        "staging": {
            "hosts": ["stg-web-01", "stg-app-01"],
            "vars": {"env_name": "staging"}
        },
        "production": {
            "hosts": ["prod-web-01", "prod-app-01", "prod-db-01"],
            "vars": {"env_name": "production"}
        },
        "_meta": {
            "hostvars": {
                "stg-web-01": {"ansible_host": "127.0.0.1", "ansible_connection": "local"},
                "stg-app-01": {"ansible_host": "127.0.0.1", "ansible_connection": "local"},
                "prod-web-01": {"ansible_host": "127.0.0.1", "ansible_connection": "local"},
                "prod-app-01": {"ansible_host": "127.0.0.1", "ansible_connection": "local"},
                "prod-db-01": {"ansible_host": "127.0.0.1", "ansible_connection": "local"}
            }
        }
    }
    
    if len(sys.argv) == 2 and sys.argv[1] == '--list':
        print(json.dumps(inventory, indent=2))
    else:
        print(json.dumps({}, indent=2))

if __name__ == '__main__':
    main()
