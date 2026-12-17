# Projeto: API de Lista de Tarefas (Todo List API)

## Visão Geral
Neste projeto, você deve desenvolver uma **API RESTful** que permita aos usuários gerenciar sua lista de tarefas. Os projetos de backend anteriores focaram apenas nas operações CRUD, mas este projeto exigirá que você implemente **autenticação de usuário** também.

---

## Objetivos
As habilidades que você aprenderá com este projeto incluem:

- Autenticação de usuário
- Design de schema e Bancos de Dados
- Design de API RESTful
- Operações CRUD
- Tratamento de erros
- Segurança

---

## Requisitos
Você deve desenvolver uma API RESTful com os seguintes endpoints:

- **Registro de usuário**: criar um novo usuário
- **Endpoint de login**: autenticar o usuário e gerar um token
- **Operações CRUD**: gerenciar a lista de tarefas
- **Autenticação de usuário**: permitir que apenas usuários autorizados acessem a lista de tarefas
- **Tratamento de erros e medidas de segurança**
- **Banco de dados**: armazenar os dados do usuário e da lista de tarefas (você pode usar qualquer banco de dados de sua escolha)
- **Validação adequada de dados**
- **Paginação e filtragem** para a lista de tarefas

---

## Endpoints: Detalhes da Requisição e Resposta

### 1. Registro de Usuário

Registre um novo usuário usando a seguinte requisição:

```javascript
POST /register
{
  "name": "John Doe",
  "email": "john@doe.com",
  "password": "password"
}
```

Isso validará os detalhes fornecidos, garantirá que o e-mail seja único e armazenará os dados do usuário no banco de dados. **Certifique-se de fazer o hash da senha antes de armazená-la no banco de dados.** Responda com um token que possa ser usado para autenticação se o registro for bem-sucedido.

```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
}
```

> O token pode ser um JWT ou uma string aleatória que possa ser usada para autenticação. Deixamos a cargo de você decidir os detalhes da implementação.

---

### 2. Login de Usuário

Autentique o usuário usando a seguinte requisição:

```javascript
POST /login
{
  "email": "john@doe.com",
  "password": "password"
}
```

Isso validará o e-mail e a senha fornecidos e responderá com um token se a autenticação for bem-sucedida.

```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
}
```

---

### 3. Criar um Item de Tarefa

Crie um novo item de tarefa usando a seguinte requisição:

```javascript
POST /todos
{
  "title": "Buy groceries",
  "description": "Buy milk, eggs, and bread"
}
```

O usuário deve enviar o token recebido do endpoint de login no **header** para autenticar a requisição. Você pode usar o header `Authorization` com o token como valor. Caso o token esteja ausente ou inválido, responda com um erro e código de status **401**.

```json
{
  "message": "Unauthorized"
}
```

Após a criação bem-sucedida do item de tarefa, responda com os detalhes do item criado.

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Buy milk, eggs, and bread"
}
```

---

### 4. Atualizar um Item de Tarefa

Atualize um item de tarefa existente usando a seguinte requisição:

```javascript
PUT /todos/1
{
  "title": "Buy groceries",
  "description": "Buy milk, eggs, bread, and cheese"
}
```

Assim como no endpoint de criação de tarefa, o usuário deve enviar o token recebido. Além disso, certifique-se de validar que o usuário tem permissão para atualizar o item de tarefa, ou seja, que o usuário é o criador do item que está sendo atualizado. Responda com um erro e código de status **403** se o usuário não estiver autorizado a atualizar o item.

```json
{
  "message": "Forbidden"
}
```

Após a atualização bem-sucedida do item de tarefa, responda com os detalhes atualizados do item.

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Buy milk, eggs, bread, and cheese"
}
```

---

### 5. Deletar um Item de Tarefa

Delete um item de tarefa existente usando a seguinte requisição:

```javascript
DELETE /todos/1
```

O usuário deve estar autenticado e autorizado a deletar o item de tarefa. Após a exclusão bem-sucedida, responda com o código de status **204**.

---

### 6. Obter Itens de Tarefa

Obtenha a lista de itens de tarefa usando a seguinte requisição:

```javascript
GET /todos?page=1&limit=10
```

O usuário deve estar autenticado para acessar as tarefas e a resposta deve ser paginada. Responda com a lista de itens de tarefa juntamente com os detalhes de paginação.

```json
{
  "data": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Buy milk, eggs, bread"
    },
    {
      "id": 2,
      "title": "Pay bills",
      "description": "Pay electricity and water bills"
    }
  ],
  "page": 1,
  "limit": 10,
  "total": 2
}
```

---

## Bônus (Opcional)

- Implementar filtragem e ordenação para a lista de tarefas
- Implementar testes unitários para a API
- Implementar rate limiting e throttling para a API
- Implementar mecanismo de refresh token para a autenticação

---

> Este projeto ajudará você a entender como projetar e implementar uma API RESTful com autenticação de usuário. Você também aprenderá como trabalhar com bancos de dados, tratar erros e implementar medidas de segurança.
