from odoo import api, models


class AccountPayment(models.Model):
    _inherit = "account.payment"

    @api.depends("journal_id")
    def _compute_receiptbook(self):
        """Let the journal propose its mapped receipt / payment order book.

        ``account_payment_pro_receiptbook`` already computes ``receiptbook_id``
        from the company and the partner type (it picks the first matching
        book and only when none is set). We extend that compute so the journal
        configured on the payment wins when it maps a book.

        Odoo accumulates the ``@api.depends`` of every method of this name in
        the MRO, so declaring ``journal_id`` here is additive: the upstream
        triggers (company_id, partner_type, is_internal_transfer) are kept and
        the field now also recomputes when the journal changes. That is what
        makes "pick a journal -> refresh the proposed book" work while leaving
        the value editable: a manual choice stays until a dependency changes.
        """
        super()._compute_receiptbook()
        for payment in self:
            if payment.is_internal_transfer or not payment.company_id.use_receiptbook:
                continue
            book = payment.journal_id._receiptbook_for_payment(payment)
            if book:
                payment.receiptbook_id = book
