CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    content VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO messages (content) VALUES ('Primeira mensagem persistida.');
INSERT INTO messages (content) VALUES ('Dados criados na primeira execução do container.');
