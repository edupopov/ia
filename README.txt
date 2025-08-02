scrapByEdu - Web Scraping de Livros

Projeto desenvolvido para o MBA em Machine Learning Engineering - FIAP
Autor: Eduardo Popovici
Badges do autor: https://www.credly.com/users/eduardo-popovici/badges#credly
Linktree o Popovici: https://linktr.ee/edupopov
Vídeo: https://drive.google.com/file/d/16HxuX45JKAbGf0dmQNMonoZpXxYB9Cin/view?usp=drive_link

----------------------------------------
DESCRIÇÃO

Este projeto realiza o web scraping do site https://books.toscrape.com/, extraindo informações de todos os livros disponíveis, e salva os dados em um arquivo books.csv na área de trabalho do usuário, dentro da pasta scrapByEdu.

O fluxo de execução garante que:
- A pasta scrapByEdu seja criada automaticamente na área de trabalho.
- O arquivo books.csv seja criado com os cabeçalhos corretos.
- Os dados coletados sejam salvos diretamente no arquivo CSV, prontos para uso em pipelines de Machine Learning ou consumo por APIs.

----------------------------------------
COMPONENTES E SCRIPTS

- criar_pasta.py
  Cria a pasta scrapByEdu na área de trabalho do usuário.

- criar_csv_vazio.py
  Cria o arquivo books.csv vazio (apenas com os cabeçalhos) dentro da pasta scrapByEdu.

- scrapByEdu.py
  Script principal que chama os scripts acima, executa o scraping e insere os dados extraídos diretamente no arquivo CSV.

----------------------------------------
ESTRUTURA DOS DADOS

O arquivo books.csv gerado contém as seguintes colunas:

- title
- price
- rating
- availability
- category
- image_url

----------------------------------------
REQUISITOS

Antes de executar o projeto, instale os seguintes pacotes Python:

    pip install requests beautifulsoup4

Se preferir, crie um arquivo requirements.txt com o seguinte conteúdo:

    requests
    beautifulsoup4

E instale via:

    pip install -r requirements.txt

----------------------------------------
COMO EXECUTAR

1. Coloque todos os scripts (criar_pasta.py, criar_csv_vazio.py e scrapByEdu.py) na mesma pasta local.
2. Certifique-se que está usando Python 3.7 ou superior.
3. No terminal ou prompt de comando, execute o script principal:

    python scrapByEdu.py

O fluxo padrão irá:
- Garantir a existência da pasta e do arquivo books.csv na área de trabalho.
- Fazer o scraping e salvar todos os livros no arquivo.

----------------------------------------
OBSERVAÇÕES

- Ambiente de testes: Windows 11 Pro - 24H2, Visual Studio Community
- O script faz uma pausa de 0,5s entre as requisições para não sobrecarregar o servidor.
- O arquivo books.csv é sobrescrito somente ao rodar o script criar_csv_vazio.py. Ao rodar apenas o scraping, novos dados são inseridos abaixo do cabeçalho.
- Para reexecutar do zero, delete o arquivo books.csv e a pasta scrapByEdu se quiser iniciar limpo.

----------------------------------------
AUTOR

Eduardo Popovici
MBA em Machine Learning Engineering - FIAP
