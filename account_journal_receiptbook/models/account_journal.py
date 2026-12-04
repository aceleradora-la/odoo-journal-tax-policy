from odoo import fields, models


class AccountJournal(models.Model):
    _inherit = "account.journal"

    inbound_receiptbook_id = fields.Many2one(
        comodel_name="account.payment.receiptbook",
        string="Receipt Book",
        domain="[('partner_type', '=', 'customer'), "
        "('company_id', 'parent_of', company_id)]",
        check_company=True,
        help="Receipt book proposed on the customer payments (Receive) "
        "registered through this journal. It is only a default: the user can "
        "still change it by hand on the payment.",
    )
    outbound_receiptbook_id = fields.Many2one(
        comodel_name="account.payment.receiptbook",
        string="Payment Order Book",
        domain="[('partner_type', '=', 'supplier'), "
        "('company_id', 'parent_of', company_id)]",
        check_company=True,
        help="Payment order book proposed on the supplier payments (Send) "
        "registered through this journal. It is only a default: the user can "
        "still change it by hand on the payment.",
    )

    def _receiptbook_for_payment(self, payment):
        """Receipt book this journal maps for the given payment, if any.

        The relevant book depends on the direction of the payment:
        inbound (Receive) uses the receipt book, outbound (Send) uses the
        payment order book.
        """
        self.ensure_one()
        if payment.payment_type == "inbound":
            return self.inbound_receiptbook_id
        return self.outbound_receiptbook_id
