import requests
from odoo import models, fields


class TelevisionSearch(models.Model):
    _name = 'television.search'

    show_id = fields.Integer('Show ID')
    name = fields.Char('Show Name')
    language = fields.Char('Language')
    genres = fields.Char('Genres')
    rating = fields.Float('Rating')

    def cron_fetch_shows(self):

        res = requests.get("https://api.tvmaze.com/search/shows?q=comedy", timeout=12)
        if res.status_code == 200:
            for item in res.json():
                show = item.get('show', {})
                existing = self.search([('show_id', '=', show.get('id'))], limit=1)

                genres_list = show.get('genres', [])
                genres_str = ", ".join(genres_list) if genres_list else 'N/A'

                vals = {
                    'show_id': show.get('id'),
                    'name': show.get('name'),
                    'language': show.get('language'),
                    'genres': genres_str,
                    'rating': show.get('rating', {}).get('average') or 0.0,
                }

                if existing:
                    existing.write(vals)
                else:
                    self.create(vals)
