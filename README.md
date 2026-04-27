# QAgent Core

Bienvenido al repositorio central de QAgent SpA. Este monorepo contiene nuestro copiloto de IA capaz de traducir lenguaje natural a consultas SQL complejas y entregar insights accionables.

## Estructura del Proyecto

- `src/`: Interfaz de usuario construida con Next.js y Tailwind CSS.
- `python-agent/`: El motor de IA multi-agente, orquestación de herramientas y conectores de base de datos.
- `docs/`: Guías técnicas y especificaciones de arquitectura.

## Configuración Rápida

### Backend (Python)

Recomendamos usar un entorno virtual:

bash
cd python-agent
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt


Copia el archivo de variables de entorno y configura tus llaves:

bash
cp .env.example .env


### Frontend (Next.js)

bash
npm install
npm run dev


## El Equipo

- **Gonzalo Valenzuela** — Engineering Manager
- **Valentina Silva** — Senior AI Engineer
- **Diego Arancibia** — QA Automation Engineer

## Cómo Contribuir

1. Revisa los **GitHub Issues** para encontrar tu tarea asignada.
2. Crea una rama descriptiva para tu feature o bugfix.
3. Asegúrate de que los tests pasen ejecutando `pytest` en la carpeta `python-agent`.
4. Abre un Pull Request y asigna a un miembro del equipo para revisión.