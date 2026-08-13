# -*- coding: utf-8 -*-
# Copyright 2026 Flous Flow
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Journal Visibility Control',
    'version': '18.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Hide specific accounting journals from specific users.',
    'description': """
Journal Visibility Control
===========================
Choose which accounting journals (الدفاتر) each user can see.

* On the user form: select the journals to hide for that user.
* On the journal form: select the users restricted from that journal.
* Both sides share one relation table, so they stay in sync automatically.
* Enforced with real record rules: the user cannot read the journal, its
  journal entries (account.move) or their lines (account.move.line).
* Empty restriction = the user sees every journal.
* System administrators always see every journal.
""",
    'author': 'Flous Flow',
    'maintainer': 'Flous Flow',
    'depends': ['account', 'flous_menu_visibility'],
    'data': [
        'security/ir_rule.xml',
        'views/res_users_views.xml',
        'views/account_journal_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
    'auto_install': False,
    'application': False,
}
