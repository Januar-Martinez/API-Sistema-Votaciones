# API Sistema de Votaciones

API RESTful para gestionar votantes, candidatos y votos, con autenticación JWT y estadísticas de votación.

## Tecnologías

- Python 3.10+
- FastAPI
- SQLAlchemy
- PostgreSQL
- Docker y Docker Compose
- JWT (python-jose)
- Pydantic

---

## Instalación y configuración

### 1. Clonar el repositorio
git clone https://github.com/tu_usuario/tu_repositorio.git
cd tu_repositorio

### 2. Crear entorno virtual
python -m venv venv
# Linux / Mac
source venv/bin/activate
# Windows
venv\Scripts\activate

### 3. Instalar dependencias
pip install -r requirements.txt

### 4. Configuración de variables de entorno

#### Crea un archivo .env en la raíz del proyecto:

DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_NAME=voting_db
DB_PORT=5432

### 5. Crear la base de datos PostgreSQL:

CREATE DATABASE voting_db;

#### Levantar contenedor PostgreSQL:

docker-compose up -d


#### Verificar que el contenedor esté corriendo:

docker ps

### Ejecutar la API
uvicorn main:app --reload


### Accede a la documentación interactiva de Swagger en:

http://127.0.0.1:8000/docs

### Obtener token

POST /token

Body:

username=<email_del_votante>
password=<ignored>


Response:

{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}

Usar token en endpoints protegidos
Authorization: Bearer <JWT_TOKEN>


### Votantes (/voters)
| Método | Ruta         | Descripción                                         |
| ------ | ------------ | --------------------------------------------------- |
| POST   | /voters/     | Crear un votante                                    |
| GET    | /voters/     | Listar votantes (opcional: `name`, `skip`, `limit`) |
| GET    | /voters/{id} | Obtener votante por ID                              |
| DELETE | /voters/{id} | Eliminar votante por ID                             |


Ejemplo crear votante

curl -X POST "http://127.0.0.1:8000/voters/" \
-H "Authorization: Bearer <TOKEN>" \
-H "Content-Type: application/json" \
-d '{"name": "Juan Perez", "email": "juan@example.com"}'

### Candidatos (/candidates)
| Método | Ruta             | Descripción                                           |
| ------ | ---------------- | ----------------------------------------------------- |
| POST   | /candidates/     | Crear un candidato                                    |
| GET    | /candidates/     | Listar candidatos (opcional: `name`, `skip`, `limit`) |
| GET    | /candidates/{id} | Obtener candidato por ID                              |
| DELETE | /candidates/{id} | Eliminar candidato por ID                             |


Ejemplo crear candidato

curl -X POST "http://127.0.0.1:8000/candidates/" \
-H "Authorization: Bearer <TOKEN>" \
-H "Content-Type: application/json" \
-d '{"name": "Carlos López", "party": "Partido Verde"}'

### Votos (/votes)
| Método | Ruta              | Descripción                      |
| ------ | ----------------- | -------------------------------- |
| POST   | /votes/           | Registrar un voto                |
| GET    | /votes/           | Listar todos los votos           |
| GET    | /votes/statistics | Obtener estadísticas de votación |

Ejemplo registrar voto

curl -X POST "http://127.0.0.1:8000/votes/" \
-H "Authorization: Bearer <TOKEN>" \
-H "Content-Type: application/json" \
-d '{"voter_id": 1, "candidate_id": 2}'


Ejemplo estadísticas

curl -X GET "http://127.0.0.1:8000/votes/statistics" \
-H "Authorization: Bearer <TOKEN>"

Respuesta

{
  "total_votes": 10,
  "total_voters_voted": 10,
  "votes_per_candidate": [
    {"candidate": "Carlos López", "votes": 6, "percentage": 60.0},
    {"candidate": "Ana Torres", "votes": 4, "percentage": 40.0}
  ]
}
```bash
