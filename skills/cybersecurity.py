import socket
import subprocess

class Cybersecurity:
    @staticmethod
    def get_local_ip():
        try:
            # We connect to an external server just to get our local IP routed there
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return f"Your local IP address is {ip}."
        except Exception as e:
            return f"Failed to get local IP: {str(e)}"

    @staticmethod
    def run_nmap_scan(target):
        # A very basic fast scan. Needs nmap installed.
        target = target.strip()
        try:
            # -F is fast mode
            result = subprocess.run(['nmap', '-F', target], capture_output=True, text=True)
            if result.returncode == 0:
                short_result = result.stdout.split('\n')
                # Grab just a few lines for speech brevity
                open_ports = [line for line in short_result if "/tcp" in line and "open" in line]
                if not open_ports:
                    return f"Scan complete for {target}. No open ports found in fast scan."
                
                ports_list = ", ".join([p.split('/')[0] for p in open_ports[:3]])
                return f"Scan complete. Found open ports: {ports_list}. Check terminal for full output."
            else:
                return "The Nmap scan failed. Make sure nmap is installed."
        except FileNotFoundError:
            return "Nmap is not installed on this system."
        except Exception as e:
            return f"Error running scan: {str(e)}"
