# CS340 Capstone: Animal Shelter Outcomes Data Platform

## Project Overview

This project is a full-stack enhancement of an animal shelter outcomes data platform. The original system used MongoDB (NoSQL) and a basic web interface. The enhanced system migrates the data to a normalized PostgreSQL schema and provides a modern React single-page application (SPA) frontend, with an Express.js API backend.

## Key Enhancements

-   **Database Migration:** Data migrated from MongoDB (CSV export) to a normalized PostgreSQL schema.
-   **Schema Normalization:** The new schema uses foreign keys, constraints, and lookup tables for breeds, colors, animal types, sexes, outcome types, and subtypes.
-   **Advanced Queries:** The backend API uses SQL joins to return human-readable, relational data.
-   **API Development:** RESTful endpoints built with Express.js for all major entities, supporting both list and single-record queries.
-   **Environment Management:** Secure use of environment variables for database credentials and server configuration.
-   **Developer Experience:** Nodemon for backend hot-reloading, Vite for frontend development, and clear project structure.

## Project Structure

_Work in Progress_

## Database Schema

-   **animals**: Stores animal records, linked to types, breeds, colors, and sexes.
-   **animal_types, breeds, colors, sexes**: Lookup tables for normalization.
-   **outcomes**: Stores outcome events, linked to animals, outcome types, subtypes, and includes a JSONB location field.
-   **outcome_types, outcome_subtypes**: Lookup tables for outcome classification.

See `/docs/3_database/cs340capstone_ER_diagram.png` for an Entity-Relationship diagram providing a visual representation.

## Data Migration

-   The `db_import_script.py` script reads the CSV export and populates the normalized PostgreSQL schema, handling deduplication and foreign key mapping.
-   The script uses environment variables for database credentials, and is idempotent (safe to re-run).

## API Endpoints

-   `/animals` — List animals with readable fields (type, breed, color, sex)
-   `/animals/:animal_id` — Get a single animal by animal_id
-   `/outcomes` — List outcomes with readable fields (animal_id, outcome type/subtype, location)
-   `/animal_types`, `/breeds`, `/colors`, `/sexes`, `/outcome_types`, `/outcome_subtypes` — Lookup endpoints

## Running the Project

1. **Install dependencies:**

    npm install

2. **Set up your .env file in /server:**

    PORT=3000  
    DATABASE_URL=postgres://user:password@host:5432/database

3. **Create database schema**

    navigate to '/server' folder, and execute the following command:  
    psql -U &lt;username&gt; -d postgres -f migration.sql

4. **Run the migration (currently only for filename 'aac_shelter_outcomes'):**

    navigate to the 'server/db_imports/scripts' folder, and execute the following command:  
    python db_import_script.py

5. **Start the Express server**

    navigate to the project root, and execute the following command:
    npm run dev_server

6. **Testing Endpoints**

    Utilize Postman, Thunderclient, or your internet browser and enter the following URL with the endpoint desired (API endpoints mentioned above):

    http://localhost:3000/
