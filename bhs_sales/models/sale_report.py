# -*- coding: utf-8 -*-

from odoo import fields, models

class SaleReport(models.Model):
    _inherit = "sale.report"

    validity_date = fields.Date('Expiration', readonly=True)
    eom_accumulation = fields.Date(string="EOM accumulation", help="End of Month Accumulation.", readonly=True)

    bhs_project_id = fields.Many2one(
        comodel_name='project.project', string="BHS Project", readonly=True)

    def _select_dict(self, table):
        return super()._select_dict(table) | {
            'validity_date': table.order_id.validity_date,
            'eom_accumulation': table.order_id.eom_accumulation,
            'bhs_project_id': table.bhs_project_id,
        }

    def _groupby_list(self, table):
        return super()._groupby_list(table) + [
            table.order_id.validity_date,
            table.order_id.eom_accumulation,
            table.bhs_project_id,
        ]

    def _read_group_orderby(self, table, order, groupby_terms):
        if self.env.context.get('order_by_eom_accumulation'):
            eom_group = next(
                (term for term in groupby_terms if term.startswith('eom_accumulation')),
                None,
            )
            if eom_group:
                order = f'{eom_group} desc'
        return super()._read_group_orderby(table, order, groupby_terms)

