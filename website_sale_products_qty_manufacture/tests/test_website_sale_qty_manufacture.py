from odoo.tests.common import TransactionCase


class TestWebsiteSaleQtyManufacture(TransactionCase):
    """Test module: Website Sale Product Qty Manufacture"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        # Create test products
        cls.product_tmpl = cls.env["product.template"].create(
            {
                "name": "Test Product Template",
                "type": "product",
            }
        )

        cls.product = cls.product_tmpl.product_variant_ids[0]

        # Create component products
        cls.component1 = cls.env["product.product"].create(
            {
                "name": "Component 1",
                "type": "product",
                "default_code": "COMP1",
            }
        )

        cls.component2 = cls.env["product.product"].create(
            {
                "name": "Component 2",
                "type": "product",
                "default_code": "COMP2",
            }
        )

    def test_combination_info_without_context(self):
        """Test _get_combination_info without website_sale_stock context"""
        result = self.product_tmpl._get_combination_info(product_id=self.product.id)
        # Should return standard combination info without manufacturing qty
        self.assertIn("free_qty", result)
        self.assertIn("product_id", result)

    def test_product_template_inheritance(self):
        """Test that product template model exists and can be instantiated"""
        self.assertIsNotNone(self.product_tmpl)
        self.assertEqual(self.product_tmpl.name, "Test Product Template")

    def test_sale_order_inheritance(self):
        """Test that sale order model exists"""
        sale_order = self.env["sale.order"].create(
            {
                "partner_id": self.env.ref("base.partner_demo").id,
            }
        )
        self.assertIsNotNone(sale_order)
        self.assertTrue(hasattr(sale_order, "_get_cart_and_free_qty"))
