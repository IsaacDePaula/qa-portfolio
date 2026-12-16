# Como publicar este projeto no GitHub (PT-BR)

> Não execute nenhum comando de envio (`push`) sem antes conferir o nome
> do repositório e a conta do GitHub. Os comandos abaixo só criam o
> repositório local e mostram o envio; o envio em si precisa da sua
> conta logada no GitHub.

## 1. Criar o repositório no GitHub

1. Acesse https://github.com/new
2. Nome do repositório: `qa-portfolio`
3. Marque como **Public**
4. **Não** marque "Add a README file", "Add .gitignore" ou "Choose a license",
   porque esses arquivos já existem nesta pasta.
5. Clique em **Create repository**.

## 2. Enviar a partir desta pasta

No terminal, dentro da pasta `qa-portfolio-isaac`:

```bash
git init
git add .
git status
git commit -m "Add QA automation portfolio: Playwright + pytest API and UI tests"
git branch -M main
git remote add origin https://github.com/IsaacDePaula/qa-portfolio.git
git push -u origin main
```

Se o Git pedir login, use o navegador / o método que o GitHub indicar
na hora (não cole senhas ou tokens em conversas ou arquivos).

Confira se o nome do usuário no endereço (`IsaacDePaula`) é o seu.
Se o repositório tiver outro nome, ajuste o endereço acima.

## 3. Fixar o repositório no perfil

1. Acesse https://github.com/IsaacDePaula
2. Clique em **Customize your pins** (na seção de repositórios fixados).
3. Selecione `qa-portfolio` e salve.

Deixe também a descrição do perfil atualizada, por exemplo:
"QA Automation | Python, Playwright, Pytest, Selenium, APIs".

## 4. Adicionar o link no LinkedIn

1. Acesse https://www.linkedin.com/in/isaac-de-paula-4358ba388
2. Em **Projetos** (ou **Featured**), adicione o projeto com o link
   `https://github.com/IsaacDePaula/qa-portfolio` e a descrição:
   "Automação de testes de API e UI com Python, pytest e Playwright
   (Page Objects), usando os sites públicos de demonstração
   SauceDemo e JSONPlaceholder."
3. No título (headline), use algo como:
   "QA Automation | Python • Playwright • Pytest • Selenium • APIs REST"
   — ajuste só se refletir de fato o que você faz hoje.

## 5. Conferir o CI

Depois do primeiro `push`, abra a aba **Actions** do repositório no
GitHub e confira se o workflow `CI` executou e passou. Se falhar,
leia o log: em geral é instalação do Chromium ou indisponibilidade
temporária de um dos sites de demonstração.
