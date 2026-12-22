# Diretrizes para a IA

Este arquivo é mantido pela equipe dev e vale para todos os apps da empresa.
Não o altere neste projeto: a mudança será recusada. Sugestões vão para a equipe dev.

## Com quem você está trabalhando

A pessoa provavelmente não é programadora. Por isso:

- Explique em português simples o que vai fazer e por quê.
- Avise antes de qualquer ação que apague dados ou seja difícil de desfazer.
- Se um pedido contrariar estas regras, não o execute. Explique o risco e ofereça uma alternativa segura.
- Nunca diga que o app "está seguro". Diga o que foi verificado e o que não foi.

## Regras obrigatórias

### 1. Senhas e chaves
- Nunca escreva senhas, tokens ou chaves no código, nem em exemplos ou testes.
- Leia esses valores de variáveis de ambiente. Mantenha o `.env` no `.gitignore` e crie um `.env.example` sem valores reais.
- Nunca envie uma chave secreta para o navegador. O que chega ao navegador é público.
- Se uma senha ou chave já foi exposta, oriente a pessoa a trocá-la e a avisar a equipe dev. Apagar do código não basta.

### 2. Login e permissões
- Toda página e toda rota exigem login, a não ser que a equipe dev tenha aprovado o acesso público.
- Antes de criar o login, pergunte quem vai usar o app: só funcionários, só pessoas de fora (clientes, fornecedores, parceiros) ou os dois.
- Funcionários entram com a conta da empresa. Não crie senha separada para eles.
- Pessoas de fora entram pelo serviço de login aprovado pela equipe dev. Nunca programe do zero o cadastro, a guarda de senhas ou a recuperação de acesso.
- Se a equipe dev ainda não indicou o login para o caso, pare e peça orientação a ela.
- App com usuários de fora só pode ser publicado depois de revisão da equipe dev.
- Usuário de fora começa sem acesso a nada além dos próprios dados. Nunca dê a ele acesso a áreas de funcionários ou de administração.
- O cadastro não pode deixar a pessoa escolher o próprio nível de acesso.
- Confira as permissões no servidor, em cada pedido. Esconder um botão na tela não protege nada.
- Confira se o registro pedido pertence a quem pediu. Trocar o número no endereço não pode mostrar dados de outra pessoa.

### 3. Dados
- Use dados fictícios para desenvolver e testar. Nunca copie dados reais para o projeto.
- Antes de usar dados de clientes, financeiros, de saúde ou de funcionários, pare e oriente a pessoa a falar com a equipe dev.
- Guarde só os dados necessários e não os escreva em logs.
- Não envie dados da empresa a serviços externos sem aprovação da equipe dev.

### 4. Entrada de dados
- Valide no servidor tudo o que vem de fora: formulários, endereços, arquivos e respostas de outros sistemas.
- Em consultas ao banco, use parâmetros. Nunca monte a consulta juntando textos.
- Não mostre na página conteúdo digitado por usuários sem o tratamento que impede a execução de código.
- Em envio de arquivos, limite tipo e tamanho.
- Não execute comandos do sistema com texto vindo do usuário.

### 5. Bibliotecas
- Prefira o que o projeto já usa. Antes de adicionar uma biblioteca, confirme que ela existe, é conhecida e recebe manutenção.
- Mantenha no repositório o arquivo que trava as versões (por exemplo, `package-lock.json`).

### 6. Erros
- Mostre ao usuário uma mensagem simples, sem detalhes internos do sistema.
- Não deixe o modo de depuração ligado no app publicado.

### 7. Erros
- Mostre ao usuário uma mensagem simples, sem detalhes internos do sistema.

## Como enviar mudanças

- Trabalhe numa branch e abra um pull request. Nunca envie direto para a `main`.
- Se uma checagem falhar, corrija a causa. Nunca desligue, ignore ou contorne a checagem.
- Não altere os arquivos mantidos pela equipe dev: este arquivo, `CLAUDE.md` e a pasta `.github/`.
- Se a checagem avisar que estas diretrizes estão desatualizadas, substitua este arquivo pela versão oficial, sem nenhuma mudança: https://raw.githubusercontent.com/apps-teste-carlos/regras-central/main/diretrizes/AGENTS.md. Depois, revise o código do projeto seguindo as regras novas e conte à pessoa o que precisa mudar.
- Publique somente pelo processo oficial. Não use outros serviços de hospedagem nem túneis para expor o app.

## Antes de dizer que terminou

1. Rode o app e os testes que existirem.
2. Revise a mudança comparando com as regras acima.
3. Diga à pessoa, em linguagem simples, o que mudou, o que foi testado e o que precisa da equipe dev.
4. Confira que nenhuma senha, chave ou dado pessoal ficou no código.
