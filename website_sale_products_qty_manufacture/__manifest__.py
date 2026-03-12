{
    "name": "Website Sale Product Qty Manufacture",
    "version": "16.0.1.0.0",
    "category": "Website",
    "author": "Grupo Hernández S.U.R.L",
    "website": "https://www.grupohernandez.cu",
    "license": "LGPL-3",
    "installable": True,
    "depends": [
        "products_qty_manufacture",
        "website",
        "website_sale",
        "website_sale_stock",
    ],
    "summary": "Adds manufacturable BoM quantity to available stock on website",
    "description": """
Website Sale Product Qty Manufacture
====================================

This module extends the website e-commerce stock availability by adding the
manufacturable quantity (calculated from BoM component stock) to the product's
free quantity. Customers always see the total units they can actually get:
already in stock PLUS units that can be immediately manufactured.

Features
--------
* Sums BOM-manufacturable quantity into the available quantity on product pages
* Customers never see artificially low stock due to in-stock components
* Applies to both website product pages and shopping cart availability checks
* Supports product variants and single-variant templates
* Works per warehouse
    """,
    "data": [
        # No data files needed for this module
    ],
    "images": [
        "static/description/banner.png",
    ],
}
