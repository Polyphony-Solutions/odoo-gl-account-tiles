from datetime import timedelta

from odoo import Command, fields
from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestAccountTiles(AccountTestInvoicingCommon):
    def test_posted_balance_and_partner_drilldown(self):
        account = self.copy_account(self.company_data["default_account_revenue"])
        other = self.company_data["default_account_expense"]
        journal = self.company_data["default_journal_misc"]
        today = fields.Date.context_today(journal)
        tile_id = f"gl_account_{account.id}"

        def get_tiles():
            return {card["id"]: card for card in journal.get_account_dashboard_kpis()}

        self.assertNotIn(tile_id, get_tiles())
        account.show_gl_dashboard_tile = True
        self.assertIn(tile_id, get_tiles())
        expected = self.env["account.move.line"]
        for day, post, partner, amount in [
            (today, True, self.partner_a, 30),
            (today, True, self.env["res.partner"], -5),
            (today, False, self.partner_b, 40),
            (today + timedelta(days=1), True, self.partner_b, 60),
        ]:
            move = self.env["account.move"].create({
                "journal_id": journal.id,
                "date": day,
                "line_ids": [
                    Command.create({"name": "Tile balance", "account_id": account.id,
                                    "balance": -amount, "partner_id": partner.id}),
                    Command.create({"name": "Counterpart", "account_id": other.id,
                                    "balance": amount}),
                ],
            })
            if post:
                move._post(soft=False)
                if day == today:
                    expected |= move.line_ids.filtered(lambda line: line.account_id == account)

        tile = get_tiles()[tile_id]
        self.assertIn("25", tile["value"])
        self.assertTrue(tile["value"].endswith(" Cr"))
        action = tile["action_id"]
        lines = self.env[action["res_model"]].search(action["domain"])
        self.assertEqual(set(lines.ids), set(expected.ids))
        self.assertEqual(sum(lines.mapped("balance")), -25)
        self.assertTrue(action["context"]["search_default_group_by_partner"])
        account.show_gl_dashboard_tile = False
        self.assertNotIn(tile_id, get_tiles())
