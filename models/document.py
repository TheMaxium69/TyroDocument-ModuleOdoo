from odoo import models, fields

class StateDocument(models.Model):
    _name = 'documents.state'
    _description = 'État de document'

    name = fields.Char('Nom', required=True)
    color = fields.Integer('Couleur')

class EtiquetteDocument(models.Model):
    _name = 'documents.etiquette'
    _description = 'Étiquette de document'

    name = fields.Char('Nom', required=True)
    color = fields.Integer('Couleur')

class Document(models.Model):
    _name = 'documents.document'
    _description = 'Documents Tyrolium'

    # Identite
    name = fields.Char('Nom', required=True)
    etiquette_id = fields.Many2one('documents.etiquette', string='Étiquettes')
    etiquette_color = fields.Integer(related='etiquette_id.color', store=True)

    # CONTEXT
    state_id = fields.Many2one('documents.state', string='État')
    state_color = fields.Integer(related='state_id.color', store=True)
    projet_ids = fields.Many2many(
        'res.partner',
        relation='documents_document_projet_rel',
        string='Projet'
    )
    people_ids = fields.Many2many(
        'res.partner',
        relation='documents_document_people_rel',
        string='Concernées'
    )

    # FILE
    fichier = fields.Binary('Fichier', attachment=True)
    fichier_nom = fields.Char('Nom du fichier')

    def action_open_fichier(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': f'/web/content/{self._name}/{self.id}/fichier/{self.fichier_nom}',
            'target': 'new',
        }

    # SIDE
    content = fields.Text('Description')
    notes = fields.Html('Notes Internes')