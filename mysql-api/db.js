import mysql from 'mysql2/promise';
import 'dotenv/config';

const dbConfig = {
    host: process.env.DB_HOST || 'localhost',
    user: process.env.DB_USER || 'caio',
    password: process.env.DB_PASSWORD || 'Jcwc9917.',
    database: process.env.DB_DATABASE || 'novo_horizonte_db',
    port: process.env.DB_PORT || 3306,
};

const pool = mysql.createPool(dbConfig);

async function testConnection() {
    try {
        const connection = await pool.getConnection();
        console.log('Conexão com o MySQL estabelecida com sucesso!');
        connection.release(); 
        return true;
    } catch (error) {
        console.error('Erro ao conectar com o MySQL:', error.message);
        console.error('Verifique se o MySQL está rodando e se as credenciais no arquivo .env estão corretas.');
        return false;
    }
}

export { pool, testConnection };

testConnection();
