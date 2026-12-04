{
    "name": "Journal Receipt Book",
    "version": "19.0.1.0.0",
    "category": "Accounting/Accounting",
    "summary": "Map a receipt / payment order book per bank or cash journal",
    "author": "aceleradora.la",
    "website": "https://aceleradora.la",
    "license": "AGPL-3",
    # account_payment_pro (adhoc) is what adds account.payment.receiptbook and
    # the payment's receiptbook_id / use_payment_pro / is_internal_transfer
    # fields. Rename this if your installation uses a different technical name.
    "depends": ["account_payment_pro"],
    "data": [
        "views/account_journal_views.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
