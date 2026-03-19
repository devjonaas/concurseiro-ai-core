🧠 ConcurseiroAI - Core (MVP)
O ConcurseiroAI é um sistema de repetição espaçada (SRS) desenvolvido em Python, focado em otimizar a memorização de conteúdos para concursos e provas técnicas. Este repositório contém o "motor" lógico que gerencia o aprendizado através do feedback do usuário.

🚀 Funcionalidades
Algoritmo de Flashcards: Lógica baseada em Fator de Facilidade e Intervalos Dinâmicos.

Programação Orientada a Objetos (POO): Estrutura modular utilizando classes para representar entidades de estudo.

Interface via Terminal: Interação direta e fluida com o estudante.

Tratamento de Erros: Sistema robusto com try/except para garantir que o programa não interrompa por entradas inválidas.

🛠️ Tecnologias Utilizadas
Linguagem: Python 3.10+

Paradigma: Orientação a Objetos (Classes, Métodos, Encapsulamento).

Conceitos: Repetição Espaçada, Lógica Condicional, Manipulação de Coleções.

📋 Como Executar
Certifique-se de ter o Python instalado em sua máquina.

Clone este repositório:

Bash
git clone https://github.com/seu-usuario/concurseiro-ai-core.git
Navegue até a pasta do projeto:

Bash
cd concurseiro-ai-core
Execute o programa:

Bash
python main.py
🧠 Lógica do Algoritmo
O sistema utiliza uma versão simplificada do algoritmo de repetição espaçada:

Acerto (Nota 4-5): O intervalo de revisão é multiplicado pelo fator de facilidade (2.5x).

Erro ou Dificuldade (Nota 0-3): O intervalo é resetado para 1 dia, priorizando a re-memorização imediata.

🎯 Próximos Passos
[ ] Implementar persistência de dados (Salvar progresso em JSON/SQLite).

[ ] Criar interface gráfica (Web ou Desktop).

[ ] Integração com IA para geração automática de perguntas a partir de PDFs.

Desenvolvido por Carlos Jonas Focado em construir ferramentas que potencializam o conhecimento.