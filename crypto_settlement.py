from risk_engine import RiskEngine
from identity_gatekeeper import IdentityGatekeeper
from settlement import SettlementBridge
from eth_account import Account

class TesseractGateway:
    def __init__(self):
        self.shield = RiskEngine()
        self.gate = IdentityGatekeeper()
        self.bridge = SettlementBridge()

    def process_transaction(self, amount: float, ip: str, email: str):
        print(f"\n--- Processing Transaction: ${amount} ---")
        
        # 1. Risk Check
        decision, score = self.shield.evaluate(ip, email)
        if decision == "BLOCK":
            return f"Access Denied: Risk Score {score}"

        # 2. Identity Check (if needed)
        if decision == "STEP_UP":
            print(f"Alert: Risk Score {score}. Requesting ZK-Proof...")
            # Simulate a successful ZK-Proof verification
            if not self.gate.verify_zk_proof("zk_pass_verified_18"):
                return "Verification Failed"

        # 3. Create One-Time Vault (Ephemeral Wallet)
        acc = Account.create()
        print(f"Target Deposit Address: {acc.address}")

        # 4. Calculate Splits
        payout = self.bridge.calculate_payout(amount)
        print(f"Settlement Structure: {payout}")
        
        return "Vault active. Awaiting blockchain confirmation."

# --- TEST RUN ---
if __name__ == "__main__":
    gateway = TesseractGateway()
    # Test a normal user
    print(gateway.process_transaction(100.00, "192.168.1.1", "simran@tesseract.ca"))
    # Test a high-risk user
    print(gateway.process_transaction(50.00, "192.168.1.50", "anon@vpn.com"))
