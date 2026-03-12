import logging

from odoo import models
from odoo.http import request

_logger = logging.getLogger(__name__)


class ProductTemplate(models.Model):
    """Extend product.template to include manufacturing quantities on website."""

    _inherit = "product.template"

    def _get_combination_info(
        self,
        combination=False,
        product_id=False,
        add_qty=1,
        pricelist=False,
        parent_combination=False,
        only_template=False,
    ):
        """
        Get combination information including manufacturing quantity.

        This method overrides the parent to include quantities that can
        be manufactured from BoM component stock in website e-commerce.

        :param combination: Product combination (optional)
        :param product_id: Product variant ID (optional)
        :param add_qty: Quantity to add (default: 1)
        :param pricelist: Pricelist context (optional)
        :param parent_combination: Parent combination (optional)
        :param only_template: Return only template info (optional)
        :return: Dictionary with combination info including manufacturing 'free_qty'
        """
        combination_info = super()._get_combination_info(
            combination=combination,
            product_id=product_id,
            add_qty=add_qty,
            pricelist=pricelist,
            parent_combination=parent_combination,
            only_template=only_template,
        )

        if not self.env.context.get("website_sale_stock_get_quantity"):
            return combination_info

        if combination_info["product_id"]:
            product = self.env["product.product"].browse(
                combination_info["product_id"]
            )
            website = self.env["website"].get_current_website()

            # Combine free_qty with qty_manufacture for total available qty
            warehouse_id = website._get_warehouse_available()
            product_ctx = product.with_context(warehouse=warehouse_id)

            free_qty = product_ctx.free_qty
            # Add manufacturing quantity if available
            if hasattr(product_ctx, "qty_bom_available_get"):
                free_qty += product_ctx.qty_bom_available_get()
            else:
                _logger.debug(
                    "Module 'products_qty_manufacture' not properly "
                    "installed or product %s has no BOM.", product.id
                )

            # Enhanced stock notification logic
            has_request = bool(request)
            has_stock_notification = (
                product._has_stock_notification(self.env.user.partner_id)
                or (
                    has_request
                    and product.id
                    in request.session.get(
                        "product_with_stock_notification_enabled", set()
                    )
                )
            )

            stock_notification_email = (
                request.session.get("stock_notification_email", "")
                if has_request
                else ""
            )

            combination_info.update(
                {
                    "free_qty": free_qty,
                    "product_type": product.type,
                    "product_template": self.id,
                    "available_threshold": self.available_threshold,
                    "cart_qty": product._get_cart_qty(website),
                    "uom_name": product.uom_id.name,
                    "allow_out_of_stock_order": self.allow_out_of_stock_order,
                    "show_availability": self.show_availability,
                    "out_of_stock_message": self.out_of_stock_message,
                    "has_stock_notification": has_stock_notification,
                    "stock_notification_email": stock_notification_email,
                }
            )
        else:
            product_template = self
            combination_info.update(
                {
                    "free_qty": 0,
                    "product_type": product_template.type,
                    "allow_out_of_stock_order": product_template.allow_out_of_stock_order,
                    "available_threshold": product_template.available_threshold,
                    "product_template": product_template.id,
                    "cart_qty": 0,
                }
            )

        return combination_info
