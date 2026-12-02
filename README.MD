# Sistema de Gerenciamento — Clínica Estética

## Descrição do Software
Sistema desenvolvido em Python para gerenciar o dia a dia de uma clínica estética, contemplando o controle de pacientes, procedimentos estéticos e agendamentos.

## Objetivos
Aplicar conceitos de lógica de programação, estruturas de dados em memória (listas), modularização com funções/módulos e fluxo colaborativo no GitHub (utilizando branches, commits e Pull Requests) para solucionar o problema de organização de atendimentos de uma clínica estética.


## Funcionalidades e Regras de Negócio
- **Pacientes:** cadastro, consulta, alteração e exclusão, com validação de campos obrigatórios e prevenção de duplicidade.
- **Procedimentos:** cadastro, consulta, alteração e exclusão, com controle de status ativo/inativo, duração e valor.
- **Agendamentos:** agendamento vinculando paciente e procedimento, consulta, alteração de status/horário e cancelamento/exclusão, impedindo procedimentos inativos ou conflitos de mesmo dia e horário.
- **Armazenamento:** dados mantidos exclusivamente em listas na memória durante a execução do programa (sem uso de arquivos ou banco de dados).

## Organização do Projeto
- `main.py`: ponto de entrada e menus de navegação no terminal.
- `validacoes.py`: validações de entradas, datas/horários e regras comuns.
- `pacientes.py`: gestão da lista de pacientes e operações CRUD.
- `procedimentos.py`: gestão da lista de procedimentos e operações CRUD.
- `agendamentos.py`: gestão da lista de agendamentos, conflitos e resumos.


## prompts enviados a IA

- Prompt1: Crie um main.py em Python para um sistema de clínica estética funcionando exclusivamente no terminal (input() e print()), armazenando dados apenas em listas na memória, com menus para pacientes, procedimentos, agendamentos e resumo geral.

- Prompt2: Separe o código do sistema da clínica estética em módulos em Python (validacoes.py, pacientes.py, procedimentos.py, agendamentos.py e main.py), mantendo os dados em listas na memória, implementando CRUD nas entidades e regras de bloqueio para duplicidade de CPF, procedimento inativo e conflito de horário.

- Prompt3: Melhore o módulo agendamentos.py para verificar as alergias ou restrições estéticas cadastradas do paciente no momento do agendamento, exibindo um alerta no terminal e pedindo confirmação antes de concluir o registro.
