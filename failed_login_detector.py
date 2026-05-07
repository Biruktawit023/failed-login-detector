#!/usr/bin/env python3
import os

def check_failed_logins():
    failed_attempts = []
    auth_logs = ["/var/log/auth.log", "/var/log/secure"]
    
    for log_file in auth_logs:
        if os.path.exists(log_file):
            try:
                with open(log_file, 'r') as f:
                    for line in f:
                        if "Failed password" in line or "Invalid user" in line:
                            parts = line.split()
                            ip = "Unknown"
                            for part in parts:
                                if "." in part and len(part.split(".")) == 4:
                                    ip = part
                            failed_attempts.append({'time': line[:15], 'ip': ip})
            except:
                pass
    return failed_attempts

def analyze_attacks(failed_attempts):
    if not failed_attempts:
        print("\n✅ No failed login attempts found!")
        return
    
    ip_count = {}
    for attempt in failed_attempts:
        ip = attempt['ip']
        ip_count[ip] = ip_count.get(ip, 0) + 1
    
    print(f"\n📊 Found {len(failed_attempts)} failed login attempts")
    print("\n🔴 TOP ATTACKING IPS:")
    print("-" * 40)
    
    for ip, count in sorted(ip_count.items(), key=lambda x: x[1], reverse=True)[:10]:
        if count >= 10:
            print(f"  🚨 {ip} - {count} attempts (BRUTE FORCE!)")
        elif count >= 5:
            print(f"  ⚠️  {ip} - {count} attempts")
        else:
            print(f"  📍 {ip} - {count} attempts")

def main():
    print("\n" + "="*50)
    print("   🔐 FAILED LOGIN DETECTOR")
    print("="*50)
    
    while True:
        print("\n📋 MENU:")
        print("1. Check failed logins")
        print("2. Exit")
        
        choice = input("\nChoose (1-2): ")
        
        if choice == '2':
            print("\n👋 Goodbye! Stay safe!\n")
            break
        elif choice == '1':
            print("\n🔍 Scanning logs...")
            failed = check_failed_logins()
            analyze_attacks(failed)
        else:
            print("\n❌ Invalid choice!")

if __name__ == "__main__":
    if os.geteuid() != 0:
        print("\n⚠️ Run with sudo for full features!")
        print("   sudo python3 failed_login_detector.py\n")
    main()
