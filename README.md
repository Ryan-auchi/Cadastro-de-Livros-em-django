 Diagrama Entidade-Relacionamento (DER)

 Entidades

 User (django.contrib.auth.models.User)
- id: Integer (PK, Auto)
- username: Varchar(150) (Unique)
- first_name: Varchar(150)
- last_name: Varchar(150)
- email: Varchar(254)
- password: Varchar(128)
- last_login: DateTime (Null)
- is_superuser: Boolean
- is_staff: Boolean
- is_active: Boolean
- date_joined: DateTime

 Livro (livros.models.Livro)
- id: Integer (PK, Auto)
- titulo: Varchar(200)
- autor: Varchar(100)
- isbn: Varchar(13) (Unique)
- ano_publicacao: Integer
- genero: Varchar(50)
- usuario_id: Integer (FK to User.id)

 Relacionamentos

- User 1:N Livro (Um usuário pode ter vários livros)
  - Chave estrangeira: Livro.usuario_id -> User.id

 Diagrama ASCII

```
+----------------+       +----------------+
|     User       |       |     Livro      |
+----------------+       +----------------+
| id (PK)        |<------| id (PK)        |
| username       |   |   | titulo         |
| ...            |   |   | autor          |
+----------------+   |   | isbn           |
                     |   | ano_publicacao |
                     |   | genero         |
                     |   | usuario_id (FK)|
                     +----------------+
```
