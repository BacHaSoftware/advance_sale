from datetime import date
from unittest.mock import patch

from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSalesEOM(TransactionCase):
    def test_early_january_defaults_to_previous_december(self):
        with patch('odoo.addons.bhs_sales.models.sale_order.fields.Date.today', return_value=date(2027, 1, 3)):
            self.assertEqual(self.env['sale.order']._get_default_date(), date(2026, 12, 15))

    def test_sale_report_exposes_eom_and_project(self):
        partner = self.env['res.partner'].create({'name': 'Market Sales Customer'})
        project = self.env['project.project'].create({'name': 'Market Sales Project'})
        product = self.env['product.product'].create({'name': 'Market Sales Product'})
        order = self.env['sale.order'].create({
            'partner_id': partner.id,
            'eom_accumulation': date(2026, 12, 15),
            'order_line': [(0, 0, {
                'product_id': product.id, 'product_uom_qty': 2,
                'price_unit': 100, 'bhs_project_id': project.id,
            })],
        })
        order.action_confirm()
        report = self.env['sale.report'].search([('name', '=', order.name)], limit=1)
        self.assertTrue(report)
        self.assertEqual(report.eom_accumulation, date(2026, 12, 15))
        self.assertEqual(report.bhs_project_id, project)
