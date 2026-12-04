{
    "name": "Journal Receipt Book",
    "version": "18.0.1.0.0",
    "category": "Accounting/Accounting",
    "summary": "Map a receipt / payment order book per bank or cash journal",
    "author": "aceleradora.la",
    "website": "https://aceleradora.la",
    "license": "AGPL-3",
    # account_payment_pro_receiptbook (adhoc, repo ingadhoc/account-payment)
    # is what defines account.payment.receiptbook, the payment's
    # receiptbook_id field and its _compute_receiptbook. Rename this if your
    # installation provides the receipt books through a different module.
    "depends": ["account_payment_pro_receiptbook"],
    "data": [
        "views/account_journal_views.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
