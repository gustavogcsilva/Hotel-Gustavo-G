class Hotel:
    
    def __init__(self, reservas, quartos):
        self.funcionarios = []
        self.reservas = reservas
        self.quartos = quartos
        
    def funcionario(self):
        novo_funcionario = {
            'nome_funcionario':  input('Digite o nome do funcionario: '),
            'funcao_funcionario':  input('Digite a função do funcionario: '),
            'salario_funcionario': float(input('Digite o salário do funcionário:'))
        }
        self.funcionarios.append(novo_funcionario)
        print('Funcionario cadastrado com sucesso.')
            
            
        
    def quartos_reserved(self):
        ocupados = 0
        
        while ocupados < 50:
            confirm = input('Você deseja adicionar reserva de quarto (sim/nao)')        
            if confirm.lower() == 'sim':
                ocupados += 1
                print(f'Numeros de quartos ocupados {ocupados}')
                if ocupados == 50:
                    print(f'Capacidade total de {ocupados} ocupados sem reservas no momento.')
            elif confirm.lower() == 'nao':
                print(f'Total de quartos reservados {ocupados}')
                break
            else:
                print('Digite a opção valida.')
        print(f'Numero de quartos disponíveis são {ocupados}')
                                

    def lista_funcionario(self):
        for funcionario in self.funcionarios:
            print(f'Nome: {funcionario['nome_funcionario']}, com o salario {funcionario['salario_funcionario']}, e com a função {funcionario['funcao_funcionario']} ')

guga_hoteis = Hotel('5', '201')
continuar = input('Deseja cadastrar funcionário: ')
while continuar:
    if continuar.lower() == 'sim':
        guga_hoteis.funcionario()
        cont = input('Deseja cadastrar outro funcionário: ')
        if cont.lower() == 'sim':
            guga_hoteis.funcionario
        elif cont.lower() == 'nao':
            break
    elif continuar.lower() == 'nao':
        break


confirm = input('Deseja reservar um quarto: ')
while confirm:
    if confirm.lower() == 'sim':
        guga_hoteis.quartos_reserved()
        print('Quarto reservado com sucesso!')
        confirm = input('Deseja reservar outro quarto:')
        if confirm.lower() == 'sim':
            print('Quarto reservado com sucesso!')
            guga_hoteis.quartos_reserved()
        elif confirm.lower() == 'nao':
            break
    elif confirm.lower() == 'nao':
        break


        
listar_todos_funcionario = input('deseja listar todos os funcionarios:(sim/nao) ')
if listar_todos_funcionario.lower() == 'sim':
    guga_hoteis.lista_funcionario()

