# Journal Visibility Control

**Flous Flow** — Odoo module to choose which accounting journals (الدفاتر)
each user can see. Part of the Flous Flow access-control product line
(companion of `flous_menu_visibility`).

## Features

- **Per-user journal access** — pick the journals to hide for each user.
- Configure from **either** side and it stays in sync:
  - User form → "Hidden Journals" page (admins only).
  - Journal form → "Restricted Users" page (admins only).
- **Real security (record rules), not just UI hiding**: a restricted user
  cannot read the journal, its journal entries (`account.move`) or their
  lines (`account.move.line`) — not through menus, reports, exports or API.
- Empty restriction = the user sees **every** journal.
- System administrators are never restricted.

## How it works

| Model              | Field                              | Description                          |
|--------------------|------------------------------------|--------------------------------------|
| `res.users`        | `hidden_journal_ids` (M2M → `account.journal`) | Journals hidden for the user |
| `account.journal`  | `restricted_user_ids` (M2M → `res.users`) | Users restricted from the journal |
| `account.journal`  | `ir.rule` `journal_visibility_rule` | Hides journals where the user is restricted |
| `account.move`     | `ir.rule` `move_visibility_rule`    | Hides entries of hidden journals     |
| `account.move.line`| `ir.rule` `move_line_visibility_rule` | Hides items of hidden journals    |

The two many2many fields share one relation table
(`flous_journal_visibility_rel`) with swapped columns, so Odoo keeps them in
sync natively.

The rules apply to internal users (`base.group_user`). Because admins are
never added to the restricted lists (the configuration UI is hidden for
them), they always see every journal. Changing a restriction clears the
`ir.rule` domain cache, so the change applies immediately.

## Configuration

1. **Settings → Users & Companies → Users**, open a user.
2. On the **Hidden Journals** page, add the journals to hide for that user.
3. Save. The user no longer sees the journal, its entries or its items
   (Accounting → Journal Entries / Journal Items, and all reports).

Alternatively, open **Accounting → Configuration → Journals**, and on the
**Restricted Users** page pick the users that must not see the journal.

## Installation

```bash
# from the Odoo source directory (installs the `account` dependency too)
./odoo-bin -c odoo.conf -d odoo18 -i flous_journal_visibility --stop-after-init
```

## Manual test checklist

- [ ] Module installs without errors (installs `account` too).
- [ ] User form shows the "Hidden Journals" page (admins only).
- [ ] Journal form shows the "Restricted Users" page (admins only).
- [ ] Hiding a journal from a user also shows the user on the journal form (and vice versa).
- [ ] The restricted user no longer sees the journal in Accounting.
- [ ] The restricted user cannot open journal entries / items of that journal.
- [ ] Other users still see the journal; the admin still sees everything.
- [ ] Removing the restriction restores access immediately.

## Automated tests

```bash
./odoo-bin -c odoo.conf -d odoo18 -u flous_journal_visibility --test-enable --stop-after-init
```

## Known limitations

- Restriction is enforced for **read**; users with journal write rights
  (managers) are trusted and not further limited by this module.
- The `account.move.line` rule uses a 3-level domain traversal
  (`move_id.journal_id.restricted_user_ids`); on very large move-line tables
  this adds a join to queries. If it ever becomes a bottleneck, a stored
  related `journal_id` on `account.move.line` can be added later.

## License

LGPL-3 — © 2026 Flous Flow. Original module, written from scratch by Flous
Flow. You may reuse it in your Odoo instances, including commercial
deployments, under the terms of the GNU Lesser General Public License v3.
