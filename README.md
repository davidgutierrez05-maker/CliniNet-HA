# CliniNet HA — Proyecto Intermodular ASIR (2026/2027)

**Infraestructura integral, segura y de alta disponibilidad para una clínica sanitaria con dos sedes (*Centro Médico Guadalquivir*)**

- **Centro:** IES Antonio Machado · Sevilla  
- **Ciclo:** CFGS Administración de Sistemas Informáticos en Red (2º ASIR)  
- **Autores:** David Gutiérrez Salinas y Alejandro Gómez Romero  
- **Fecha estimada de defensa:** 12 de mayo de 2027  

---

## Organización de la planificación en GitHub

Este repositorio centraliza la planificación del proyecto siguiendo el **Calendario Oficial de Hitos Comunes (2026/2027)** y la **Sección 6 del Anteproyecto CliniNet HA**.

- [`PLANIFICACION.md`](./PLANIFICACION.md): Planificación completa con hitos, tareas, responsables, fechas, entregables, módulos profesionales y flujo de trabajo en GitHub.
- [`Planificación.pdf`](./Planificación.pdf): Documento PDF exportado para su entrega en Google Classroom (`07 - Lista de tareas del proyecto (Planificación)`).
- [`docs/planificacion_github_projects.csv`](./docs/planificacion_github_projects.csv): Tabla estructurada para importar o consultar en GitHub Projects / hojas de cálculo.
- [`scripts/sync_github_planificacion.sh`](./scripts/sync_github_planificacion.sh): Script para crear automáticamente los *Milestones* (Hitos 0–8), etiquetas de módulos ASIR y *Issues* en GitHub mediante `gh` CLI.
- [`.github/ISSUE_TEMPLATE/tarea-proyecto.yml`](./.github/ISSUE_TEMPLATE/tarea-proyecto.yml): Plantilla de *Issue* para nuevas tareas o incidencias durante el desarrollo.

## Cómo subir y activar la planificación en GitHub

1. Crea un repositorio vacío en GitHub (por ejemplo `clininet-ha`).
2. Conecta este directorio local con tu repositorio remoto y sube los archivos:
   ```bash
   git remote add origin https://github.com/<tu-usuario>/clininet-ha.git
   git branch -M main
   git push -u origin main
   ```
3. *(Opcional recomendado)* Si tienes instalado GitHub CLI (`gh`) y sesión iniciada (`gh auth login`), ejecuta:
   ```bash
   bash scripts/sync_github_planificacion.sh
   ```
   Esto creará automáticamente los **9 Milestones** (Hito 0 a Hito 8), las **etiquetas por módulo/responsable** y las **20 Issues** de planificación listas para añadir a un tablero **GitHub Projects** (`Backlog`, `To Do`, `In Progress`, `In Review`, `Done`).
