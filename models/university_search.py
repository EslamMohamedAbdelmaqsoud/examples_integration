import requests
from odoo import models, fields


class UniversitySearch(models.Model):
    _name = 'university.search'

    name = fields.Char('University Name')
    country = fields.Char('Country')
    website = fields.Char('Website')

    def cron_fetch_universities(self):
        # Fetch universities from the API and create records in the model
        res = requests.get("http://universities.hipolabs.com/search?country=Egypt", timeout=15)
        if res.status_code == 200:
            # Loop through the universities returned by the API and create records in the model
            for uni in res.json():
                # Check if the university already exists in the model to avoid duplicates
                if not self.search([('name', '=', uni.get('name'))]):
                    self.create({
                        'name': uni.get('name'),
                        'country': uni.get('country'),
                        'website': uni.get('web_pages')[0] if uni.get('web_pages') else ''
                    })
