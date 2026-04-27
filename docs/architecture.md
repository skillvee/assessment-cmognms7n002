# QAgent Multi-Agent Architecture

Nuestro sistema utiliza un patrón de orquestación donde un **Agente Supervisor** coordina varios agentes especializados:

1. **Agente de Consulta (Query Agent):** Traduce lenguaje natural a SQL.
2. **Agente de Análisis (Analyst Agent):** Interpreta los resultados numéricos.
3. **Agente de Validación (Validation Agent):** Verifica la integridad de los resultados antes de la entrega.

Las herramientas (Tools) deben registrarse en `python-agent/orchestrator.py` para ser visibles por el Agente Supervisor.