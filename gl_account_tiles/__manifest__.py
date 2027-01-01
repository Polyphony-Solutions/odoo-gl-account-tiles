{
    "name": "GL Account Tiles",
    "version": "20.0.1.0.1",
    "summary": "Pin general ledger balances to the Accounting dashboard",
    "category": "Accounting/Accounting",
    "author": "Polyphony Solutions",
    "website": "https://polyphony.solutions/",
    "license": "LGPL-3",
    "depends": ["account"],
    "data": ["views/account_account.xml"],
    "assets": {"web.assets_backend": ["gl_account_tiles/static/src/dashboard.scss"]},
    "application": True,
    "installable": True,
}
