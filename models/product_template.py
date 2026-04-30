from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    is_radiology = fields.Boolean(string="Radiologie", default=False)
    radiology_type = fields.Selection([
        ('none', 'None'),
        ('examen', 'Examen'),
        ('contrast', 'Produit de Contraste'),
        ('garde', 'Garde'),
        ('remise', 'Remise')
    ], string="Type Radiologie", default='none')
    
    radiology_modality = fields.Selection([
        ('IRM', 'IRM'),
        ('SCANNER', 'SCANNER'),
        ('ECHOGRAPHIE', 'ECHOGRAPHIE'),
        ('MAMMOGRAPHIE', 'MAMMOGRAPHIE'),
        ('RADIO', 'RADIO'),
        ('OPACIFICATION', 'OPACIFICATION'),
        ('OTHER', 'OTHER')
    ], string="Modalité Radiologie")
