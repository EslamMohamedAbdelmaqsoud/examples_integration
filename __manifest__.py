{
    'name': 'Simples Integration',
    'version': '17.1',
    'author': 'Eslam Mohamed Abdelmaqsoud',
    'depends': ['base', 'mail', ],
    'data': [
        'security/ir.model.access.csv',
        'views/base_menu.xml',
        'data/dog_breeds_cron_job_data.xml',
        'data/university_search_cron_job_data.xml',
        'data/television_search_cron_job_data.xml',
        'views/dog_breeds_view.xml',
        'views/pokemon_view.xml',
        'views/university_search_view.xml',
        'views/television_search_view.xml',
    ],
    'installable': True,
    'application': True,
}
