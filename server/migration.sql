DROP DATABASE IF EXISTS cs340capstone;

CREATE DATABASE cs340capstone;

DROP TABLE IF EXISTS animals, animal_types, breeds, colors, sexes, outcomes, outcome_types, outcome_subtypes;

CREATE TABLE animal_types (
    id SERIAL PRIMARY KEY,
    type VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE breeds (
    id SERIAL PRIMARY KEY,
    breed VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE colors (
    id SERIAL PRIMARY KEY,
    color VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE sexes (
    id SERIAL PRIMARY KEY,
    sex VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE animals (
    id SERIAL PRIMARY KEY,
    animal_id VARCHAR UNIQUE NOT NULL,
    name VARCHAR(100),
    date_of_birth DATE,
    animal_type_id INTEGER,
    breed_id INTEGER,
    color_id INTEGER,
    sex_id INTEGER,
    CONSTRAINT fk_animals_types FOREIGN KEY(animal_type_id) REFERENCES animal_types(id),
    CONSTRAINT fk_animals_breeds FOREIGN KEY(breed_id) REFERENCES breeds(id),
    CONSTRAINT fk_animals_colors FOREIGN KEY(color_id) REFERENCES colors(id),
    CONSTRAINT fk_animals_sexes FOREIGN KEY(sex_id) REFERENCES sexes(id)
);

CREATE TABLE outcome_types (
    id SERIAL PRIMARY KEY,
    type VARCHAR(50) UNIQUE NOT NULL
);

CREATE TABLE outcome_subtypes (
    id SERIAL PRIMARY KEY,
    subtype VARCHAR(50) UNIQUE
);

CREATE TABLE outcomes (
    id SERIAL PRIMARY KEY,
    animal_id INTEGER,
    outcome_type_id INTEGER ,
    outcome_subtype_id INTEGER,
    datetime TIMESTAMP,
    age_upon_outcome VARCHAR(50),
    age_upon_outcome_in_weeks DECIMAL(6,2),
    location JSONB,
    CONSTRAINT fk_animal FOREIGN KEY(animal_id) REFERENCES animals(id),
    CONSTRAINT fk_animal_outcome_types FOREIGN KEY(outcome_type_id) REFERENCES outcome_types(id),
    CONSTRAINT fk_animal_outcome_subtypes FOREIGN KEY(outcome_subtype_id) REFERENCES outcome_subtypes(id)
);