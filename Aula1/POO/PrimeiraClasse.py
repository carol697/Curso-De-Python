# nome = input ('Digite o nome: ')
# idade = input ('Digite a idade: ')

class Pessoa:
    def __init__ (self,nome,idade,profissao):
        self.nome = nome
        self.idade = idade
        self.profissao = profissao

    def apresentar (self):
        print (f'Olá, meu nome é {self.nome} e tenho {self.idade} anos.')

pessoa1 = Pessoa ("Carolina", 36,"Engenheira")
pessoa2 = Pessoa ("Raquel", 46,"Educadora Física")
pessoa3 = Pessoa ("Andressa", 29,"Atriz")
pessoa4 = Pessoa ("Talita", 44,"Socióloga")
pessoa5 = Pessoa ("Goretti", 68,"Dentista")

print (vars(pessoa1))

print (pessoa2.nome)