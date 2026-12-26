
# JobHunter AI

**JobHunter AI** es una aplicación desarrollada en Python que recopila ofertas laborales remotas y analiza sus descripciones para identificar habilidades tecnológicas demandadas.

El proyecto incluye un analizador de habilidades orientado a diferentes áreas tecnológicas, con especial atención a la ciberseguridad.

## Características principales

- Recopilación de ofertas laborales mediante la API de RemoteOK.
- Análisis automático de descripciones de empleo.
- Detección de habilidades mediante coincidencia de palabras clave.
- Clasificación de habilidades en dos categorías:
  - Ciberseguridad.
  - Habilidades generales.
- Estadísticas de las habilidades más demandadas.
- Dashboard web desarrollado con Flask.
- Sistema de consultas periódicas de ofertas mediante Schedule.
- Base de datos SQLite para preparar el almacenamiento de ofertas.

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python | Lenguaje principal |
| Flask | Aplicación web |
| SQLite | Base de datos |
| Requests | Consulta de ofertas laborales |
| Schedule | Programación de consultas periódicas |
| HTML y CSS | Interfaz web |
| Git y GitHub | Control de versiones |

## Estructura del proyecto

```text
JobHunter_AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── db/
│   ├── __init__.py
│   └── database.py
│
├── data/
│   └── jobs.db
│
├── service/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── scraper.py
│   ├── alerts.py
│   └── stats.py
│
└── templates/
    └── index.html
```

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/brando-reyes/JobHunter_AI.git
```

### 2. Entrar en el proyecto

```bash
cd JobHunter_AI
```

### 3. Crear un entorno virtual

En Windows:

```powershell
python -m venv .venv
```

### 4. Activar el entorno virtual

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Instalar dependencias

```powershell
pip install -r requirements.txt
```

## Ejecución

Para iniciar el dashboard web:

```powershell
python app.py
```

Abre el navegador en:

```text
http://127.0.0.1:5000
```

## Sistema de alertas

Para ejecutar las consultas periódicas desde otra terminal:

```powershell
python -m service.alerts
```

El sistema consulta ofertas de RemoteOK cada seis horas e imprime los resultados en la terminal.

## Funcionamiento del analizador

El analizador utiliza un catálogo de palabras clave para identificar tecnologías y conocimientos mencionados en las descripciones laborales.

Algunas habilidades que puede reconocer son:

**Ciberseguridad**
- SIEM
- SOC
- Active Directory
- Incident Response
- Nmap
- Wireshark
- Wazuh
- Network Security
- Penetration Testing

**Habilidades generales**
- Python
- Linux
- Windows
- SQL
- Git
- Docker
- AWS
- Azure

La clasificación se realiza mediante coincidencia de palabras clave. No utiliza actualmente modelos de inteligencia artificial ni procesamiento avanzado de lenguaje natural.

## Alcance y limitaciones

- Las ofertas se obtienen de RemoteOK.
- La disponibilidad y cantidad de ofertas dependen de la API externa.
- La detección de habilidades depende de las palabras clave configuradas.
- El sistema de alertas imprime resultados, pero todavía no envía notificaciones por correo electrónico.
- La base de datos SQLite se inicializa, pero el almacenamiento automático y la detección de ofertas duplicadas todavía no están integrados.

## Objetivo del proyecto

Este proyecto forma parte de mi portafolio de desarrollo con Python. Su objetivo es practicar la automatización, el consumo de APIs, el análisis de información, el desarrollo web y la identificación de habilidades técnicas relevantes para el mercado laboral.

## Autor

**Brando Reyes Romero**

- GitHub: [brando-reyes](https://github.com/brando-reyes)
