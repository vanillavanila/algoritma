const path = require("path");
const express = require("express");
const Database = require("better-sqlite3");

const app = express();
app.use(express.json());

// Layani file statis di folder public (termasuk public/index.html)
app.use(express.static(path.join(__dirname, "public")));

// Buka atau buat file database SQLite
const db = new Database(path.join(__dirname, "lokasi.db"));

db.exec(`
    CREATE TABLE IF NOT EXISTS riwayat_lokasi (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        latitude REAL NOT NULL,
        longitude REAL NOT NULL,
        accuracy REAL,
        recorded_at TEXT NOT NULL
    )
`);

app.post("/api/simpan-lokasi", (req, res) => {
    const { latitude, longitude, accuracy, waktu } = req.body;

    if (
        typeof latitude !== "number" ||
        typeof longitude !== "number" ||
        Number.isNaN(latitude) ||
        Number.isNaN(longitude)
    ) {
        return res.status(400).json({ message: "Koordinat tidak valid" });
    }

    const recordedAt = waktu || new Date().toISOString();
    const stmt = db.prepare(`
        INSERT INTO riwayat_lokasi (latitude, longitude, accuracy, recorded_at)
        VALUES (?, ?, ?, ?)
    `);

    const info = stmt.run(latitude, longitude, accuracy ?? null, recordedAt);

    res.status(201).json({
        message: "Lokasi berhasil disimpan ke SQLite",
        id: info.lastInsertRowid
    });
});

app.listen(3000, () => console.log("Server jalan di http://localhost:3000"));