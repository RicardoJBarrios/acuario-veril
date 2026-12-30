PRAGMA foreign_keys = ON;

CREATE TABLE operacion (
    fecha TEXT PRIMARY KEY,
    titulo TEXT NOT NULL,
    diario TEXT NOT NULL,
    ancla TEXT NOT NULL,
    texto TEXT NOT NULL
) WITHOUT ROWID;

CREATE TABLE medicion (
    id TEXT PRIMARY KEY,
    fecha TEXT NOT NULL REFERENCES operacion(fecha),
    hora TEXT,
    zona_horaria TEXT,
    magnitud TEXT NOT NULL,
    muestra TEXT,
    momento TEXT,
    instrumento TEXT,
    procedencia TEXT NOT NULL CHECK (procedencia IN ('diario', 'HA', 'estimacion')),
    resultado_literal TEXT NOT NULL,
    unidad TEXT,
    valor REAL,
    minimo REAL,
    maximo REAL,
    calificador TEXT NOT NULL,
    jeringa_literal TEXT,
    evidencia TEXT NOT NULL,
    linea INTEGER NOT NULL,
    contexto TEXT
) WITHOUT ROWID;

CREATE INDEX medicion_serie ON medicion (magnitud, muestra, fecha, hora);
CREATE INDEX medicion_operacion ON medicion (fecha, linea);
CREATE INDEX medicion_instrumento ON medicion (instrumento, fecha);
CREATE VIEW historico AS
    SELECT m.*, o.diario || '#' || o.ancla AS fuente
    FROM medicion m JOIN operacion o USING (fecha);
