import express from 'express';
import { pool, testConnection } from './db.js';
import 'dotenv/config';

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());

app.use((req, res, next) => {
    res.header('Access-Control-Allow-Origin', '*'); 
    res.header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE');
    res.header('Access-Control-Allow-Headers', 'Content-Type, Authorization');
    next();
});

app.get('/api/status', async (req, res) => {
    const isConnected = await testConnection();
    if (isConnected) {
        res.status(200).json({ status: 'ok', message: 'API e Conexão com MySQL ativas.' });
    } else {
        res.status(500).json({ status: 'error', message: 'API ativa, mas falha na conexão com MySQL.' });
    }
});

app.get('/api/usuarios', async (req, res) => {
    let connection;
    try {
        connection = await pool.getConnection();
        
        const [rows] = await connection.query('SELECT id, nome, email FROM usuarios LIMIT 10');
        
        res.status(200).json({ usuarios: rows });
    } catch (error) {
        console.error('Erro ao buscar usuários:', error);
        res.status(500).json({ error: 'Erro interno do servidor ao buscar dados.' });
    } finally {
        if (connection) connection.release();
    }
});

app.listen(PORT, () => {
    console.log(`Servidor Node.js rodando na porta ${PORT}`);
    console.log(`Acesse: http://localhost:${PORT}/api/status`);
});
