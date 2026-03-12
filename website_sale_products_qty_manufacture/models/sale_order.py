from odoo import models


class SaleOrder(models.Model):
    """Extend sale.order to include manufacturing quantities in availability."""

    _inherit = "sale.order"

    def _get_cart_and_free_qty(self, line=None, product=None, **kwargs):
        """
        Get cart quantity and free quantity for given product or line's product.

        Includes manufacturing quantity from BoM component stock.

        Note: self.ensure_one()

        :param SaleOrderLine line: The optional line
        :param ProductProduct product: The optional product
        :return: Tuple of (cart_qty, free_qty)
        """
        self.ensure_one()
        if not line and not product:
            return 0, 0

        cart_qty = sum(
            self._get_common_product_lines(line, product, **kwargs).mapped(
                "product_uom_qty"
            )
        )

        product_to_check = product or line.product_id
        warehouse_id = self.warehouse_id.id

        # Calculate free quantity including manufacturing potential
        free_qty = product_to_check.with_context(warehouse=warehouse_id).free_qty

        # Add manufacturing quantity if available
        if hasattr(product_to_check, "qty_bom_available_get"):
            free_qty += product_to_check.with_context(
                warehouse=warehouse_id
            ).qty_bom_available_get()

        return cart_qty, free_qty
