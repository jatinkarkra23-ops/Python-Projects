import subprocess as subp
import argparse as argp
import re

def get_parser():
    parser = argp.ArgumentParser()
    parser.add_argument("-i", "--interface", dest="interface", help="Used to pass the Interface")
    parser.add_argument("-m", "--mac", dest="mac", help="Used to pass the MAC Address")
    options = parser.parse_args()
    return options

def get_mac():
    options = get_parser()
    try:
        ifconfig_output = subp.check_output(['ifconfig', options.interface])
    except Exception as error:
        print(type(error))
        print("[-] Error: " + error)
        return None

    re_pattern = r"[(0-9-a-fA-F){2}]:{5}(0-9a-fA-F){2}"
    re_result = re.search(re_pattern, str(ifconfig_output))

    if re_result:
    print("[+] Current MAC is: " + re_result.group(0))
    else:
    print("[-] Could not read MAC Address")
    return re_result.group(0)

def change_mac():
    options = get_parser()
    current_mac = get_mac()
    print("[+] Current MAC is: " + current_mac)
    print("[+] Attempting to change MAC Address")
    subp.run(['ifconfig', options.interface, 'down'])
    subp.run(['ifconfig', options.interface, 'hw', 'ether', options.mac])
    subp.run(['ifconfig', options.interface, 'up'])

    changed_mac = get_mac()

    if changed_mac == options.mac:
        print("[+] MAC address for "+ options.interface + "successfully changed")

if __name__ = "__main__":
    change_mac()
