TEXT = """THE $1,032 DEAD-LISTING FIX
Niche: active Shopify stores, 20+ products, descriptions copied from suppliers.
Day 1: Agent finds 80, rewrites each store's worst product free — title, 120-word description, 3 FAQs. You email/DM 40 owners that sample.
Day 2: Send the other 40, follow up the first 40. Agent drafts replies; you take 15-minute calls.
Offer: 25 products rewritten in 48 hours as an import-ready CSV. $129 upfront via PayPal invoice.
Days 3-4: Close 8 of 80 owners who saw their own page fixed. 8 x $129 = $1,032 in PayPal before work starts.
Days 4-6: Agent rewrites 200 listings from existing specs/photos, inventing no claims. You verify every price, size, and claim.
Day 7: Deliver last CSVs; ask each buyer for one referral.
Start cost: $0 — agent, email, PayPal account.
Verdict: Not "AI services." One broken page fixed free, sold as 25 more.
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
