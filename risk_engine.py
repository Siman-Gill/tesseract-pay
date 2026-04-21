import time

class RiskEngine:
    def __init__(self):
        self.ip_history = {}
        self.vpn_proxies = {"192.168.1.50"} # Mock blacklist

    def evaluate(self, ip: str, email: str):
        score = 0
        current_time = time.time()
        
        # Velocity Check
        if ip not in self.ip_history:
            self.ip_history[ip] = []
        self.ip_history[ip] = [t for t in self.ip_history[ip] if current_time - t < 60]
        
        if len(self.ip_history[ip]) > 3: score += 50
        if ip in self.vpn_proxies: score += 40
        if "@" not in email: score += 20

        self.ip_history[ip].append(current_time)
        
        if score >= 70: return "BLOCK", score
        if score >= 40: return "STEP_UP", score
        return "PASS", score
