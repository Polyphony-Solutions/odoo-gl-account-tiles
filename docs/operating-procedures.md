<img src="../brand/polyphony-navy.gif" alt="Polyphony Solutions" width="180" height="180">

# GL Account Tiles operating procedures

Applies to Odoo 20 with GL Account Tiles 20.0.1.0.1 installed.

## Add or remove an account tile

Use this procedure when the accounting team wants to monitor a GL balance on its dashboard. You need permission to edit the account. The choice applies to other dashboard users in the current company.

1. Switch to the company whose dashboard you want to change.
2. Go to **Accounting → Configuration → Chart of Accounts**. Find the account by code and open its form. Check the code and name before editing.
3. Below the account type, tick **Show Balance on Accounting Dashboard** to add the tile, or clear it to remove the tile. Save the account.
4. Open **Accounting → Dashboard** and check that the tile appears or disappears as intended. When adding a tile, select it and check that the journal items belong to the account you chose.

If a saved tile is missing, reopen the account in the same company and check the checkbox. If the dashboard shows no KPI tiles at all, ask your accounting administrator to check Odoo’s dashboard KPI setting. If the account is read-only for you, ask someone with chart-of-accounts edit access to make the change.

## Check a balance and see who makes it up

Use this procedure to explain a dashboard amount to a colleague or to compare it with the general ledger. You need access to the Accounting dashboard and the relevant journal items.

1. Open **Accounting → Dashboard** in the company you want to review. Read the amount and its **Dr** or **Cr** label. The figure is the posted closing balance in company currency through today.
2. Select the tile. Odoo opens the contributing journal items grouped by partner. Expand a partner to inspect individual postings. Include the group with no partner when checking the total.
3. To verify the figure independently, select the same company and account in the general ledger. Include opening balances and posted entries across all journals through the same date. Subtract total credits from total debits. A negative result appears on the tile as a positive amount labelled **Cr**.

For example, £300 credited and £50 debited to a deposit account produce a **£250 Cr** tile. A posted reversal dated through today contributes to the balance even if it was entered in another journal. Draft and future-dated postings are excluded.

If the figures differ, check the date, posting status, journal filters and access to the underlying items. When escalating a difference, give the accounting manager the company, account code, comparison date and the two amounts.

The [addon test](../gl_account_tiles/tests/test_gl_tiles.py) covers enabling and removing a tile, the signed balance, partner grouping, entries without a partner, drafts and future dates. Recheck these procedures if the addon version or Accounting dashboard changes.
