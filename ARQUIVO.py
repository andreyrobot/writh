nome = input("Digite seu nome cidadão😁: ")
email = input("Poderia me Afirmar Seu e-mail: ")

arquivo = open ("pessoa.txt" , "a")
arquivo.write(nome + " | " + email + "/n")
arquivo.close