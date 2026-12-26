
# JobHunter AI

**JobHunter AI** es una aplicación desarrollada en Python que recopila ofertas laborales remotas, analiza sus descripciones y clasifica las oportunidades según el área profesional, nivel de experiencia y tipo de empleo.

El proyecto está especialmente orientado a identificar oportunidades relacionadas con **ciberseguridad**, incluyendo puestos junior y pasantías.

## Características principales

### Recopilación de ofertas
- Consulta de ofertas laborales mediante la API de RemoteOK.
- Obtención de información sobre empresas, ubicación, etiquetas y enlaces originales.
- Límite configurable de ofertas consultadas.

### Análisis y clasificación
- Detección de habilidades mediante coincidencia de palabras clave.
- Identificación de tecnologías y conocimientos relacionados con ciberseguridad.
- Clasificación de ofertas en:
  - Ciberseguridad.
  - Área general.
- Clasificación del nivel de experiencia:
  - Junior.
  - Senior.
  - Sin experiencia.
  - Pasantía.
  - No especificado.
- Identificación del tipo de oportunidad:
  - Empleo.
  - Pasantía.

### Dashboard web
- Interfaz desarrollada con Flask, HTML y CSS.
- Filtros combinables por área profesional, experiencia y tipo de oportunidad.
- Contador de ofertas encontradas.
- Visualización de habilidades detectadas.
- Enlaces para consultar las publicaciones originales.
- Estadísticas de las habilidades más demandadas.
- Analizador manual de descripciones laborales.

### Automatización
- Consultas periódicas de ofertas mediante Schedule.
- Sistema de consultas ejecutable desde la terminal.

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python | Lenguaje principal |
| Flask | Aplicación web |
| SQLite | Base de datos |
| Requests | Consumo de APIs |
| Schedule | Consultas periódicas |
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

Para iniciar el dashboard:

```powershell
python app.py
```

Abrir en el navegador:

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
- La aplicación consulta hasta 100 ofertas por petición de forma predeterminada.
- La disponibilidad y cantidad de ofertas dependen de la API externa.
- La clasificación depende de las palabras clave configuradas y puede presentar falsos positivos o negativos.
- La categoría de experiencia puede aparecer como "No especificado" cuando la publicación no proporciona información suficiente.
- No todas las ofertas remotas garantizan que acepten candidatos desde Ecuador.
- El sistema de alertas imprime resultados, pero todavía no envía notificaciones por correo electrónico.
- La base de datos SQLite se inicializa, pero el almacenamiento automático y la detección de ofertas duplicadas todavía no están integrados.

## Objetivo del proyecto

Este proyecto forma parte de mi portafolio de Python y ciberseguridad.

Su objetivo es desarrollar habilidades prácticas en:

- Automatización con Python.
- Consumo e integración de APIs.
- Procesamiento y clasificación de información.
- Desarrollo de aplicaciones web con Flask.
- Análisis de habilidades técnicas.
- Identificación de oportunidades laborales relacionadas con ciberseguridad.

## Autor

**Brando Reyes Romero**

- GitHub: [brando-reyes](https://github.com/brando-reyes)
