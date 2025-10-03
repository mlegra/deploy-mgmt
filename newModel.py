import sqlite3

DB_NAME = "deployments.db"

def create_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    # ---------------------------
    # Empresa que usa la app
    # ---------------------------
    c.execute('''
        CREATE TABLE IF NOT EXISTS companies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL
        )
    ''')

    # ---------------------------
    # Usuarios de cada empresa
    # ---------------------------
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_id INTEGER NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL, -- 'admin', 'release_manager', 'reportes'
            FOREIGN KEY (company_id) REFERENCES companies(id)
        )
    ''')

    # ---------------------------
    # Tenants asociados a una empresa
    # ---------------------------
    c.execute('''
        CREATE TABLE IF NOT EXISTS tenants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            FOREIGN KEY (company_id) REFERENCES companies(id)
        )
    ''')

    # ---------------------------
    # Soluciones
    # ---------------------------
    c.execute('''
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tenant_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            FOREIGN KEY (tenant_id) REFERENCES tenants(id)
        )
    ''')

    # ---------------------------
    # Productos
    # ---------------------------
    c.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            solution_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            FOREIGN KEY (solution_id) REFERENCES solutions(id)
        )
    ''')

    # ---------------------------
    # Features
    # ---------------------------
    c.execute('''
        CREATE TABLE IF NOT EXISTS features (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            repositorio TEXT,
            type TEXT,
            application TEXT,
            tenancy TEXT,
            master TEXT,
            UNIQUE(name, repositorio),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')

    # ---------------------------
    # Ambientes
    # ---------------------------
    c.execute('''
        CREATE TABLE IF NOT EXISTS environments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            description TEXT
        )
    ''')

    # ---------------------------
    # Despliegues
    # ---------------------------
    c.execute('''
        CREATE TABLE IF NOT EXISTS deployments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            feature_id INTEGER NOT NULL,
            environment_id INTEGER NOT NULL,
            estado TEXT NOT NULL,
            fecha TEXT NOT NULL,
            release_manager INTEGER NOT NULL,
            version INTEGER DEFAULT 1,
            FOREIGN KEY (feature_id) REFERENCES features(id),
            FOREIGN KEY (environment_id) REFERENCES environments(id),
            FOREIGN KEY (release_manager) REFERENCES users(id)
        )
    ''')

    conn.commit()
    conn.close()

