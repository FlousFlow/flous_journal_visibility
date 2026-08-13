# -*- coding: utf-8 -*-
# Copyright 2026 Flous Flow
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl.html).

from odoo import fields, models


class ResUsers(models.Model):
    """Let administrators hide specific accounting journals per user.

    ``hidden_journal_ids`` and ``account.journal.restricted_user_ids`` point
    to the same relation table (``flous_journal_visibility_rel``) with
    swapped columns, so Odoo keeps both sides in sync natively.
    """

    _inherit = 'res.users'

    hidden_journal_ids = fields.Many2many(
        'account.journal',
        relation='flous_journal_visibility_rel',
        column1='user_id',
        column2='journal_id',
        string='Hidden Journals',
        groups='base.group_system',
        help="Journals hidden from this user. An empty list means the user "
             "sees every journal. System administrators always see all "
             "journals.",
    )

    def write(self, vals):
        res = super().write(vals)
        if 'hidden_journal_ids' in vals:
            # ir.rule domains are cached per user (uid). Invalidate the
            # registry cache so the new restrictions apply immediately.
            self.env.registry.clear_cache()
            # Defense in depth: the administrator is never restricted.
            if not self.env.context.get('flous_skip_admin_guard'):
                admin = self.env.ref('base.user_admin')
                if admin in self:
                    admin.with_context(flous_skip_admin_guard=True).sudo().write(
                        {'hidden_journal_ids': [(5, 0, 0)]})
        return res
