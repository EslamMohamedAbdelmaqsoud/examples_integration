# Simples Integration

Simples Integration is an Odoo module that integrates with external services to manage dog breeds and Pokémon data.

## Features

- **Dog Breeds Management**: Track and manage dog breed information
- **Pokémon Sync**: Synchronize and manage Pokémon data
- **Scheduled Jobs**: Automated data synchronization using Odoo cron jobs

## Installation

1. Place this module in your Odoo addons directory
2. Update the app list in Odoo
3. Install the "Simples Integration" module

## Usage

### Dog Breeds
- Access the dog breeds module from the menu
- View, create, and manage dog breed records

### Pokémon Sync
- Access the Pokémon menu
- Sync data with external Pokémon APIs
- View synchronized Pokémon records

## Module Structure

```
simples_integration/
├── __init__.py
├── __manifest__.py
├── controllers/
│   └── __init__.py
├── models/
│   ├── __init__.py
│   ├── dog_breeds.py
│   └── pokemon_sync.py
├── views/
│   ├── base_menu.xml
│   ├── dog_breeds_view.xml
│   └── pokemon_view.xml
├── data/
│   └── ir_cron_data.xml
└── security/
    └── ir.model.access.csv
```

## Configuration

Scheduled jobs are configured in `data/ir_cron_data.xml`. Modify the cron job frequency as needed.

## Author

Eslam Mohamed Abdelmaqsoud

## License

This module is part of the Odoo ecosystem and follows Odoo's licensing terms.

