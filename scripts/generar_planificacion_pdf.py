#!/usr/bin/env python3
"""Genera docs/Planificación.docx (A4 apaisado) y lo exporta a Planificación.pdf."""

import os
import zipfile
from xml.sax.saxutils import escape

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCX_PATH = os.path.join(ROOT_DIR, "docs", "Planificación.docx")

# Medidas en twips (1 inch = 1440 twips, A4 landscape = 16838 x 11906 twips)
PAGE_W = 16838
PAGE_H = 11906
MARGIN_X = 720   # 0.5 inch (~12.7 mm)
MARGIN_Y = 560   # ~10 mm
CONTENT_W = PAGE_W - 2 * MARGIN_X  # 15398 twips


def w_p(text="", bold=False, italic=False, color="1F2937", size_half_pt=18,
        align="left", space_before=0, space_after=60, shading=None,
        left_border=None, keep_next=False):
    p_pr = ['<w:spacing w:before="%d" w:after="%d" w:line="260" w:lineRule="auto"/>' % (space_before, space_after)]
    if align != "left":
        p_pr.append('<w:jc w:val="%s"/>' % align)
    if shading:
        p_pr.append('<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % shading)
    if left_border:
        p_pr.append('<w:pBdr><w:left w:val="single" w:sz="24" w:space="8" w:color="%s"/></w:pBdr>' % left_border)
    if keep_next:
        p_pr.append('<w:keepNext/>')

    r_pr = [
        '<w:rFonts w:ascii="Liberation Sans" w:hAnsi="Liberation Sans" w:cs="Liberation Sans"/>',
        '<w:color w:val="%s"/>' % color,
        '<w:sz w:val="%d"/>' % size_half_pt,
        '<w:szCs w:val="%d"/>' % size_half_pt,
    ]
    if bold:
        r_pr.append('<w:b/>')
    if italic:
        r_pr.append('<w:i/>')

    return (
        '<w:p><w:pPr>%s</w:pPr>'
        '<w:r><w:rPr>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>'
        '</w:p>' % ("".join(p_pr), "".join(r_pr), escape(text))
    )


def w_p_runs(runs, align="left", space_before=0, space_after=60, shading=None, left_border=None, keep_next=False):
    """runs: list of dicts {text, bold, italic, color, size}"""
    p_pr = ['<w:spacing w:before="%d" w:after="%d" w:line="260" w:lineRule="auto"/>' % (space_before, space_after)]
    if align != "left":
        p_pr.append('<w:jc w:val="%s"/>' % align)
    if shading:
        p_pr.append('<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % shading)
    if left_border:
        p_pr.append('<w:pBdr><w:left w:val="single" w:sz="24" w:space="8" w:color="%s"/></w:pBdr>' % left_border)
    if keep_next:
        p_pr.append('<w:keepNext/>')

    r_xml = []
    for r in runs:
        r_pr = [
            '<w:rFonts w:ascii="Liberation Sans" w:hAnsi="Liberation Sans" w:cs="Liberation Sans"/>',
            '<w:color w:val="%s"/>' % r.get("color", "1F2937"),
            '<w:sz w:val="%d"/>' % r.get("size", 17),
            '<w:szCs w:val="%d"/>' % r.get("size", 17),
        ]
        if r.get("bold"):
            r_pr.append('<w:b/>')
        if r.get("italic"):
            r_pr.append('<w:i/>')
        r_xml.append('<w:r><w:rPr>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % ("".join(r_pr), escape(r["text"])))

    return '<w:p><w:pPr>%s</w:pPr>%s</w:p>' % ("".join(p_pr), "".join(r_xml))


def w_section_heading(title):
    return (
        '<w:p><w:pPr>'
        '<w:spacing w:before="140" w:after="80"/>'
        '<w:keepNext/>'
        '<w:pBdr><w:bottom w:val="single" w:sz="12" w:space="3" w:color="17365D"/></w:pBdr>'
        '</w:pPr>'
        '<w:r><w:rPr>'
        '<w:rFonts w:ascii="Liberation Sans" w:hAnsi="Liberation Sans" w:cs="Liberation Sans"/>'
        '<w:b/><w:color w:val="17365D"/><w:sz w:val="22"/><w:szCs w:val="22"/>'
        '</w:rPr><w:t xml:space="preserve">%s</w:t></w:r></w:p>' % escape(title)
    )


def w_page_break():
    return '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'


def w_table(col_widths, rows_data, header_rows=1, border_color="CBD5E1", cell_pad_v=70, cell_pad_h=95):
    """
    rows_data: list of rows. Each row is a list of cells.
    Each cell can be:
      - str
      - dict with keys: paragraphs (list of XML strings) or text, fill, valign, align, bold, color, size
    """
    grid = "".join('<w:gridCol w:w="%d"/>' % w for w in col_widths)
    tbl_pr = (
        '<w:tblPr>'
        '<w:tblW w:w="%d" w:type="dxa"/>'
        '<w:tblLayout w:type="fixed"/>'
        '<w:tblBorders>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="%s"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="%s"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="%s"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="%s"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="%s"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="%s"/>'
        '</w:tblBorders>'
        '<w:tblCellMar>'
        '<w:top w:w="%d" w:type="dxa"/>'
        '<w:bottom w:w="%d" w:type="dxa"/>'
        '<w:left w:w="%d" w:type="dxa"/>'
        '<w:right w:w="%d" w:type="dxa"/>'
        '</w:tblCellMar>'
        '</w:tblPr>'
    ) % (CONTENT_W, border_color, border_color, border_color, border_color, border_color, border_color,
         cell_pad_v, cell_pad_v, cell_pad_h, cell_pad_h)

    rows_xml = []
    for r_idx, row in enumerate(rows_data):
        is_header = r_idx < header_rows
        tr_pr_parts = ['<w:cantSplit/>']
        if is_header:
            tr_pr_parts.append('<w:tblHeader/>')
        tr_pr = '<w:trPr>%s</w:trPr>' % "".join(tr_pr_parts)

        cells_xml = []
        for c_idx, cell in enumerate(row):
            w = col_widths[c_idx]
            if isinstance(cell, str):
                cell_dict = {"text": cell}
            else:
                cell_dict = cell

            fill = cell_dict.get("fill")
            if fill is None and is_header:
                fill = "17365D"
            elif fill is None and not is_header and r_idx % 2 == 1 and header_rows > 0:
                fill = "F8FAFC"

            valign = cell_dict.get("valign", "center" if is_header else "top")
            tc_pr_parts = [
                '<w:tcW w:w="%d" w:type="dxa"/>' % w,
                '<w:vAlign w:val="%s"/>' % valign,
            ]
            if fill:
                tc_pr_parts.append('<w:shd w:val="clear" w:color="auto" w:fill="%s"/>' % fill)

            if "paragraphs" in cell_dict:
                inner = "".join(cell_dict["paragraphs"])
            else:
                default_color = "FFFFFF" if is_header else "1F2937"
                default_bold = is_header
                inner = w_p(
                    cell_dict.get("text", ""),
                    bold=cell_dict.get("bold", default_bold),
                    italic=cell_dict.get("italic", False),
                    color=cell_dict.get("color", default_color),
                    size_half_pt=cell_dict.get("size", 16),
                    align=cell_dict.get("align", "left"),
                    space_before=0,
                    space_after=0,
                )
            cells_xml.append('<w:tc><w:tcPr>%s</w:tcPr>%s</w:tc>' % ("".join(tc_pr_parts), inner))

        rows_xml.append('<w:tr>%s%s</w:tr>' % (tr_pr, "".join(cells_xml)))

    return '<w:tbl>%s<w:tblGrid>%s</w:tblGrid>%s</w:tbl>' % (tbl_pr, grid, "".join(rows_xml))


def build_document_xml():
    parts = []

    # Banner superior
    banner_cell = {
        "fill": "17365D",
        "valign": "center",
        "paragraphs": [
            w_p("Planificación del Proyecto Intermodular — CliniNet HA (2026/2027)",
                bold=True, color="FFFFFF", size_half_pt=30, space_after=40),
            w_p("Infraestructura integral, segura y de alta disponibilidad para el Centro Médico Guadalquivir (Sede Sevilla + Delegación Dos Hermanas)",
                italic=False, color="DBEAFE", size_half_pt=18, space_after=0),
        ]
    }
    parts.append(w_table([CONTENT_W], [[banner_cell]], header_rows=0, border_color="17365D", cell_pad_v=130, cell_pad_h=160))

    parts.append(w_p("", size_half_pt=6, space_after=40))

    # Metadatos
    meta_w = [2100, 5600, 2000, 5698]
    meta_rows = [
        [
            {"text": "Centro / Ciclo", "fill": "EEF2F7", "bold": True, "color": "17365D", "size": 16, "valign": "center"},
            {"text": "IES Antonio Machado (Sevilla) · 2º CFGS Administración de Sistemas Informáticos en Red (ASIR)", "fill": "FFFFFF", "size": 16, "valign": "center"},
            {"text": "Herramienta", "fill": "EEF2F7", "bold": True, "color": "17365D", "size": 16, "valign": "center"},
            {"text": "GitHub (Repositorio + Milestones + Issues + GitHub Projects Kanban)", "fill": "FFFFFF", "size": 16, "valign": "center"},
        ],
        [
            {"text": "Equipo", "fill": "EEF2F7", "bold": True, "color": "17365D", "size": 16, "valign": "center"},
            {"paragraphs": [w_p_runs([
                {"text": "David Gutiérrez Salinas (DGS)", "bold": True, "size": 16},
                {"text": " y ", "size": 16},
                {"text": "Alejandro Gómez Romero (AGR)", "bold": True, "size": 16},
            ], space_after=0)], "fill": "FFFFFF", "valign": "center"},
            {"text": "Fecha Defensa", "fill": "EEF2F7", "bold": True, "color": "17365D", "size": 16, "valign": "center"},
            {"paragraphs": [w_p_runs([
                {"text": "12 de mayo de 2027", "bold": True, "color": "0F766E", "size": 16},
                {"text": " (Entrega final cerrada: 5 de mayo de 2027)", "size": 16},
            ], space_after=0)], "fill": "FFFFFF", "valign": "center"},
        ]
    ]
    parts.append(w_table(meta_w, meta_rows, header_rows=0, cell_pad_v=65, cell_pad_h=95))

    parts.append(w_p("", size_half_pt=6, space_after=30))

    # Nota de criterio
    parts.append(w_p_runs([
        {"text": "Criterio de reparto de tareas: ", "bold": True, "color": "1E3A8A", "size": 16},
        {"text": "Tal y como recoge el Anteproyecto CliniNet HA, ambos integrantes participan conjuntamente en diseño, despliegue, pruebas y documentación. Para garantizar la trazabilidad en ", "size": 16},
        {"text": "GitHub Issues / Projects", "bold": True, "size": 16},
        {"text": " (quién realiza qué y cuándo), cada tarea asigna un ", "size": 16},
        {"text": "Responsable principal (Lead)", "bold": True, "size": 16},
        {"text": " y un ", "size": 16},
        {"text": "Apoyo / Revisor", "bold": True, "size": 16},
        {"text": ", alineados íntegramente con el ", "size": 16},
        {"text": "Calendario Oficial de Hitos Comunes ASIR (2026/2027).", "bold": True, "size": 16},
    ], shading="EFF6FF", left_border="2563EB", space_before=20, space_after=60))

    # Seccion 1: Hitos oficiales
    parts.append(w_section_heading("1. Resumen de Hitos Oficiales (Milestones en GitHub)"))

    hitos_w = [2300, 1750, 7248, 2900, 1200]
    hitos_rows = [
        ["Hito (Milestone)", "Fecha límite", "Entregables y Requisitos Técnicos Obligatorios", "Profesorado Revisor", "RA"],
        [
            {"paragraphs": [w_p("Hito 0", bold=True, size_half_pt=16, space_after=15), w_p("Análisis y Viabilidad", size_half_pt=15, color="475569", space_after=0)]},
            {"text": "30 Sep 2026", "bold": True},
            "Estudio del sector sanitario, detección de necesidades (RGPD art. 9 y 32), formación de equipo, configuración de GitHub y guion inicial.",
            "PIASIR (Coord. inicial)",
            "RA1"
        ],
        [
            {"paragraphs": [w_p("Hito 1", bold=True, size_half_pt=16, space_after=15), w_p("Validación Anteproyecto", size_half_pt=15, color="475569", space_after=0)]},
            {"text": "12 Dic 2026", "bold": True},
            "Anteproyecto técnico aprobado: objetivos, alcance (producción vs laboratorio 8 máquinas), arquitectura preliminar, cronograma y estudio económico (25.305 €).",
            "PIASIR + IPE II (Viabilidad económica)",
            "RA2"
        ],
        [
            {"paragraphs": [w_p("Hito 2A", bold=True, size_half_pt=16, space_after=15), w_p("Diseño Red y Topología", size_half_pt=15, color="475569", space_after=0)]},
            {"paragraphs": [w_p("19 Dic 2026", bold=True, size_half_pt=16, space_after=15), w_p("(Antes de Navidad)", italic=True, size_half_pt=14, color="475569", space_after=0)]},
            "Diagrama de red multisede (Draw.io / Packet Tracer) en imagen, tabla completa de direccionamiento IP (5 VLANs/sede), trunking y políticas base de firewall.",
            "PAR (Topología/VLANs)\nSAD (Políticas filtrado)",
            "RA2, RA3"
        ],
        [
            {"paragraphs": [w_p("Hito 2B", bold=True, size_half_pt=16, space_after=15), w_p("Datos y Boceto Web", size_half_pt=15, color="475569", space_after=0)]},
            {"text": "22 Ene 2027", "bold": True},
            "ABD: Diagrama E/R, modelo relacional normalizado, diccionario de datos y esquema de permisos SGBD. IAW: Wireframes, mapa de navegación, 5 roles y arquitectura Nginx+PHP-FPM.",
            "ABD (E/R y tablas)\nIAW (Boceto y arq. web)",
            "RA2, RA3"
        ],
        [
            {"paragraphs": [w_p("Hito 3", bold=True, size_half_pt=16, space_after=15), w_p("Sistemas y Servicios Base", size_half_pt=15, color="475569", space_after=0)]},
            {"text": "5–12 Feb 2027", "bold": True},
            "ASO: Proxmox/VMs/LXC, Active Directory (GPO) y scripts. SRI: DNS (directa/inversa), DHCP y ficheros. Optativa: Contenedores LXC / entorno cloud y base Ansible.",
            "ASO · SRI · Prof. Optativa (Cloud/IA)",
            "RA3"
        ],
        [
            {"paragraphs": [w_p("Hito 4", bold=True, size_half_pt=16, space_after=15), w_p("Prototipo Integrado (MVP)", size_half_pt=15, color="475569", space_after=0)]},
            {"paragraphs": [w_p("19 Feb 2027", bold=True, size_half_pt=16, space_after=15), w_p("(Antes de FFEOE)", italic=True, size_half_pt=14, color="475569", space_after=0)]},
            "MVP: Web conectada a MariaDB Galera (HAProxy+Keepalived VIP) con acceso por roles. SAD: pfSense activo, VPN IPsec/OpenVPN 2FA, SSL/TLS e aislamiento inter-VLAN.",
            "SAD · IAW / ABD · PIASIR (2ª Eval. Parcial)",
            "RA3, RA4"
        ],
        [
            {"paragraphs": [w_p("Hito 5", bold=True, size_half_pt=16, space_after=15), w_p("Bastionado, 3-2-1 y Audit.", size_half_pt=15, color="475569", space_after=0)]},
            {"text": "9 Abr 2027", "bold": True},
            "SAD: Copias 3-2-1 cifradas + acta de restauración; escaneo Nmap/OpenVAS, Suricata IDS/IPS, Fail2ban y Zabbix+Grafana. IPE II: Revisión final de costes.",
            "SAD (Backups/HA/Aud.)\nIPE II (Costes finales)",
            "RA3, RA4"
        ],
        [
            {"paragraphs": [w_p("Hito 6", bold=True, size_half_pt=16, space_after=15), w_p("Pruebas Fallo e Inglés", size_half_pt=15, color="475569", space_after=0)]},
            {"text": "26 Abr 2027", "bold": True},
            "Plan de Pruebas y Contingencia (3 simulaciones HA con RTO < 1h y RPO = 0, carga e incidencias), Resumen Ejecutivo (Abstract) en inglés y vídeo de respaldo de la demo.",
            "Inglés Profesional (Abstract)",
            "RA4"
        ],
        [
            {"paragraphs": [w_p("Hito 7", bold=True, size_half_pt=16, space_after=15), w_p("Entrega Final Cerrada", size_half_pt=15, color="475569", space_after=0)]},
            {"paragraphs": [w_p("5 May 2027", bold=True, size_half_pt=16, space_after=15), w_p("(7 días antes defensa)", italic=True, size_half_pt=14, color="475569", space_after=0)]},
            "Entrega cerrada en Google Classroom: Memoria Final en PDF, presentación visual (máx. 10 min), enlace al repositorio GitHub y declaración explícita de uso de herramientas de IA.",
            "PIASIR + Equipo Docente",
            "Todos"
        ],
        [
            {"paragraphs": [w_p("Hito 8", bold=True, size_half_pt=16, color="0F766E", space_after=15), w_p("Defensa Pública", size_half_pt=15, color="475569", space_after=0)]},
            {"text": "12 May 2027", "bold": True, "color": "0F766E"},
            "Exposición oral presencial ante Tribunal (máx. 30 min): 10–15 min de presentación ejecutiva, demostración técnica en vivo de la solución y turno de preguntas individuales.",
            "Tribunal Completo (2º ASIR)",
            "RA1–RA4"
        ],
    ]
    parts.append(w_table(hitos_w, hitos_rows, header_rows=1, cell_pad_v=60, cell_pad_h=85))

    # Salto a pagina 2: tabla de tareas
    parts.append(w_page_break())
    parts.append(w_section_heading("2. Planificación Detallada de Tareas en GitHub (Quién, Qué y Cuándo)"))

    tasks_w = [760, 1020, 4220, 1450, 1850, 1650, 1220, 1220, 2008]  # sum = 15398
    tasks_rows = [
        ["ID", "Hito", "Tarea (Issue en GitHub)", "Módulos", "Responsable (Lead)", "Apoyo / Rev.", "Inicio", "Límite", "Entregable / Criterio"]
    ]

    tareas = [
        ("T0.1", "Hito 0", "Estudio del sector sanitario, necesidades y requisitos RGPD (art. 9 y 32)", "PIASIR · IPE II", "David Gutiérrez", "Alejandro Gómez", "14/09/2026", "22/09/2026", "Análisis Centro Médico Guadalquivir"),
        ("T0.2", "Hito 0", "Configuración de GitHub (repo, Milestones, etiquetas, Projects) y guion inicial", "PIASIR", "Alejandro Gómez", "David Gutiérrez", "21/09/2026", "30/09/2026", "Repo + Kanban + guion inicial"),
        ("T1.1", "Hito 1", "Objetivos, alcance (producción vs lab 8 máquinas) y arquitectura preliminar", "PIASIR · ASO · PAR", "David Gutiérrez", "Alejandro Gómez", "01/10/2026", "20/11/2026", "Secciones 1–4 del Anteproyecto"),
        ("T1.2", "Hito 1", "Plan de trabajo y estudio económico (25.305 € inversión / 5.553 € anuales)", "PIASIR · IPE II", "Alejandro Gómez", "David Gutiérrez", "16/11/2026", "12/12/2026", "Anteproyecto completo validado"),
        ("T2A.1", "Hito 2A", "Diagrama lógico/físico de red multisede en Draw.io / Packet Tracer", "PAR", "Alejandro Gómez", "David Gutiérrez", "12/12/2026", "17/12/2026", "Esquema Sevilla CARP + Dos Hermanas"),
        ("T2A.2", "Hito 2A", "Tabla IP completa, 5 VLANs/sede (10.10.x y 10.20.x), trunking y reglas pfSense", "PAR · SAD", "David Gutiérrez", "Alejandro Gómez", "12/12/2026", "19/12/2026", "Tabla IP + matriz filtrado inter-VLAN"),
        ("T2B.1", "Hito 2B", "Diagrama E/R, modelo relacional normalizado, diccionario y permisos SGBD", "ABD", "David Gutiérrez", "Alejandro Gómez", "07/01/2027", "18/01/2027", "E/R + SQL + mínimos privilegios BD"),
        ("T2B.2", "Hito 2B", "Wireframes de citas/expedientes, navegación, 5 roles y arq. Nginx+PHP-FPM", "IAW", "Alejandro Gómez", "David Gutiérrez", "07/01/2027", "22/01/2027", "Prototipos UI + mapa rutas + arq. web"),
        ("T3.1", "Hito 3", "Despliegue Proxmox VE, VMs (pfSense, WS Core DC1), LXC y medición de RAM", "ASO", "David Gutiérrez", "Alejandro Gómez", "23/01/2027", "05/02/2027", "8 máquinas base (< 9 GB RAM)"),
        ("T3.2", "Hito 3", "Active Directory (grupos/GPO), scripts PS/Bash, DNS (dir./inv.), DHCP y ficheros", "ASO · SRI", "Alejandro Gómez", "David Gutiérrez", "25/01/2027", "10/02/2027", "AD, DNS/DHCP, ficheros y SSH clave"),
        ("T3.3", "Hito 3", "Entorno de contenedores LXC y base de automatización Ansible / entorno cloud", "Optativa · ASO", "David Gutiérrez", "Alejandro Gómez", "01/02/2027", "12/02/2027", "Contenedores e inventario Ansible"),
        ("T4.1", "Hito 4", "Clúster MariaDB Galera (3 nodos), HAProxy+Keepalived (VIP) e integración web", "ABD · IAW", "David Gutiérrez", "Alejandro Gómez", "12/02/2027", "18/02/2027", "MVP web conectado a Galera por roles"),
        ("T4.2", "Hito 4", "Perímetro seguro: pfSense, VPN IPsec/strongSwan, OpenVPN 2FA, CA SSL/TLS y VLANs", "SAD · SRI", "Alejandro Gómez", "David Gutiérrez", "12/02/2027", "19/02/2027", "VPN 2FA, HTTPS y aislamiento VLAN"),
        ("T5.1", "Hito 5", "Copias automatizadas 3-2-1 cifradas (AES-256 / mariabackup) y acta restauración", "SAD · ABD", "Alejandro Gómez", "David Gutiérrez", "22/02/2027", "26/03/2027", "Backups 3-2-1 + réplica + acta mensual"),
        ("T5.2", "Hito 5", "Bastionado (Suricata, Fail2ban, TLS), Nmap/OpenVAS, syslog y Zabbix+Grafana", "SAD · ASO", "David Gutiérrez", "Alejandro Gómez", "01/03/2027", "05/04/2027", "Escaneo limpio y alertas Telegram"),
        ("T5.3", "Hito 5", "Automatización integral con Ansible y revisión final de costes y viabilidad", "ASO · IPE II", "Alejandro Gómez", "David Gutiérrez", "22/03/2027", "09/04/2027", "Playbooks reproducibles y anexo costes"),
        ("T6.1", "Hito 6", "Simulación 3 caídas HA (Galera, VPN, Sevilla), RTO/RPO, carga e incidencias", "SAD · ABD", "David Gutiérrez", "Alejandro Gómez", "10/04/2027", "22/04/2027", "Plan contingencia (RTO<1h, RPO=0)"),
        ("T6.2", "Hito 6", "Redacción del Resumen Ejecutivo (Abstract) en inglés y vídeo demo de respaldo", "Inglés · PIASIR", "Alejandro Gómez", "David Gutiérrez", "15/04/2027", "26/04/2027", "Abstract revisado y vídeo grabado"),
        ("T7.1", "Hito 7", "Memoria Final en PDF, declaración explícita de uso de IA y cierre GitHub (v1.0)", "PIASIR · Todos", "David Gutiérrez", "Alejandro Gómez", "26/04/2027", "04/05/2027", "Memoria PDF y release v1.0 en GitHub"),
        ("T7.2", "Hito 7", "Presentación visual ejecutiva (máx. 10 min) y entrega cerrada en Classroom", "PIASIR · IPE II", "Alejandro Gómez", "David Gutiérrez", "28/04/2027", "05/05/2027", "Entrega cerrada 7 días antes defensa"),
        ("T8.1", "Hito 8", "Ensayo general de exposición (10–15 min) y checklist demo en vivo (fallos HA)", "Todos", "Ambos (DGS y AGR)", "Equitativo", "06/05/2027", "11/05/2027", "Ensayo cronometrado y lab verificado"),
        ("T8.2", "Hito 8", "Defensa Pública presencial ante Tribunal (exposición + demo + preguntas)", "Todos", "Ambos (DGS y AGR)", "Equitativo", "12/05/2027", "12/05/2027", "Defensa completada ante Tribunal"),
    ]

    for idx, t in enumerate(tareas):
        tid, hito, titulo, mods, lead, apoyo, ini, lim, entr = t
        if "David" in lead:
            lead_cell = {"text": lead, "fill": "DBEAFE", "bold": True, "color": "1E40AF", "size": 15}
        elif "Alejandro" in lead:
            lead_cell = {"text": lead, "fill": "EDE9FE", "bold": True, "color": "5B21B6", "size": 15}
        else:
            lead_cell = {"text": lead, "fill": "DCFCE7", "bold": True, "color": "166534", "size": 15}

        tasks_rows.append([
            {"text": tid, "bold": True, "size": 14},
            {"text": hito, "size": 14},
            {"text": titulo, "size": 14},
            {"text": mods, "bold": True, "color": "334155", "size": 13},
            lead_cell,
            {"text": apoyo, "size": 14},
            {"text": ini, "size": 13, "align": "center"},
            {"text": lim, "bold": True, "size": 13, "align": "center"},
            {"text": entr, "size": 13},
        ])

    parts.append(w_table(tasks_w, tasks_rows, header_rows=1, cell_pad_v=32, cell_pad_h=60))

    # Pagina final: Cronograma Gantt + Flujo en GitHub
    parts.append(w_page_break())
    parts.append(w_section_heading("3. Cronograma Visual por Fases (Septiembre 2026 – Mayo 2027)"))

    gantt_w = [4700, 1698] + [1000] * 9  # 4700 + 1698 + 9000 = 15398
    months = ["Sep 26", "Oct 26", "Nov 26", "Dic 26", "Ene 27", "Feb 27", "Mar 27", "Abr 27", "May 27"]
    gantt_rows = [
        [{"text": "Hito / Fase Oficial", "align": "left"}, {"text": "Límite", "align": "center"}] +
        [{"text": m, "align": "center"} for m in months]
    ]

    gantt_data = [
        ("Hito 0 · Análisis y Viabilidad (T0.1–T0.2)", "30 Sep 2026", [1, 0, 0, 0, 0, 0, 0, 0, 0]),
        ("Hito 1 · Validación Anteproyecto (T1.1–T1.2)", "12 Dic 2026", [0, 1, 1, 1, 0, 0, 0, 0, 0]),
        ("Hito 2A · Diseño Red y VLANs (T2A.1–T2A.2)", "19 Dic 2026", [0, 0, 0, 1, 0, 0, 0, 0, 0]),
        ("Hito 2B · Datos y Boceto Web (T2B.1–T2B.2)", "22 Ene 2027", [0, 0, 0, 0, 1, 0, 0, 0, 0]),
        ("Hito 3 · Sistemas y Servicios Base (T3.1–T3.3)", "5–12 Feb 2027", [0, 0, 0, 0, 1, 1, 0, 0, 0]),
        ("Hito 4 · Prototipo Integrado MVP (T4.1–T4.2)", "19 Feb 2027", [0, 0, 0, 0, 0, 1, 0, 0, 0]),
        ("Hito 5 · Bastionado, 3-2-1 y Audit. (T5.1–T5.3)", "9 Abr 2027", [0, 0, 0, 0, 0, 1, 1, 1, 0]),
        ("Hito 6 · Pruebas Fallo e Inglés (T6.1–T6.2)", "26 Abr 2027", [0, 0, 0, 0, 0, 0, 0, 1, 0]),
        ("Hito 7 · Entrega Final Cerrada (T7.1–T7.2)", "5 May 2027", [0, 0, 0, 0, 0, 0, 0, 1, 1]),
        ("Hito 8 · Defensa Pública Tribunal (T8.1–T8.2)", "12 May 2027", [0, 0, 0, 0, 0, 0, 0, 0, 2]),
    ]

    for label, due, bars in gantt_data:
        row = [{"text": label, "bold": True, "size": 15}, {"text": due, "align": "center", "size": 15}]
        for b in bars:
            if b == 1:
                row.append({"text": "■", "fill": "2563EB", "color": "FFFFFF", "align": "center", "bold": True, "size": 15})
            elif b == 2:
                row.append({"text": "★ 12/05", "fill": "0F766E", "color": "FFFFFF", "align": "center", "bold": True, "size": 14})
            else:
                row.append({"text": "", "align": "center"})
        gantt_rows.append(row)

    parts.append(w_table(gantt_w, gantt_rows, header_rows=1, cell_pad_v=55, cell_pad_h=55))

    parts.append(w_section_heading("4. Organización y Seguimiento en GitHub"))
    gh_w = [3400, 11998]
    gh_rows = [
        ["Elemento en GitHub", "Configuración aplicada al proyecto CliniNet HA"],
        [{"text": "Milestones (Hitos)", "bold": True}, "9 hitos oficiales (Hito 0 a Hito 8) con fechas límite exactas sincronizadas con el Calendario Oficial ASIR 2026/2027."],
        [{"text": "Issues y Plantilla YAML", "bold": True}, "22 Issues trazables (T0.1–T8.2) con módulo ASIR, responsable asignado, fechas y entregable verificable (.github/ISSUE_TEMPLATE/tarea-proyecto.yml)."],
        [{"text": "Tablero GitHub Projects", "bold": True}, "Flujo Kanban en 5 columnas: Backlog  →  Por hacer  →  En progreso  →  En revisión (Co-autor)  →  Completado."],
        [{"text": "Etiquetas (Labels)", "bold": True}, "Por módulo (PIASIR, PAR, ASO, SRI, IAW, ABD, SAD, IPE II, Optativa, Inglés) y por responsable (Lead: David, Lead: Alejandro, Equipo: Ambos)."],
        [{"text": "Equilibrio de carga", "bold": True}, "David Gutiérrez lidera 10 tareas y Alejandro Gómez lidera 10 tareas, con revisión cruzada mutua en todas y ejecución conjunta del Hito 8 (Defensa)."],
    ]
    parts.append(w_table(gh_w, gh_rows, header_rows=1, cell_pad_v=60, cell_pad_h=90))

    parts.append(w_p(
        "CliniNet HA · Planificación Oficial ASIR 2026/2027 · David Gutiérrez Salinas & Alejandro Gómez Romero · IES Antonio Machado (Sevilla)",
        italic=True, color="64748B", size_half_pt=15, align="right", space_before=120, space_after=0
    ))

    sect_pr = (
        '<w:sectPr>'
        '<w:pgSz w:w="%d" w:h="%d" w:orient="landscape"/>'
        '<w:pgMar w:top="%d" w:right="%d" w:bottom="%d" w:left="%d" w:header="400" w:footer="400" w:gutter="0"/>'
        '</w:sectPr>'
    ) % (PAGE_W, PAGE_H, MARGIN_Y, MARGIN_X, MARGIN_Y, MARGIN_X)

    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:body>' + "".join(parts) + sect_pr + '</w:body></w:document>'
    )


def create_docx(path):
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '</Types>'
    )
    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
        'Target="word/document.xml"/>'
        '</Relationships>'
    )
    doc_xml = build_document_xml()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", rels)
        zf.writestr("word/document.xml", doc_xml)


if __name__ == "__main__":
    create_docx(DOCX_PATH)
    print("Generado:", DOCX_PATH)
