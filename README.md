<img src="brand/polyphony-navy.gif" alt="Polyphony Solutions" width="180" height="180">

# GL Account Tiles for Odoo 20

See the closing balance of selected general ledger accounts on the Accounting dashboard. Select a tile to explore its journal items grouped by partner, including items without a partner.

## Set up a tile

1. Add this repository to your Odoo add-ons path, update the Apps list and install **GL Account Tiles**.
2. Switch to the company whose dashboard you want to configure.
3. Open **Accounting → Configuration → Chart of Accounts**, open an account and select **Show Balance on Accounting Dashboard**. Save the account.
4. Open **Accounting → Dashboard**. Select the account tile to see the transactions behind its balance.

Clear the checkbox to remove the tile. The setting is shared within the current company. Standard chart-of-accounts edit permissions govern configuration. Dashboard users see amounts under their existing accounting permissions.

For the step-by-step procedures, see [Manage tiles and check balances by partner](docs/operating-procedures.md).

## How the figures work

Each tile totals posted debits less credits in company currency through the current user's local date, across all journals. Debit and credit balances are labelled **Dr** and **Cr**. An account with no posted activity shows zero. Each tile and its breakdown use the same company, date and account criteria. Odoo's dashboard KPI setting must be enabled.

## Licence

Published by Polyphony Solutions under LGPL-3.0-only. The Polyphony Solutions logo identifies the publisher. The app depends on the Odoo 20 Accounting module.
