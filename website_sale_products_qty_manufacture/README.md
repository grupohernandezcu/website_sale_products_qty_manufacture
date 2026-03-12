# Website Sale Product Qty Manufacture

Display manufacturing quantity based on BoM in website store

## Overview

This module integrates the manufacturing quantity calculation into the website e-commerce module. It displays how many finished units can be manufactured from current Bill of Materials (BoM) component stock on product pages.

## Features

- ✅ Display manufacturable quantity on website product pages
- ✅ Calculate available quantity including BoM-based manufacturing potential
- ✅ Integrates with website shopping cart
- ✅ Supports both product variants and single-variant templates
- ✅ Real-time stock calculation from component inventory
- ✅ Works with warehouse selection

## Main Use Cases

1. **Manufacturing E-commerce**: Show customers how many units can be produced with current component stock
2. **Make-to-Order Scenarios**: Display available quantity including potential manufacturing
3. **Smart Stock Forecasting**: Include BOM manufacturing potential in stock calculations
4. **Multi-warehouse Support**: Calculate manufacturing capability per warehouse

## Installation

1. Install this module in your Odoo installation
2. Ensure dependencies are installed:
   - `products_qty_manufacture` - Core manufacturing quantity calculation
   - `website_sale` - E-commerce functionality
   - `website_sale_stock` - Stock management on website

## Technical Details

### Modified Models

#### product.template
Overrides `_get_combination_info()` method to:
- Combine free stock quantity with BoM-available manufacturing quantity
- Include stock notification status
- Return product availability information for website display

#### sale.order
Extends `_get_cart_and_free_qty()` method to:
- Incorporate BoM-available manufacturing quantity in free quantity calculation
- Support warehouse-specific calculations
- Maintain cart quantity accuracy

## Configuration

### Requirements

- Odoo 16.0+
- Module `products_qty_manufacture` must be installed
- Website module activated

### Operation

Once installed, the module operates automatically:
1. Updates product availability calculations on website pages
2. Includes BOM-manufacturing potential in stock calculations
3. Works transparently with existing website e-commerce workflows

## Compatibility

- **Odoo Version**: 16.0
- **License**: LGPL-3
- **Supported Databases**: PostgreSQL 12+

## Author

**Grupo Hernández S.U.R.L**
- Website: https://www.grupohernandez.cu
- Location: Cuba

## Support & Contributions

For issues, bug reports, or feature requests, please contact the development team.

## License

Licensed under LGPL-3. See LICENSE file for details.
