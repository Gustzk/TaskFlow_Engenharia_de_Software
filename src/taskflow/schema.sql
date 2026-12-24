CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL CHECK (length(trim(titulo)) BETWEEN 1 AND 100),
    descricao TEXT NOT NULL DEFAULT '' CHECK (length(descricao) <= 500),
    status TEXT NOT NULL DEFAULT 'a_fazer'
        CHECK (status IN ('a_fazer', 'em_progresso', 'concluida'))
);
