class SettlementBridge:
    def __init__(self, platform_fee=0.15, infra_fee=0.05):
        self.platform_fee = platform_fee
        self.infra_fee = infra_fee

    def calculate_payout(self, total_amount: float):
        infra_cut = round(total_amount * self.infra_fee, 2)
        platform_cut = round(total_amount * self.platform_fee, 2)
        creator_payout = round(total_amount - (infra_cut + platform_cut), 2)

        return {
            "creator_share": creator_payout,
            "platform_share": platform_cut,
            "tesseract_fee": infra_cut,
            "total": total_amount
        }
