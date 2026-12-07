# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html

from odoo import _, api, models
from odoo.exceptions import ValidationError


class PmsProperty(models.Model):
    _inherit = "pms.property"

    @api.constrains("journal_simplified_invoice_id")
    def _check_simplified_journal_not_used_by_pos(self):
        for prop in self.filtered("journal_simplified_invoice_id"):
            journal = prop.journal_simplified_invoice_id
            pos_configs = self.env["pos.config"].search(
                [
                    "|",
                    ("journal_id", "=", journal.id),
                    ("invoice_journal_id", "=", journal.id),
                ]
            )
            if pos_configs:
                raise ValidationError(
                    _(
                        "The PMS simplified invoice journal cannot be assigned "
                        "because it is already used by these POS configurations: "
                        "%s. Configure separate journals for the POS."
                    )
                    % ", ".join(pos_configs.mapped("display_name"))
                )
