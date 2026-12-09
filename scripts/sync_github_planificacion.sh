#!/usr/bin/env bash
set -euo pipefail

# Sincroniza los Hitos (Milestones), Etiquetas y Tareas (Issues) de CliniNet HA en GitHub.
# Requisitos: GitHub CLI (`gh`) instalado, autenticado (`gh auth login`) y remoto `origin` configurado.

if ! command -v gh >/dev/null 2>&1; then
  echo "Error: GitHub CLI (gh) no está instalado. Instálalo y ejecuta 'gh auth login'."
  exit 1
fi

if ! gh auth status >/dev/null 2>&1; then
  echo "Error: No hay sesión iniciada en gh. Ejecuta 'gh auth login'."
  exit 1
fi

REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner)"
echo "Sincronizando planificación en el repositorio: $REPO"

create_label() {
  local name="$1" color="$2" desc="$3"
  gh label create "$name" --repo "$REPO" --color "$color" --description "$desc" --force >/dev/null
}

echo "1/3 Creando etiquetas de módulos y responsables..."
create_label "PIASIR" "1d76db" "Proyecto Intermodular ASIR"
create_label "PAR" "0e8a16" "Planificación y Administración de Redes"
create_label "ASO" "5319e7" "Administración de Sistemas Operativos"
create_label "SRI" "006b75" "Servicios de Red e Internet"
create_label "IAW" "fbca04" "Implantación de Aplicaciones Web"
create_label "ABD" "d93f0b" "Administración de Bases de Datos"
create_label "SAD" "b60205" "Seguridad y Alta Disponibilidad"
create_label "IPE II" "c2e0c6" "Itinerario Personal para la Empleabilidad II"
create_label "Optativa" "bfd4f2" "Módulo Optativo (Cloud / IA)"
create_label "Inglés" "f9d0c4" "Inglés Profesional"
create_label "Lead: David" "0052cc" "Responsable principal: David Gutiérrez Salinas"
create_label "Lead: Alejandro" "6f42c1" "Responsable principal: Alejandro Gómez Romero"
create_label "Equipo: Ambos" "1b7f37" "Ejecución conjunta David y Alejandro"

create_milestone() {
  local title="$1" due="$2" desc="$3"
  gh api "repos/$REPO/milestones" \
    --method POST \
    -f title="$title" \
    -f state="open" \
    -f due_on="${due}T23:59:59Z" \
    -f description="$desc" >/dev/null 2>&1 || true
}

echo "2/3 Creando Milestones (Hitos 0 a 8)..."
create_milestone "Hito 0: Análisis y Viabilidad" "2026-09-30" "Estudio del sector, necesidades, equipo, herramientas Git y guion inicial (PIASIR, RA1)"
create_milestone "Hito 1: Validación del Anteproyecto" "2026-12-12" "Anteproyecto técnico aprobado y viabilidad económica (PIASIR + IPE II, RA2)"
create_milestone "Hito 2A: Diseño de Red y Topología Lógica" "2026-12-19" "Diagrama de red, tabla IP, VLANs, trunking y firewall base (PAR + SAD, RA2-RA3)"
create_milestone "Hito 2B: Diseño de Datos y Boceto Web" "2027-01-22" "Diagrama E/R, relacional, permisos BD, wireframes y arquitectura web (ABD + IAW, RA2-RA3)"
create_milestone "Hito 3: Despliegue de Sistemas y Servicios Base" "2027-02-12" "Proxmox/VMs/LXC, AD/LDAP, DNS, DHCP y entorno cloud/contenedores (ASO + SRI + Optativa, RA3)"
create_milestone "Hito 4: Prototipo Funcional Integrado (MVP)" "2027-02-19" "App web conectada a BD con roles, firewall, VPN, SSL/TLS y aislamiento VLAN (SAD + IAW/ABD + PIASIR, RA3-RA4)"
create_milestone "Hito 5: Bastionado, Copias 3-2-1 y Auditoría" "2027-04-09" "Copias 3-2-1 cifradas, prueba restauración, IDS/Fail2ban, Nmap/OpenVAS, Zabbix/Grafana y costes (SAD + IPE II, RA3-RA4)"
create_milestone "Hito 6: Pruebas de Fallo y Resumen en Inglés" "2027-04-26" "Simulación de caídas (RTO/RPO), pruebas de carga, Abstract en inglés y vídeo demo (Inglés, RA4)"
create_milestone "Hito 7: Entrega Final Cerrada" "2027-05-05" "Memoria Final PDF, presentación (máx. 10 min), enlace Git y declaración IA en Classroom (PIASIR + Equipo Docente)"
create_milestone "Hito 8: Defensa Pública ante Tribunal" "2027-05-12" "Exposición oral presencial (máx. 30 min) y demo técnica en vivo (Tribunal Completo, RA1-RA4)"

create_issue() {
  local title="$1" milestone="$2" labels="$3" body="$4"
  gh issue create --repo "$REPO" --title "$title" --milestone "$milestone" --label "$labels" --body "$body" >/dev/null
}

echo "3/3 Creando Issues de planificación (T0.1 a T8.2)..."
create_issue "[T0.1] Estudio del sector sanitario y requisitos RGPD (art. 9 y 32)" "Hito 0: Análisis y Viabilidad" "PIASIR,IPE II,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 14/09/2026 -> 22/09/2026
**Entregable:** Análisis de necesidades del Centro Médico Guadalquivir (25 trabajadores, 2 sedes) y cumplimiento RGPD."

create_issue "[T0.2] Configuración de GitHub, tablero Projects y guion inicial" "Hito 0: Análisis y Viabilidad" "PIASIR,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 21/09/2026 -> 30/09/2026
**Entregable:** Repositorio GitHub, Milestones, tablero Kanban y guion inicial de trabajo."

create_issue "[T1.1] Alcance (producción vs laboratorio 8 máquinas) y arquitectura preliminar" "Hito 1: Validación del Anteproyecto" "PIASIR,ASO,PAR,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 01/10/2026 -> 20/11/2026
**Entregable:** Objetivos, arquitectura preliminar CliniNet HA y dimensionamiento del laboratorio (5,25 GB RAM)."

create_issue "[T1.2] Plan de trabajo y estudio económico (25.305 € / 5.553 € anuales)" "Hito 1: Validación del Anteproyecto" "PIASIR,IPE II,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 16/11/2026 -> 12/12/2026
**Entregable:** Cronograma, estimación de costes, viabilidad económica y Anteproyecto validado."

create_issue "[T2A.1] Diagrama de red multisede en Draw.io / Packet Tracer" "Hito 2A: Diseño de Red y Topología Lógica" "PAR,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 12/12/2026 -> 17/12/2026
**Entregable:** Diagrama lógico/físico de Sevilla (CARP) y Dos Hermanas, switches L2/L3 y Wi-Fi 6."

create_issue "[T2A.2] Tabla IP completa, 5 VLANs por sede, trunking y reglas firewall" "Hito 2A: Diseño de Red y Topología Lógica" "PAR,SAD,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 12/12/2026 -> 19/12/2026
**Entregable:** Tabla completa de direccionamiento (10.10.x.0/24 y 10.20.x.0/24) y políticas base pfSense."

create_issue "[T2B.1] Diagrama E/R, modelo relacional, diccionario y permisos SGBD" "Hito 2B: Diseño de Datos y Boceto Web" "ABD,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 07/01/2027 -> 18/01/2027
**Entregable:** Diagrama E/R, modelo relacional normalizado, diccionario de datos y usuarios mínimos privilegios."

create_issue "[T2B.2] Wireframes web, mapa de navegación, roles y arquitectura Nginx+PHP-FPM" "Hito 2B: Diseño de Datos y Boceto Web" "IAW,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 07/01/2027 -> 22/01/2027
**Entregable:** Bocetos de citas/expedientes, mapa de navegación, 5 perfiles de usuario y arquitectura web."

create_issue "[T3.1] Despliegue Proxmox VE, VMs, LXC y medición real de RAM" "Hito 3: Despliegue de Sistemas y Servicios Base" "ASO,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 23/01/2027 -> 05/02/2027
**Entregable:** Hipervisor Proxmox y 8 máquinas base del laboratorio operativas (< 9 GB RAM)."

create_issue "[T3.2] Active Directory, GPO, scripts, DNS (directa/inversa), DHCP y ficheros" "Hito 3: Despliegue de Sistemas y Servicios Base" "ASO,SRI,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 25/01/2027 -> 10/02/2027
**Entregable:** Dominio AD, scripts PowerShell/Bash, DNS directa/inversa, DHCP y servidor de ficheros."

create_issue "[T3.3] Entorno LXC y base de automatización con Ansible / Cloud" "Hito 3: Despliegue de Sistemas y Servicios Base" "Optativa,ASO,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 01/02/2027 -> 12/02/2027
**Entregable:** Contenedores LXC e inventario/playbooks iniciales en funcionamiento."

create_issue "[T4.1] Clúster MariaDB Galera (3 nodos), HAProxy+Keepalived e integración web" "Hito 4: Prototipo Funcional Integrado (MVP)" "ABD,IAW,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 12/02/2027 -> 18/02/2027
**Entregable:** MVP web conectado al clúster Galera mediante VIP con acceso verificado por roles."

create_issue "[T4.2] Firewall pfSense, VPN IPsec/strongSwan, OpenVPN 2FA, SSL/TLS y VLANs" "Hito 4: Prototipo Funcional Integrado (MVP)" "SAD,SRI,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 12/02/2027 -> 19/02/2027
**Entregable:** Perímetro seguro activo, VPN entre sedes y remota 2FA, CA interna HTTPS y aislamiento inter-VLAN."

create_issue "[T5.1] Copias 3-2-1 cifradas (AES-256) y acta verificada de restauración" "Hito 5: Bastionado, Copias 3-2-1 y Auditoría" "SAD,ABD,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 22/02/2027 -> 26/03/2027
**Entregable:** Backups 3-2-1 automatizados (mariabackup + réplica externa cifrada) y acta de restauración."

create_issue "[T5.2] Bastionado (Suricata, Fail2ban, TLS), Nmap/OpenVAS y Zabbix+Grafana" "Hito 5: Bastionado, Copias 3-2-1 y Auditoría" "SAD,ASO,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 01/03/2027 -> 05/04/2027
**Entregable:** Auditoría de vulnerabilidades, syslog + plugin auditoría MariaDB y alertas Zabbix/Telegram."

create_issue "[T5.3] Playbooks completos de Ansible y revisión final de costes (IPE II)" "Hito 5: Bastionado, Copias 3-2-1 y Auditoría" "ASO,IPE II,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 22/03/2027 -> 09/04/2027
**Entregable:** Infraestructura reproducible desde Ansible y revisión final del presupuesto."

create_issue "[T6.1] Simulación de 3 caídas HA (RTO/RPO), pruebas de carga e incidencias" "Hito 6: Pruebas de Fallo y Resumen en Inglés" "SAD,ABD,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 10/04/2027 -> 22/04/2027
**Entregable:** Plan de Pruebas y Contingencia con las 3 pruebas HA medidas (RTO < 1h, RPO = 0)."

create_issue "[T6.2] Resumen Ejecutivo (Abstract) en inglés y vídeo de respaldo de la demo" "Hito 6: Pruebas de Fallo y Resumen en Inglés" "Inglés,PIASIR,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 15/04/2027 -> 26/04/2027
**Entregable:** Abstract en inglés revisado y vídeo de contingencia grabado."

create_issue "[T7.1] Memoria Final en PDF, declaración de uso de IA y cierre del repo GitHub" "Hito 7: Entrega Final Cerrada" "PIASIR,Lead: David" "**Responsable:** David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)
**Fechas:** 26/04/2027 -> 04/05/2027
**Entregable:** Memoria Final maquetada en PDF, declaración IA y etiqueta v1.0 en GitHub."

create_issue "[T7.2] Presentación visual (máx. 10 min) y entrega cerrada en Classroom" "Hito 7: Entrega Final Cerrada" "PIASIR,IPE II,Lead: Alejandro" "**Responsable:** Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)
**Fechas:** 28/04/2027 -> 05/05/2027
**Entregable:** Entrega oficial en Google Classroom (PDF + Presentación + enlace GitHub + IA)."

create_issue "[T8.1] Ensayo general de exposición y verificación del laboratorio para demo" "Hito 8: Defensa Pública ante Tribunal" "PIASIR,Equipo: Ambos" "**Responsables:** David Gutiérrez Salinas y Alejandro Gómez Romero
**Fechas:** 06/05/2027 -> 11/05/2027
**Entregable:** Ensayo cronometrado (10-15 min) y checklist de demo técnica en vivo."

create_issue "[T8.2] Defensa Pública presencial ante Tribunal (máx. 30 min)" "Hito 8: Defensa Pública ante Tribunal" "PIASIR,Equipo: Ambos" "**Responsables:** David Gutiérrez Salinas y Alejandro Gómez Romero
**Fechas:** 12/05/2027 -> 12/05/2027
**Entregable:** Exposición ejecutiva, demo técnica en vivo y turno de preguntas."

echo "¡Listo! Todos los Milestones e Issues han sido creados en $REPO."
