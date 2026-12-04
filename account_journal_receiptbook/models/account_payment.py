from odoo import api, models


class AccountPayment(models.Model):
    _inherit = "account.payment"

    def _apply_journal_receiptbook(self):
        """Set the receipt book mapped by the journal as the default.

        It only acts on draft payments and never on internal transfers, which
        is exactly when the ``receiptbook_id`` field is editable and relevant.
        The value is treated as a default: it is refreshed whenever the
        journal (or the payment type) changes, but nothing forces it back
        afterwards, so the user is free to pick another book by hand.
        """
        for payment in self:
            if payment.state != "draft" or payment.is_internal_transfer:
                continue
            if not payment.journal_id:
                continue
            book = payment.journal_id._receiptbook_for_payment(payment)
            if book:
                payment.receiptbook_id = book

    @api.onchange("journal_id", "payment_type")
    def _onchange_journal_receiptbook(self):
        # Interactive path: picking a journal (or switching Send/Receive)
        # always refreshes the proposed book, even if one was already set.
        self._apply_journal_receiptbook()

    @api.model_create_multi
    def create(self, vals_list):
        payments = super().create(vals_list)
        # On creation only fill in the book when none was provided, so an
        # explicit receiptbook_id (e.g. from an import or server code) wins.
        payments.filtered(
            lambda payment: not payment.receiptbook_id
        )._apply_journal_receiptbook()
        return payments

    def write(self, vals):
        res = super().write(vals)
        # Refresh the default when the journal or the direction changes, but
        # respect an explicit receiptbook_id written in the same call.
        if (
            "journal_id" in vals or "payment_type" in vals
        ) and "receiptbook_id" not in vals:
            self._apply_journal_receiptbook()
        return res
