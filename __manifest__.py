{
    'name': 'Modoock Radiology Product',
    'version': '1.0',
    'summary': 'Isolate Radiology products and add radiology-specific fields',
    'description': 'This module adds a Radiologie tab to products and allows filtering by radiology products.',
    'category': 'Radiology',
    'author': 'Modoock',
    'depends': ['product'],
    'data': [
        'views/product_template_views.xml',
        'views/menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
