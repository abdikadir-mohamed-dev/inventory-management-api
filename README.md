# Inventory Management API

## Description

This project is a Flask REST API for managing inventory.

Features:

- View inventory
- Add products
- Update products
- Delete products
- Search products using OpenFoodFacts API
- CLI interface
- Unit tests

## Installation

Create virtual environment

python3 -m venv venv

Activate

source venv/bin/activate

Install

pip install -r requirements.txt

Run

python3 app.py

Run CLI

python3 cli.py

Run Tests

pytest

## API Endpoints

GET /inventory

GET /inventory/<id>

POST /inventory

PATCH /inventory/<id>

DELETE /inventory/<id>

GET /search/<barcode>