from odoo import fields, models


class AccountAccount(models.Model):
    _inherit = "account.account"

    show_gl_dashboard_tile = fields.Boolean(
        string="Show Balance on Accounting Dashboard",
        company_dependent=True,
        help="Show the posted balance through today for the current company.",
    )
