# CliniNet HA — Proyecto Intermodular ASIR (2026/2027)

**Infraestructura integral, segura y de alta disponibilidad para una clínica sanitaria con dos sedes (*Centro Médico Guadalquivir*)**

- **Centro:** IES Antonio Machado · Sevilla  
- **Ciclo:** CFGS Administración de Sistemas Informáticos en Red (2º ASIR)  
- **Autores:** David Gutiérrez Salinas y Alejandro Gómez Romero  
- **Fecha estimada de defensa:** 12 de mayo de 2027  

---

## Estructura del repositorio (replicando la organización de Drive y módulos ASIR)

- [`Anteproyecto_CliniNetHA_DavidGutierrez_AlejandroGomez.pdf`](./Anteproyecto_CliniNetHA_DavidGutierrez_AlejandroGomez.pdf): Anteproyecto técnico del proyecto CliniNet HA.
- [`Topologia de red.PNG`](./Topologia%20de%20red.PNG): Esquema inicial de red PYME (Packet Tracer).
- [`PLANIFICACION.md`](./PLANIFICACION.md): Planificación completa alineada con el **Anteproyecto (Sección 6)** y el **Calendario Oficial de Hitos Comunes (2026/2027)**.
- [`Planificación.pdf`](./Planificación.pdf): Documento PDF para entregar en Google Classroom (`07 - Lista de tareas del proyecto (Planificación)`).
- [`docs/Calendario_Oficial_Hitos_ASIR_2026_2027.pdf`](./docs/Calendario_Oficial_Hitos_ASIR_2026_2027.pdf): Calendario oficial de hitos comunes del curso 2026/2027.
- [`docs/planificacion_github_projects.csv`](./docs/planificacion_github_projects.csv): Tabla CSV de tareas para hojas de cálculo o GitHub Projects.
- **Carpetas por módulo (igual que en Google Drive + módulos de red/seguridad):**
  - [`ABD/`](./ABD/) — Administración de Bases de Datos (esquema, MariaDB Galera, permisos y copias BD)
  - [`ASO/`](./ASO/) — Administración de Sistemas Operativos (Proxmox VE, Active Directory, GPO, Debian, Ansible)
  - [`IAW/`](./IAW/) — Implantación de Aplicaciones Web (Nginx, PHP-FPM, citas/expedientes, HTTPS)
  - [`IE2/`](./IE2/) — Itinerario Personal para la Empleabilidad II (planificación, costes y viabilidad)
  - [`INGLES/`](./INGLES/) — Inglés Profesional (*Abstract* y documentación en inglés)
  - [`SRI/`](./SRI/) — Servicios de Red e Internet (DNS, DHCP, ficheros, VPN IPsec/OpenVPN, SSH)
  - [`PAR/`](./PAR/) — Planificación y Administración de Redes (topología, direccionamiento IP, VLANs, Packet Tracer)
  - [`SAD/`](./SAD/) — Seguridad y Alta Disponibilidad (pfSense CARP, Suricata, HAProxy/Keepalived, copias 3-2-1, pruebas HA)
- [`scripts/`](./scripts/): Utilidades para sincronizar Milestones/Issues en GitHub y regenerar `Planificación.pdf`.

---

## Sincronización rápida con GitHub

Para actualizar cambios en el repositorio remoto:
```bash
git add .
git commit -m "docs: actualiza planificación conjunta y estructura de carpetas"
git push
```

Para actualizar las Issues ya creadas en GitHub con el reparto conjunto (**Ambos — David y Alejandro**):
```bash
bash scripts/actualizar_issues_ambos.sh
```

---

## Topología inicial de partida (PYME)

![Topología de red PYME](./Topologia%20de%20red.PNG)
