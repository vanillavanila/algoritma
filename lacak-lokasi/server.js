const path = require("path");
const express = require("express");
const { createClient } = require("@libsql/client");

const app = express();
app.use(express.json());

// Layani file statis di folder public (termasuk public/index.html)
app.use(express.static(path.join(__dirname, "public")));

// Koneksi ke database SQLite di Turso
const db = createClient({
    url: process.env.TURSO_DATABASE_URL,
    authToken: process.env.TURSO_AUTH_TOKEN,
});

let tableReady = false;

async function ensureTable() {
    if (tableReady) return;
    await db.execute(`
        CREATE TABLE IF NOT EXISTS riwayat_lokasi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            accuracy REAL,
            recorded_at TEXT NOT NULL
        )
    `);
    tableReady = true;
}

app.post("/api/simpan-lokasi", async (req, res) => {
    const { latitude, longitude, accuracy, waktu } = req.body || {};

    if (
        typeof latitude !== "number" ||
        typeof longitude !== "number" ||
        Number.isNaN(latitude) ||
        Number.isNaN(longitude)
    ) {
        return res.status(400).json({ message: "Koordinat tidak valid" });
    }

    try {
        await ensureTable();
        const recordedAt = waktu || new Date().toISOString();

        const result = await db.execute({
            sql: `
                INSERT INTO riwayat_lokasi (latitude, longitude, accuracy, recorded_at)
                VALUES (?, ?, ?, ?)
            `,
            args: [latitude, longitude, accuracy ?? null, recordedAt],
        });

        res.status(201).json({
            message: "Lokasi berhasil disimpan ke Turso (SQLite)",
            id: Number(result.lastInsertRowid),
        });
    } catch (err) {
        console.error(err);
        res.status(500).json({ message: "Gagal menyimpan lokasi ke database" });
    }
});

// Untuk dijalankan lokal saja (di Vercel akan memakai export app)
if (require.main === module) {
    const PORT = process.env.PORT || 3000;
    app.listen(PORT, () => console.log(`Server jalan di http://localhost:${PORT}`));
}

module.exports = app;