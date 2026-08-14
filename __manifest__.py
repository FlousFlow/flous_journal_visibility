# -*- coding: utf-8 -*-
# Copyright 2026 Flous Flow
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Journal Visibility Control',
    'version': '18.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Hide specific accounting journals from specific users.',
    'description': """
<section class="oe_container">
<div class="oe_row oe_spaced">
<h2 class="oe_slogan">Journal Visibility per User</h2>
<p class="oe_mt32">
Hide specific accounting journals from specific users. Restricted
users cannot see the journal, its moves, or its move lines.
System administrators always see every journal.
</p>
</div>
</section>

<section class="oe_container oe_dark">
<div class="oe_row oe_spaced">
<h3 class="oe_slogan">Configure from the user form</h3>
<div class="oe_span6">
<img class="oe_picture oe_screenshot" src="screenshot_1_hidden_journals.png"/>
</div>
<div class="oe_span6">
<p class="oe_mt32">
Administrators pick the hidden journals on the user's
"Hidden Journals" page. An empty list means the user sees
every journal.
</p>
</div>
</div>
</section>

<section class="oe_container">
<div class="oe_row oe_spaced">
<h3 class="oe_slogan">Or from the journal itself</h3>
<div class="oe_span6">
<img class="oe_picture oe_screenshot" src="screenshot_2_journal_restricted_users.png"/>
</div>
<div class="oe_span6">
<p class="oe_mt32">
Use the journal's "Restricted Users" tab. Both sides stay in
sync natively. Restrictions are enforced with real record rules
on account.journal, account.move and account.move.line.
</p>
</div>
</div>
</section>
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
