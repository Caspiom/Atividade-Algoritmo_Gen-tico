Como Rodar esta Aplicação (PyGAD + Interface)

Para que a interface gráfica (index.html) funcione, ela precisa se comunicar com o servidor Python (app.py). Siga estes passos:

Passo 1: Instalar as Dependências do Python

Você precisará do Python instalado no seu computador. Em seguida, abra seu terminal (Prompt de Comando, PowerShell, ou Terminal do Linux/Mac) e instale as bibliotecas necessárias:

# Instale as três bibliotecas necessárias:
pip install pygad
pip install Flask
pip install flask-cors
pip install numpy


Passo 2: Salvar os Arquivos

Salve os dois arquivos (app.py e index.html) no mesmo diretório/pasta no seu computador.

Passo 3: Rodar o Servidor Python

No seu terminal, navegue até a pasta onde você salvou os arquivos e execute o app.py:

python app.py


Você verá uma mensagem indicando que o servidor está rodando, algo como:
Servidor PyGAD rodando em http://127.0.0.1:5000

Não feche este terminal! Ele é o "motor" da sua aplicação.

Passo 4: Abrir a Interface Gráfica

Agora, simplesmente vá até a pasta e dê um clique duplo no arquivo index.html. Ele será aberto no seu navegador.

Passo 5: Rodar os Experimentos

Clique no botão verde "Iniciar Experimentos (Chamar Servidor PyGAD)".

O JavaScript no index.html irá enviar uma requisição para o seu servidor app.py, que irá rodar as 300 simulações do PyGAD e devolver os resultados para a página web, que então irá desenhar a tabela e o gráfico.