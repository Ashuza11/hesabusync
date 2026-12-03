# Synthetic business scenarios

All names, references, and amounts in this document are synthetic.

## S-001: Partial fulfilment, duplicate payment, and discrepancy

### Setup

- Vendor timezone: Africa/Lubumbashi.
- Customer: Synthetic Customer A.
- Verified opening debt: `50,000 CDF`.
- Airtel selling price: `1.00 CDF` per unit.
- Orange selling price: `0.98 CDF` per unit.
- Vodacom selling price: `1.02 CDF` per unit.
- Positive balance means the customer owes the vendor.

Prices are scenario assumptions, not confirmed production rules.

### Conversation and events

1. Customer: “Nitumiye 20,000 unités Airtel.”
2. Vendor accepts and verifies delivery of all 20,000 Airtel units.
3. Customer: “Niongeze 30,000 unités Orange.”
4. Vendor verifies delivery of only 10,000 Orange units.
5. Customer claims a `25,000 CDF` payment with reference `MP-1001`.
6. An authorized operator independently verifies `MP-1001`.
7. Customer claims `10,000 CDF` with reference `MP-1002`; it is not verified.
8. Customer sends `MP-1001` again as another `25,000 CDF` claim.
9. Customer: “Sasa deni yangu ni 40,000fc.”
10. Customer requests 5,000 Vodacom units; no vendor response exists.

### Expected financial outcome

| Event | Ledger effect |
|---|---:|
| Verified opening balance | `+50,000 CDF` |
| Airtel fulfilment: 20,000 × 1.00 | `+20,000 CDF` |
| Orange fulfilment: 10,000 × 0.98 | `+9,800 CDF` |
| Verified `MP-1001` payment | `-25,000 CDF` |
| Unverified `MP-1002` claim | `0 CDF` |
| Duplicate `MP-1001` claim | `0 CDF` |
| Undelivered Orange quantity | `0 CDF` |
| Unanswered Vodacom order | `0 CDF` |

```text
closing balance = 50,000 + 20,000 + 9,800 - 25,000
                = 54,800 CDF owed
```

The customer's `40,000 CDF` declaration differs from the authoritative balance by
`14,800 CDF`. The declaration remains a reconciliation claim and creates no
ledger entry.

### Pending operational work

- Decide whether to fulfil or cancel the remaining 20,000 Orange units.
- Verify or reject `MP-1002`.
- Link or reject the duplicate `MP-1001` claim without posting it again.
- Clarify the declared-balance discrepancy and its effective time.
- Acknowledge, reject, or begin processing the Vodacom order.

### Assertions for future tests

- Exactly four financial entries exist: opening balance, two sales, one payment.
- Replaying payment verification for `MP-1001` leaves the balance unchanged.
- Verifying `MP-1002` later would reduce the CDF balance to `44,800 CDF`.
- No pending order quantity changes the balance.
- The declaration discrepancy is reported but never automatically adjusted.
