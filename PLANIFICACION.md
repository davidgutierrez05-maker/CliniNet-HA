# Planificación del Proyecto — CliniNet HA (2026/2027)

**Proyecto:** CliniNet HA — Infraestructura integral, segura y de alta disponibilidad para el Centro Médico Guadalquivir (Sede Sevilla + Delegación Dos Hermanas)  
**Equipo de trabajo:** David Gutiérrez Salinas (DGS) y Alejandro Gómez Romero (AGR)  
**Centro:** IES Antonio Machado · Sevilla (2º CFGS ASIR)  
**Fecha estimada de defensa ante tribunal:** 12 de mayo de 2027  

---

## 1. Criterio de reparto de tareas

Tal y como recoge el Anteproyecto, ambos integrantes participan de forma conjunta en el diseño, despliegue, pruebas y documentación de cada bloque técnico. Para garantizar una trazabilidad clara en **GitHub Issues / GitHub Projects** (*quién realiza qué y cuándo*), cada tarea asigna:

- **Responsable principal (Lead):** ejecuta la tarea, abre la rama/PR y cierra el entregable técnico.
- **Apoyo y revisión (Co-autor):** colabora en las pruebas, revisa la configuración/documentación y valida el criterio de hecho antes de pasar la tarjeta a *Done*.

---

## 2. Calendario Oficial de Hitos Comunes (Milestones en GitHub)

| Hito (Milestone) | Fecha límite | Entregables obligatorios | Revisor | RA |
| :--- | :--- | :--- | :--- | :--- |
| **Hito 0:** Análisis y Viabilidad | **30 Sep 2026** | Estudio del sector, detección de necesidades, equipo, herramientas de gestión (Git/GitHub) y guion inicial. | PIASIR | RA1 |
| **Hito 1:** Validación del Anteproyecto | **12 Dic 2026** | Objetivos, alcance, arquitectura preliminar, cronograma por fases y estudio económico base. | PIASIR + IPE II | RA2 |
| **Hito 2A:** Diseño de Red y Topología Lógica | **19 Dic 2026** | Diagrama de red (Draw.io/Packet Tracer), tabla IP/máscaras, 5 VLANs, trunking y reglas base de firewall. | PAR + SAD | RA2, RA3 |
| **Hito 2B:** Diseño de Datos y Boceto Web | **22 Ene 2027** | Diagrama E/R, modelo relacional, diccionario de datos, permisos SGBD, wireframes web, navegación y roles. | ABD + IAW | RA2, RA3 |
| **Hito 3:** Despliegue de Sistemas y Servicios Base | **5–12 Feb 2027** | Proxmox/VMs/LXC, AD/LDAP, scripts, DNS (directa/inversa), DHCP, servicios base y entorno cloud/contenedores. | ASO + SRI + Optativa | RA3 |
| **Hito 4:** Prototipo Funcional Integrado (MVP) | **19 Feb 2027** | Web conectada a BD Galera con roles, firewall activo, VPN operativa, SSL/TLS e aislamiento inter-VLAN. | SAD + IAW/ABD + PIASIR | RA3, RA4 |
| **Hito 5:** Bastionado, Copias 3-2-1 y Auditoría | **9 Abr 2027** | Copias 3-2-1 cifradas + acta de restauración, Nmap/OpenVAS, IDS/Fail2ban, Zabbix/Grafana y costes finales. | SAD + IPE II | RA3, RA4 |
| **Hito 6:** Pruebas de Fallo y Resumen en Inglés | **26 Abr 2027** | Informe de simulación de caídas (RTO/RPO), pruebas de carga, incidencias, *Abstract* en inglés y vídeo demo. | Inglés Profesional | RA4 |
| **Hito 7:** Entrega Final Cerrada | **5 May 2027** | Memoria Final PDF en Classroom, presentación (máx. 10 min), enlace a GitHub y declaración uso de IA. | PIASIR + Equipo Docente | Todos |
| **Hito 8:** Defensa Pública ante Tribunal | **12 May 2027** | Exposición oral presencial (máx. 30 min): presentación ejecutiva, demo técnica en vivo y preguntas. | Tribunal Completo | RA1–RA4 |

---

## 3. Lista detallada de tareas (Quién, Qué y Cuándo)

| ID | Hito | Tarea (Issue en GitHub) | Módulos | Responsable principal | Apoyo / Revisor | Inicio | Límite | Entregable / Criterio de Hecho |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **T0.1** | Hito 0 | Estudio del sector sanitario, detección de necesidades y requisitos RGPD (art. 9 y 32) | PIASIR, IPE | David Gutiérrez | Alejandro Gómez | 14/09/2026 | 22/09/2026 | Documento de análisis del Centro Médico Guadalquivir y riesgos |
| **T0.2** | Hito 0 | Configuración de GitHub (repo, milestones, etiquetas, Projects) y guion inicial de trabajo | PIASIR | Alejandro Gómez | David Gutiérrez | 21/09/2026 | 30/09/2026 | Repositorio y tablero Kanban operativos con guion inicial |
| **T1.1** | Hito 1 | Definición de objetivos, alcance (producción vs laboratorio 8 máquinas / 5,25 GB RAM) y arquitectura preliminar | PIASIR, ASO, PAR | David Gutiérrez | Alejandro Gómez | 01/10/2026 | 20/11/2026 | Secciones 1–4 del Anteproyecto y diagrama general |
| **T1.2** | Hito 1 | Plan de trabajo, estimación de costes (25.305 € inversión / 5.553 € anuales) y entrega del Anteproyecto | PIASIR, IPE | Alejandro Gómez | David Gutiérrez | 16/11/2026 | 12/12/2026 | Anteproyecto completo validado en Classroom |
| **T2A.1** | Hito 2A | Diagrama de red multisede en Draw.io / Packet Tracer (Sevilla CARP + Dos Hermanas + L2/L3 + Wi-Fi 6) | PAR | Alejandro Gómez | David Gutiérrez | 12/12/2026 | 17/12/2026 | Imagen/esquema de topología lógica y física multisede |
| **T2A.2** | Hito 2A | Tabla de direccionamiento IP, 5 VLANs por sede (10, 20, 30, 40, 50), trunking y políticas base pfSense | PAR, SAD | David Gutiérrez | Alejandro Gómez | 12/12/2026 | 19/12/2026 | Tabla IP completa y matriz de filtrado inter-VLAN |
| **T2B.1** | Hito 2B | Diagrama E/R, modelo relacional normalizado, diccionario de datos y usuarios/permisos SGBD (mínimo privilegio) | ABD | David Gutiérrez | Alejandro Gómez | 07/01/2027 | 18/01/2027 | Esquema SQL, diagrama E/R y matriz de permisos MariaDB |
| **T2B.2** | Hito 2B | Wireframes de la app de citas/expedientes, mapa de navegación, 5 perfiles de usuario y arquitectura Nginx+PHP-FPM | IAW | Alejandro Gómez | David Gutiérrez | 07/01/2027 | 22/01/2027 | Prototipos de interfaz, mapa de rutas y diseño web |
| **T3.1** | Hito 3 | Despliegue Proxmox VE, VMs (pfSense, Windows Server Core DC1), LXC y medición de RAM del laboratorio | ASO | David Gutiérrez | Alejandro Gómez | 23/01/2027 | 05/02/2027 | Hipervisor y 8 máquinas base levantadas (< 9 GB RAM) |
| **T3.2** | Hito 3 | Active Directory (grupos y GPO), scripts PowerShell/Bash, DNS (directa/inversa), DHCP, ficheros y SSH por clave | ASO, SRI | Alejandro Gómez | David Gutiérrez | 25/01/2027 | 10/02/2027 | Dominio AD operativo y servicios troncales DNS/DHCP validados |
| **T3.3** | Hito 3 | Despliegue en contenedores LXC y base de automatización con Ansible / entorno cloud | Optativa, ASO | David Gutiérrez | Alejandro Gómez | 01/02/2027 | 12/02/2027 | Inventario Ansible y entorno de contenedores en funcionamiento |
| **T4.1** | Hito 4 | Clúster MariaDB Galera (3 nodos), HAProxy + Keepalived (VIP) e integración con aplicación web Nginx/PHP-FPM | ABD, IAW | David Gutiérrez | Alejandro Gómez | 12/02/2027 | 18/02/2027 | MVP operativo con acceso verificado por roles sobre Galera |
| **T4.2** | Hito 4 | Perímetro seguro: firewall pfSense activo, VPN IPsec/strongSwan entre sedes, OpenVPN 2FA (TOTP), CA interna HTTPS/TLS y aislamiento VLAN | SAD, SRI | Alejandro Gómez | David Gutiérrez | 12/02/2027 | 19/02/2027 | Pruebas de conectividad VPN, certificados TLS y bloqueo inter-VLAN |
| **T5.1** | Hito 5 | Copias automatizadas 3-2-1 cifradas (AES-256 / mariabackup + nube) y acta verificada de prueba de restauración | SAD, ABD | Alejandro Gómez | David Gutiérrez | 22/02/2027 | 26/03/2027 | Scripts de backup y acta mensual de restauración verificada |
| **T5.2** | Hito 5 | Bastionado (Suricata IDS/IPS, Fail2ban, TLS Galera), auditoría MariaDB+syslog, Nmap/OpenVAS y Zabbix+Grafana+Telegram | SAD, ASO | David Gutiérrez | Alejandro Gómez | 01/03/2027 | 05/04/2027 | Informe de vulnerabilidades sin críticos y panel Grafana activo |
| **T5.3** | Hito 5 | Automatización integral con Ansible y revisión final del estudio de costes y viabilidad económica | ASO, IPE | Alejandro Gómez | David Gutiérrez | 22/03/2027 | 09/04/2027 | Playbooks reproducibles y anexo económico revisado |
| **T6.1** | Hito 6 | Simulación de 3 caídas HA (nodo Galera, corte VPN, caída Sevilla), RTO/RPO medidos, pruebas de carga y registro de incidencias | SAD, ABD | David Gutiérrez | Alejandro Gómez | 10/04/2027 | 22/04/2027 | Plan de pruebas y contingencia con métricas RTO < 1h y RPO = 0 |
| **T6.2** | Hito 6 | Redacción del *Abstract* en inglés y grabación del vídeo de respaldo de la demostración técnica | Inglés, PIASIR | Alejandro Gómez | David Gutiérrez | 15/04/2027 | 26/04/2027 | *Abstract* revisado y vídeo de demo técnica exportado |
| **T7.1** | Hito 7 | Consolidación de la Memoria Final en PDF, declaración explícita de uso de IA y cierre del repositorio GitHub | PIASIR, Todos | David Gutiérrez | Alejandro Gómez | 26/04/2027 | 04/05/2027 | Memoria Final PDF maquetada y rama `main` etiquetada (`v1.0`) |
| **T7.2** | Hito 7 | Presentación visual ejecutiva (máx. 10 min) y entrega final cerrada en Google Classroom | PIASIR, IPE | Alejandro Gómez | David Gutiérrez | 28/04/2027 | 05/05/2027 | Entrega registrada en Classroom 7 días antes de la defensa |
| **T8.1** | Hito 8 | Ensayo de defensa (presentación + demo en vivo de conmutación HA) y preparación de preguntas | Todos | Ambos (DGS y AGR) | — | 06/05/2027 | 11/05/2027 | Ensayo cronometrado (10-15 min) y checklist de laboratorio listo |
| **T8.2** | Hito 8 | Defensa pública presencial ante Tribunal (máx. 30 min) | Todos | Ambos (DGS y AGR) | — | 12/05/2027 | 12/05/2027 | Exposición, demostración técnica en vivo y turno de preguntas |

---

## 4. Cronograma por hitos (Sep 2026 – May 2027)

```
Hito / Fase                        | Sep | Oct | Nov | Dic | Ene | Feb | Mar | Abr | May |
-----------------------------------+-----+-----+-----+-----+-----+-----+-----+-----+-----+
Hito 0: Análisis y Viabilidad      | ███ |     |     |     |     |     |     |     |     | (30 Sep)
Hito 1: Validación Anteproyecto    |     | ███ | ███ | ██  |     |     |     |     |     | (12 Dic)
Hito 2A: Red y Topología Lógica    |     |     |     | ███ |     |     |     |     |     | (19 Dic)
Hito 2B: Datos y Boceto Web        |     |     |     |     | ███ |     |     |     |     | (22 Ene)
Hito 3: Sistemas y Servicios Base  |     |     |     |     |  ██ | ██  |     |     |     | (5-12 Feb)
Hito 4: Prototipo Funcional (MVP)  |     |     |     |     |     | ███ |     |     |     | (19 Feb)
Hito 5: Bastionado, 3-2-1, Audit.  |     |     |     |     |     |  █  | ███ | ██  |     | (9 Abr)
Hito 6: Pruebas Fallo e Inglés     |     |     |     |     |     |     |     | ███ |     | (26 Abr)
Hito 7: Entrega Final Cerrada      |     |     |     |     |     |     |     |  █  | ██  | (5 May)
Hito 8: Defensa Pública Tribunal   |     |     |     |     |     |     |     |     |  █  | (12 May)
```

---

## 5. Flujo de trabajo en GitHub

1. **Milestones:** Uno por cada Hito oficial (`Hito 0` a `Hito 8`) con su fecha límite exacta.
2. **Tablero Kanban (GitHub Projects):** Columnas `Backlog` → `Por hacer` → `En progreso` → `En revisión (Co-autor)` → `Completado`.
3. **Etiquetas (Labels):**
   - Por módulo: `PAR`, `ASO`, `SRI`, `IAW`, `ABD`, `SAD`, `IPE`, `Optativa`, `Inglés`, `PIASIR`.
   - Por estado/prioridad: `hito-critico`, `documentacion`, `laboratorio`, `produccion`.
4. **Ramas y Pull Requests:** Cada tarea (`T2A.1`, `T3.2`, etc.) se desarrolla en una rama (`feat/t3-2-active-directory-dns`) y se fusiona a `main` tras la revisión del compañero.
