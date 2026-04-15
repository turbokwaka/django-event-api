# Django Event API

A simple Django REST API for managing events.

## Overview

This project is a Django-based API for creating, managing, and registering for events.

## Requirements

- Docker

## Setup

1. Clone the repository
2. Create a `.env` file with the following variables:
   - `POSTGRES_PASSWORD`
   - `POSTGRES_USER`
   - `POSTGRES_DB`
   - `POSTGRES_PORT`
   - `APP_PORT`

3. Run the application:
   ```bash
   docker-compose up
   ```

The API will be available at `http://localhost:8000`

## Features

- Event management
- User registration for events
- PostgreSQL database

