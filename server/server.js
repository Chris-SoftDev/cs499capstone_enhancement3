import express from "express";
import dotenv from "dotenv";
import cors from "cors";
import db from "./db.js";

dotenv.config({ path: "./server/.env" });

const port = process.env.PORT || 3000;
const app = express();

app.use(
    cors({
        origin: "*",
    })
);

app.use(express.json());

// Test endpoints for each table
// GET ALL animals
app.route("/animals").get(async (req, res) => {
    try {
        const data = await db.query(`
      SELECT 
        a.id,
        a.animal_id,
        a.name,
        a.date_of_birth,
        at.type AS animal_type,
        b.breed,
        c.color,
        s.sex
      FROM animals a
      LEFT JOIN animal_types at ON a.animal_type_id = at.id
      LEFT JOIN breeds b ON a.breed_id = b.id
      LEFT JOIN colors c ON a.color_id = c.id
      LEFT JOIN sexes s ON a.sex_id = s.id
      LIMIT 20
    `);
        res.status(200).json(data.rows);
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

app.route("/animal_types").get(async (req, res) => {
    try {
        const data = await db.query(`SELECT * FROM animal_types`);
        res.status(200).json(data.rows);
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

app.route("/breeds").get(async (req, res) => {
    try {
        const data = await db.query(`SELECT * FROM breeds`);
        res.status(200).json(data.rows);
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

app.route("/colors").get(async (req, res) => {
    try {
        const data = await db.query(`SELECT * FROM colors`);
        res.status(200).json(data.rows);
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

app.route("/sexes").get(async (req, res) => {
    try {
        const data = await db.query(`SELECT * FROM sexes`);
        res.status(200).json(data.rows);
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

// GET ALL outcomes
app.route("/outcomes").get(async (req, res) => {
    try {
        const data = await db.query(`
            SELECT 
                o.id,
                a.animal_id,
                ot.type AS outcome_type,
                ost.subtype AS outcome_subtype,
                o.datetime,
                o.age_upon_outcome,
                o.age_upon_outcome_in_weeks,
                o.location
            FROM outcomes o
            LEFT JOIN animals a ON o.animal_id = a.id
            LEFT JOIN outcome_types ot ON o.outcome_type_id = ot.id
            LEFT JOIN outcome_subtypes ost ON o.outcome_subtype_id = ost.id
            LIMIT 20
        `);
        // Parse location JSONB to object if needed
        const rows = data.rows.map((row) => ({
            ...row,
            location: row.location ?? null,
        }));
        res.status(200).json(rows);
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

app.route("/outcome_types").get(async (req, res) => {
    try {
        const data = await db.query(`SELECT * FROM outcome_types`);
        res.status(200).json(data.rows);
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

app.route("/outcome_subtypes").get(async (req, res) => {
    try {
        const data = await db.query(`SELECT * FROM outcome_subtypes`);
        res.status(200).json(data.rows);
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

// GET a single animal by animal_id
app.route("/animals/:animal_id").get(async (req, res) => {
    const { animal_id } = req.params;
    try {
        const data = await db.query(
            `
      SELECT 
        a.id,
        a.animal_id,
        a.name,
        a.date_of_birth,
        at.type AS animal_type,
        b.breed,
        c.color,
        s.sex
      FROM animals a
      LEFT JOIN animal_types at ON a.animal_type_id = at.id
      LEFT JOIN breeds b ON a.breed_id = b.id
      LEFT JOIN colors c ON a.color_id = c.id
      LEFT JOIN sexes s ON a.sex_id = s.id
      WHERE a.animal_id = $1
      `,
            [animal_id]
        );
        if (data.rows.length === 0) {
            res.status(404).json({ message: "Animal not found" });
        } else {
            res.status(200).json(data.rows[0]);
        }
    } catch (error) {
        res.status(500).json({ message: error.message });
    }
});

app.listen(port, () => {
    console.log(`Server listening on port: ${port}`);
});
