import secrets
import string

def gerar_senhas(tamanho=16, letras=True, numero=True, simbolo=True):
   caracteres = ""
   if letras:
       caracteres += string.ascii_letters
   if numero:
       caracteres += string.digits
   if simbolo:
       caracteres += string.punctuation    

   if not caracteres:
        raise ValueError("Pelo menos um tipo de caractere deve ser selecionado.")   
   senha = ''.join(secrets.choice(caracteres) for _ in range(tamanho))
   return senha
if __name__ == "__main__":
    print(gerar_senhas(tamanho=20))