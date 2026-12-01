from datetime import datetime
agora = datetime.now()

def logging(mensagem):
    print(f"{agora} - {mensagem}")