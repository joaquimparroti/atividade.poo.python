class Aluno():
    def __init__ (self, nome, idade, curso, materia, ):
        self.nome = nome
        self.idade = idade
        self.curso = curso
        self.materia = materia

    def estudar(self):
        return f"{self.nome} que tem {self.idade} anos, está estudando no curso de {self.curso} "
    def realizar(self):
        return f"{self.nome} está realizando a prova de {self.materia} "    

aluno1 = Aluno("Joaquim", "16", "Ds", "geografia")

aluno2 = Aluno("João", "17", "Administração", "português")

aluno3 = Aluno("Nathan", "15", "Rh", "física")

aluno4 = Aluno("Maria", "18", "Jd", "história")

print(aluno1.estudar())
print(aluno1.realizar())

print(aluno2.estudar())
print(aluno2.realizar())

print(aluno3.estudar())
print(aluno3.realizar())

print(aluno4.estudar())
print(aluno4.realizar())
