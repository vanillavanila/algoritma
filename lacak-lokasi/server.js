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

const TARGET_LAT = -8.5833;
const TARGET_LON = 116.11167;
const MAX_RADIUS_METER = 150;
const MAX_SPEED_MPS = 45;

let tableReady = false;

async function ensureTable() {
    if (tableReady) return;
    await db.execute(`
        CREATE TABLE IF NOT EXISTS riwayat_lokasi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            accuracy REAL,
            recorded_at TEXT NOT NULL,
            jarak_target_m REAL,
            di_dalam_area INTEGER DEFAULT 0,
            risk_score INTEGER DEFAULT 0,
            is_suspicious INTEGER DEFAULT 0,
            flag_reason TEXT
        )
    `);
    tableReady = true;
}

function hitungJarakMeter(lat1, lon1, lat2, lon2){
    const R = 6371000;
    const toRad = (deg) => (deg * Math.PI) / 180;
    const dLat = toRad(lat2 - lat1);
    const dLon = toRad(lon2 - lon1);
    const a =
        Math.sin(dLat / 2) ** 2 +
        Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2;
    return 2 * R * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
}

app.post("/api/simpan-lokasi", async (req, res) => {
    const { latitude, longitude, accuracy, waktu } = req.body || {};

    if (
        typeof latitude !== "number" ||
        typeof longitude !== "number" ||
        Number.isNaN(latitude) ||
        Number.isNaN(longitude) ||
        Math.abs(latitude) > 90 ||
        Math.abs(longitude) > 180
    ) {
        return res.status(400).json({ message: "Koordinat tidak valid" });
    }

    if (
        accuracy !== undefined &&
        accuracy !== null &&
        (typeof accuracy !== "number" || Number.isNaN(accuracy) || accuracy < 0)
    ) {
        return res.status(400).json({ message: "Nilai accuracy tidak valid" });
    }

    try {
        await ensureTable();

        const nowMs = Date.now();
        const parsedTime = waktu ? Date.parse(waktu) : nowMs;
        if (Number.isNaN(parsedTime)) {
            return res.status(400).json({ message: "Format waktu tidak valid" });
        }

        const recordedAt = waktu || new Date().toISOString();

        let riskScore = 0;
        const reasons = [];

        const jarakTargetM = hitungJarakMeter(latitude, longitude, TARGET_LAT, TARGET_LON);
        const diDalamArea = jarakTargetM <= MAX_RADIUS_METER ? 1 : 0;

        const selisihDetikServer = Math.abs(nowMs - parsedTime) / 1000;
        if (selisihDetikServer > 300) {
            riskScore += 20;
            reasons.push("SELISIH_WAKTU_SERVER");
        }

        if (typeof accuracy === "number") {
            if (accuracy === 0) {
                riskScore += 25;
                reasons.push("ACCURACY_NOL_PERSIS");
            } else if (accuracy > 200) {
                riskScore += 15;
                reasons.push("ACCURACY_TERLALU_LEBAR");
            }
        }

         const lastRow = await db.execute(`
            SELECT latitude, longitude, recorded_at
            FROM riwayat_lokasi
            ORDER BY id DESC
            LIMIT 1
        `);

        if (lastRow.rows.length > 0) {
            const prev = lastRow.rows[0];
            const prevTimeMs = Date.parse(prev.recorded_at);
            const selisihDetik = (parsedTime - prevTimeMs) / 1000;

            if (selisihDetik > 0) {
                const jarakPindahM = hitungJarakMeter(
                    Number(prev.latitude),
                    Number(prev.longitude),
                    latitude,
                    longitude
                );
                const kecepatanMps = jarakPindahM / selisihDetik;

                if (kecepatanMps > MAX_SPEED_MPS) {
                    riskScore += 50;
                    reasons.push("KECEPATAN_TIDAK_WAJAR");
                }
            }
        }

        const isSuspicious = riskScore >= 50 ? 1 : 0;
        const flagReason = reasons.length > 0 ? reasons.join(", ") : null;


         const result = await db.execute({
            sql: `
                INSERT INTO riwayat_lokasi (
                    latitude, longitude, accuracy, recorded_at,
                    jarak_target_m, di_dalam_area, risk_score, is_suspicious, flag_reason
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            `,
            args: [
                latitude,
                longitude,
                accuracy ?? null,
                recordedAt,
                Math.round(jarakTargetM),
                diDalamArea,
                riskScore,
                isSuspicious,
                flagReason,
            ],
        });

        res.status(201).json({
            message: "Lokasi berhasil diproses dan disimpan ke Turso (SQLite)",
            id: Number(result.lastInsertRowid),
            verifikasi: {
                jarakTargetMeter: Math.round(jarakTargetM),
                diDalamArea: Boolean(diDalamArea),
                riskScore,
                isSuspicious: Boolean(isSuspicious),
                reasons,
            },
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