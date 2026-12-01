import sqlite3 as sql

conn = sql.connect("marquei__2_0.db")

def cria_funcionario(ds_nome, dt_nascimento):
    ds_nome = ds_nome
    dt_nascimento = dt_nascimento

    conn.execute("""
        INSERT INTO pessoa (ds_nome, dt_nascimento, fg_ativo, dh_inclusao, dh_alteracao)
        VALUES (?, ?, 1, date('now'), date('now'));
    """),
    (ds_nome, dt_nascimento)

    conn.commit()
    conn.close()