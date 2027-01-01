from odoo import api, fields, models
from odoo.tools.misc import formatLang


class AccountJournal(models.Model):
    _inherit = "account.journal"

    @api.model
    def get_account_dashboard_kpis(self):
        cards = super().get_account_dashboard_kpis()
        if not cards:
            return cards

        company = self.env.company
        accounts = self.env["account.account"].search([
            ("company_ids", "in", [company.id]),
            ("show_gl_dashboard_tile", "=", True),
        ])
        if not accounts:
            return cards

        scope = [
            ("company_id", "=", company.id),
            ("parent_state", "=", "posted"),
            ("date", "<=", fields.Date.to_string(fields.Date.context_today(self))),
        ]
        totals = dict(self.env["account.move.line"]._read_group(
            scope + [("account_id", "in", accounts.ids)],
            ["account_id"], ["balance:sum"],
        ))
        currency = company.currency_id
        list_view = self.env.ref("account.view_move_line_tree")
        for account in accounts:
            balance = currency.round(totals.get(account, 0.0))
            amount = formatLang(self.env, abs(balance), currency_obj=currency)
            if balance < 0:
                amount = self.env._("%(amount)s Cr", amount=amount)
            elif balance > 0:
                amount = self.env._("%(amount)s Dr", amount=amount)
            cards.append({
                "id": f"gl_account_{account.id}",
                "name": account.name,
                "value": amount,
                "action_id": {
                    "type": "ir.actions.act_window",
                    "name": account.display_name,
                    "res_model": "account.move.line",
                    "views": [(list_view.id, "list"), (False, "form")],
                    "domain": scope + [("account_id", "=", account.id)],
                    "context": {"search_default_group_by_partner": 1, "create": False},
                },
            })
        return cards
