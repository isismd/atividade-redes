import os 
import psycopg2
import time 

piadas = [
    "Por que o livro de matemática se suicidou? Porque tinha muitos problemas.",
    "O que o zero disse para o oito? Belo cinto!",
    "Por que o computador foi ao médico? Porque estava com um vírus.",
    "Qual é o animal mais antigo? A zebra, porque é preto e branco.",
    "Por que o coelho atravessou a estrada? Para ir ao shopping.",
    "O que o tomate foi fazer no banco? Tirar extrato.",
    "Por que o jacaré tirou o filho da escola? Porque ele réptil.",
    "O que o peixe falou para a peixa? Oi, tudo bem?",
    "Por que o pássaro não usa Facebook? Porque já tem Twitter.",
    "O que o chão falou para a mesa? Te vejo no chão.",
    "Por que o livro de história é tão triste? Porque ele tem muitas guerras.",
    "O que o café falou para o açúcar? Você é doce demais.",
    "O que o mar disse para a praia? Nada, ele só onda.",
    "Por que o computador foi ao terapeuta? Porque tinha muitos bytes emocionais.",
    "O que o tomate disse para o outro tomate? Não se preocupe, ketchup!",
    "O que o pato falou para a pata? Vem quack comigo.",
    "Por que o livro de receitas foi ao médico? Porque estava cheio de problemas de digestão.",
    "O que o sol falou para a lua? Você é tão cheia de fases.",
    "Por que o lápis foi ao médico? Porque estava sem ponta.",
    "O que o relógio falou para o despertador? Você é tão pontual.",
    "Por que o celular foi ao terapeuta? Porque estava com problemas de conexão.",
    "O que o espelho falou para a janela? Você reflete muito bem.",
    "Por que o carro foi ao mecânico? Porque estava com problemas de direção.",
    "O que o livro falou para a caneta? Você escreve tão bem.",
    "Por que o computador foi ao dentista? Porque estava com um byte doído.",
    "O que o lápis disse para o papel? Você é tão receptivo.",
    "Por que o peixe não gosta de matemática? Porque ele tem medo de ser pescado.",
    "O que o sol disse para a nuvem? Você está tão cinza hoje.",
    "Por que o gato não gosta de internet? Porque ele prefere navegar no mundo real.",
    "O que o pão falou para a manteiga? Você é tão espalhada.",
    "Por que o livro de ciências é tão interessante? Porque ele tem muitas reações químicas.",
    "Por que o robô foi ao psicólogo? Porque tinha parafuso solto!",
    "O que a pizza disse para o hambúrguer? Você não tem molho!",
    "Por que o sapo não paga imposto? Porque ele é isento!",
    "O que o dentista falou para o dente? Não se preocupe, isso não vai doer nada... em mim!",
]

def setup_database():
    """Tenta conectar ao banco de dados, cria a tabela e insere as piadas."""
    conn = None
    retries = 5
    while retries > 0:
        try:
            print("Tentando conectar ao banco de dados...")
            conn = psycopg2.connect(
                host=os.getenv("DB_HOST"),
                dbname=os.getenv("POSTGRES_DB"),
                user=os.getenv("POSTGRES_USER"),
                password=os.getenv("POSTGRES_PASSWORD")
            )
            print("Conexão Ok!")
            break  
        except psycopg2.OperationalError as e:
            retries -= 1
            print(f" Erro de conexão: {e}. Restam {retries} tentativas. Tentando novamente...")
            time.sleep(5)
    
    if conn is None:
        print("Falha ao conectar ao banco de dados após algumas tentativas. Encerrando o processo.")
        exit(1) 

    try:
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS piadas (
                id SERIAL PRIMARY KEY,
                texto TEXT NOT NULL
            );
        """)
        
        
        cursor.execute("SELECT COUNT(id) FROM piadas;")
        count = cursor.fetchone()[0]
        
        if count == 0:
            print("Tabela 'piadas' se encontra vazia. Inserindo dados...")
            for piada in piadas:
                cursor.execute("INSERT INTO piadas (texto) VALUES (%s);", (piada,))
            print("Piadas inseridas com sucesso.")
        else:
            print("Tabela 'piadas' já contém dados.")
        
        conn.commit()
        
    except Exception as e:
        print(f"Erro ao configurar o banco de dados: {e}")
    finally:
        if conn:
            cursor.close()
            conn.close()
            print("Conexão com o banco de dados fechada.")

if __name__ == "__main__":
    setup_database()