from datetime import datetime, timedelta
import json
import os
import streamlit as st

st.set_page_config(page_title="Frumix ERP B2B — FRUMIX C.A.", layout="wide")

DATA_FILE = "frumix_erp_data.json"

USERS = {
    "dueno": {
        "pass": "Frumix2026*",
        "name": "Director General",
        "role": "Dirección / Vendedor Principal",
    },
    "ventas": {
        "pass": "Ventas2026*",
        "name": "Ventas B2B / HORECA",
        "role": "Ventas",
    },
    "operaciones": {
        "pass": "Operaciones2026*",
        "name": "Pedidos y Despacho",
        "role": "Operaciones",
    },
    "contabilidad": {
        "pass": "Conta2026*",
        "name": "Contabilidad",
        "role": "Contabilidad y Finanzas",
    },
}

KEY_ACCOUNTS_17 = [
    "Bullking",
    "Central Madeirense",
    "Supermercado Euros",
    "Ladimir",
    "Supermercados Luxor",
    "Mercato",
    "Plan Suárez",
    "Río Caracas",
    "Río Margarita",
    "Río Vida",
    "Sigo",
    "Tierra Santa",
    "Super 900",
    "Todo Hogar",
    "Viva",
    "Wilmer",
    "Paramo Cold 2024",
]

CLASSIFICATIONS = [
    "Estándar / B2B",
    "Detalle",
    "Premium",
    "Merma",
]

COLD_ROOMS = [
    "Cámara Fría #1 (0°C - 2°C)",
    "Cámara Fría #2 (0°C - 4°C)",
    "Cámara Fría #3 (-1°C - 1°C)",
]


def date_to_week(date_str: str) -> str:
    try:
        dt = datetime.strptime(date_str[:10], "%Y-%m-%d")
        iso_y, iso_w, _ = dt.isocalendar()
        return f"{iso_y}-W{iso_w:02d}"
    except Exception:
        return "2026-W49"


def date_to_month(date_str: str) -> str:
    try:
        return datetime.strptime(date_str[:10], "%Y-%m-%d").strftime("%Y-%m")
    except Exception:
        return "2026-12"


def format_caliber_display(has_caliber: bool, caliber_text: str) -> str:
    if not has_caliber:
        return "Sin calibre (No aplica)"
    clean = (caliber_text or "").strip()
    return clean if clean else "Con calibre (Por especificar)"


def default_data() -> dict:
    clients = [
        {
            "name": name,
            "channel": "Cuenta Clave B2B",
            "balance": 0.0,
        }
        for name in KEY_ACCOUNTS_17
    ]
    clients[0]["balance"] = 6420.0
    clients[1]["balance"] = 3100.0
    clients.append(
        {
            "name": "Hotel Altamira Suites & Dining",
            "channel": "HORECA",
            "balance": 890.0,
        }
    )

    lots = [
        {
            "code": "LOT-2026-01",
            "date": "2026-11-28",
            "cold_room": "Cámara Fría #1 (0°C - 2°C)",
            "product": "Manzana Roja Importada",
            "classification": "Premium",
            "has_caliber": False,
            "caliber_text": "",
            "kg_per_box": 18.0,
            "boxes": 140,
            "cost": 22.0,
            "price": 31.0,
        },
        {
            "code": "LOT-2026-02",
            "date": "2026-11-30",
            "cold_room": "Cámara Fría #1 (0°C - 2°C)",
            "product": "Manzana Royal Gala",
            "classification": "Detalle",
            "has_caliber": False,
            "caliber_text": "",
            "kg_per_box": 18.0,
            "boxes": 185,
            "cost": 20.5,
            "price": 29.0,
        },
        {
            "code": "LOT-2026-03",
            "date": "2026-12-01",
            "cold_room": "Cámara Fría #2 (0°C - 4°C)",
            "product": "Pera Packham Importada",
            "classification": "Estándar / B2B",
            "has_caliber": False,
            "caliber_text": "",
            "kg_per_box": 18.0,
            "boxes": 110,
            "cost": 21.0,
            "price": 30.0,
        },
        {
            "code": "LOT-2026-04",
            "date": "2026-12-02",
            "cold_room": "Cámara Fría #3 (-1°C - 1°C)",
            "product": "Uva Red Globe",
            "classification": "Premium",
            "has_caliber": False,
            "caliber_text": "",
            "kg_per_box": 8.2,
            "boxes": 95,
            "cost": 26.0,
            "price": 36.0,
        },
        {
            "code": "LOT-2026-05",
            "date": "2026-12-02",
            "cold_room": "Cámara Fría #3 (-1°C - 1°C)",
            "product": "Uva Crimson Seedless",
            "classification": "Detalle",
            "has_caliber": False,
            "caliber_text": "",
            "kg_per_box": 8.2,
            "boxes": 75,
            "cost": 27.5,
            "price": 38.0,
        },
        {
            "code": "LOT-2026-06",
            "date": "2026-12-03",
            "cold_room": "Cámara Fría #2 (0°C - 4°C)",
            "product": "Kiwi Hayward",
            "classification": "Estándar / B2B",
            "has_caliber": False,
            "caliber_text": "",
            "kg_per_box": 9.0,
            "boxes": 65,
            "cost": 24.0,
            "price": 34.5,
        },
        {
            "code": "LOT-2026-07",
            "date": "2026-12-03",
            "cold_room": "Cámara Fría #3 (-1°C - 1°C)",
            "product": "Cerezas / Arándanos / Nectarinas",
            "classification": "Premium",
            "has_caliber": False,
            "caliber_text": "",
            "kg_per_box": 5.0,
            "boxes": 50,
            "cost": 28.0,
            "price": 41.0,
        },
    ]

    orders = [
        {
            "num": "PED-2026-101",
            "date": "2026-12-04",
            "client": "Bullking",
            "product": "Manzana Roja Importada",
            "classification": "Premium",
            "has_caliber": False,
            "caliber_text": "",
            "cold_room": "Cámara Fría #1 (0°C - 2°C)",
            "boxes": 60,
            "total": 1860.0,
            "saneo": True,
            "despacho_estado": "Despachado",
            "driver": "Unidad 02 - Caracas",
            "dispatch_time": "2026-12-04 10:15",
        },
        {
            "num": "PED-2026-103",
            "date": "2026-12-05",
            "client": "Central Madeirense",
            "product": "Manzana Royal Gala",
            "classification": "Detalle",
            "has_caliber": False,
            "caliber_text": "",
            "cold_room": "Cámara Fría #1 (0°C - 2°C)",
            "boxes": 80,
            "total": 2320.0,
            "saneo": False,
            "despacho_estado": "En Preparación",
            "driver": "Por asignar",
            "dispatch_time": "-",
        },
        {
            "num": "PED-2026-104",
            "date": "2026-12-06",
            "client": "Hotel Altamira Suites & Dining",
            "product": "Uva Red Globe",
            "classification": "Premium",
            "has_caliber": False,
            "caliber_text": "",
            "cold_room": "Cámara Fría #3 (-1°C - 1°C)",
            "boxes": 20,
            "total": 720.0,
            "saneo": True,
            "despacho_estado": "Listo para Despacho",
            "driver": "Unidad 01 - Ruta Este",
            "dispatch_time": "-",
        },
    ]

    accounting = [
        {
            "Fecha": "2026-12-04",
            "Ref": "PED-2026-101",
            "Debe": "1103 Cuentas por Cobrar",
            "Haber": "4101 Ventas B2B",
            "Monto ($)": 1860.0,
        },
        {
            "Fecha": "2026-12-05",
            "Ref": "MER-001",
            "Debe": "5204 Mermas Perecederos",
            "Haber": "1105 Inventario Frutas",
            "Monto ($)": 88.0,
        },
    ]

    petty_cash = [
        {
            "Fecha": "2026-12-04",
            "Ref": "CC-001",
            "Tipo": "Reposición / Fondo",
            "Detalle": "Apertura / reposición caja chica almacén y despacho",
            "Monto ($)": 300.0,
        },
        {
            "Fecha": "2026-12-05",
            "Ref": "CC-002",
            "Tipo": "Gasto",
            "Detalle": "Precintos, etiquetas y material de saneo de cajas",
            "Monto ($)": -45.0,
        },
    ]

    bank_reconciliations = [
        {
            "Fecha": "2026-12-06",
            "Banco / Cuenta": "Banesco / Mercantil B2B",
            "Saldo Libros ($)": 12450.0,
            "Saldo Banco ($)": 12800.0,
            "Partidas Pendientes ($)": 350.0,
            "Diferencia Conciliada ($)": 0.0,
            "Estado": "Conciliado",
        }
    ]

    returns_log = [
        {
            "Fecha": "2026-12-05",
            "Pedido": "PED-2026-101",
            "Cajas": 2,
            "Área Responsable": "Almacén / Saneo Previo",
            "Chofer": "Exonerado",
        }
    ]

    audit = [
        {
            "Hora": "2026-12-06 08:30",
            "Usuario": "Sistema Frumix",
            "Acción": "Inicio",
            "Detalle": "Sistema FRUMIX C.A. cargado con edición completa en todos los módulos.",
        }
    ]

    return {
        "clients": clients,
        "lots": lots,
        "orders": orders,
        "shrinkage_total": 88.0,
        "quote_seq": 205,
        "accounting": accounting,
        "petty_cash": petty_cash,
        "bank_reconciliations": bank_reconciliations,
        "returns_log": returns_log,
        "audit": audit,
    }


def save_persistent_data():
    payload = {
        "clients": st.session_state.clients,
        "lots": st.session_state.lots,
        "orders": st.session_state.orders,
        "shrinkage_total": st.session_state.shrinkage_total,
        "quote_seq": st.session_state.quote_seq,
        "accounting": st.session_state.accounting,
        "petty_cash": st.session_state.petty_cash,
        "bank_reconciliations": st.session_state.bank_reconciliations,
        "returns_log": st.session_state.returns_log,
        "audit": st.session_state.audit,
    }
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def init_state():
    if "auth_user" not in st.session_state:
        st.session_state.auth_user = None

    if "loaded_from_disk" not in st.session_state:
        data = default_data()
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                if isinstance(saved, dict):
                    data.update(saved)
            except Exception:
                pass
        for k, v in data.items():
            st.session_state[k] = v
        st.session_state.loaded_from_disk = True


def add_audit(action: str, detail: str):
    u = st.session_state.auth_user
    who = f"{u['name']} ({u['role']})" if u else "Usuario"
    st.session_state.audit.insert(
        0,
        {
            "Hora": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Usuario": who,
            "Acción": action,
            "Detalle": detail,
        },
    )
    save_persistent_data()


def build_daily_summary(orders: list) -> list:
    grouped = {}
    for o in orders:
        d = o.get("date", datetime.now().strftime("%Y-%m-%d"))
        if d not in grouped:
            grouped[d] = {
                "Fecha": d,
                "Semana": date_to_week(d),
                "Pedidos Realizados": 0,
                "Total Cajas": 0,
                "Despachados": 0,
                "Pendientes Despacho": 0,
                "Monto Total ($)": 0.0,
            }
        grouped[d]["Pedidos Realizados"] += 1
        grouped[d]["Total Cajas"] += int(o.get("boxes", 0))
        if o.get("despacho_estado") == "Despachado":
            grouped[d]["Despachados"] += 1
        else:
            grouped[d]["Pendientes Despacho"] += 1
        grouped[d]["Monto Total ($)"] = round(
            grouped[d]["Monto Total ($)"] + float(o.get("total", 0.0)), 2
        )

    rows = []
    for d in sorted(grouped.keys(), reverse=True):
        item = grouped[d]
        item["Monto Total ($)"] = f"${item['Monto Total ($)']:,.2f}"
        rows.append(item)
    return rows


def build_weekly_summary(orders: list) -> list:
    grouped = {}
    for o in orders:
        d = o.get("date", datetime.now().strftime("%Y-%m-%d"))
        w = date_to_week(d)
        if w not in grouped:
            grouped[w] = {
                "Semana": w,
                "Pedidos Realizados": 0,
                "Total Cajas": 0,
                "Despachados": 0,
                "Pendientes Despacho": 0,
                "Monto Total ($)": 0.0,
            }
        grouped[w]["Pedidos Realizados"] += 1
        grouped[w]["Total Cajas"] += int(o.get("boxes", 0))
        if o.get("despacho_estado") == "Despachado":
            grouped[w]["Despachados"] += 1
        else:
            grouped[w]["Pendientes Despacho"] += 1
        grouped[w]["Monto Total ($)"] = round(
            grouped[w]["Monto Total ($)"] + float(o.get("total", 0.0)), 2
        )

    rows = []
    for w in sorted(grouped.keys(), reverse=True):
        item = grouped[w]
        item["Monto Total ($)"] = f"${item['Monto Total ($)']:,.2f}"
        rows.append(item)
    return rows


def build_quote_html(
    cot_num: str,
    cot_date: str,
    valid_until: str,
    client_name: str,
    tarifa_label: str,
    fruit_name: str,
    classification: str,
    caliber_display: str,
    boxes: int,
    unit_price: float,
    price_per_kg: float,
    margin_pct: float,
    subtotal: float,
) -> str:
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>{cot_num} — FRUMIX C.A.</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 24px; color: #1f2937; }}
  .hdr {{ display: flex; justify-content: space-between; border-bottom: 3px solid #714B67; padding-bottom: 12px; margin-bottom: 14px; }}
  .brand-wrap {{ display: flex; align-items: center; gap: 10px; }}
  .bars {{ width: 12px; height: 42px; display: flex; flex-direction: column; border-radius: 3px; overflow: hidden; }}
  .b1 {{ flex: 1; background: #e11d48; }}
  .b2 {{ flex: 1; background: #16a34a; }}
  .b3 {{ flex: 1; background: #f59e0b; }}
  .brand {{ font-size: 22px; font-weight: 900; }}
  .rif {{ font-size: 12px; color: #4b5563; }}
  .meta {{ text-align: right; font-size: 12px; line-height: 1.5; }}
  .legend {{ background: #f8fafc; border-left: 4px solid #017E84; padding: 10px; font-size: 12px; margin-bottom: 14px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 12px; margin-bottom: 20px; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 8px; text-align: left; }}
  th {{ background: #f1f5f9; }}
  .foot {{ display: flex; justify-content: space-around; align-items: center; margin-top: 28px; }}
  .sig {{ width: 220px; border-top: 1px solid #1f2937; text-align: center; padding-top: 6px; font-size: 12px; }}
  .seal {{ border: 2.5px solid #714B67; color: #714B67; padding: 8px 14px; border-radius: 8px; font-weight: 800; font-size: 12px; text-align: center; }}
</style>
</head>
<body>
  <div class="hdr">
    <div class="brand-wrap">
      <div class="bars"><div class="b1"></div><div class="b2"></div><div class="b3"></div></div>
      <div>
        <div class="brand">FRUMIX C.A.</div>
        <div class="rif">RIF: J-40985632-1 • Importación y Distribución B2B</div>
      </div>
    </div>
    <div class="meta">
      <div><b>Cotización N°:</b> {cot_num}</div>
      <div><b>Fecha Emisión:</b> {cot_date}</div>
      <div><b>Vence el:</b> {valid_until}</div>
    </div>
  </div>
  <div class="legend">
    <b>Leyenda Institucional de Calidad:</b> Fruta importada seleccionada bajo cadena de frío controlada. Condición y calibre definidos por operación y sujetos a disponibilidad FIFO.
  </div>
  <p style="font-size:12px;"><b>Cliente / Cuenta Clave:</b> {client_name} &nbsp;|&nbsp; <b>Tarifa:</b> {tarifa_label}</p>
  <table>
    <thead>
      <tr><th>Fruta</th><th>Condición</th><th>Calibre</th><th>Cajas</th><th>Precio Caja ($)</th><th>Precio / Kg ($)</th><th>Margen (%)</th><th>Subtotal ($)</th></tr>
    </thead>
    <tbody>
      <tr>
        <td>{fruit_name}</td>
        <td>{classification}</td>
        <td>{caliber_display}</td>
        <td>{boxes}</td>
        <td>${unit_price:,.2f}</td>
        <td>${price_per_kg:,.2f}</td>
        <td>{margin_pct:.1f}%</td>
        <td><b>${subtotal:,.2f}</b></td>
      </tr>
    </tbody>
  </table>
  <div class="foot">
    <div class="sig"><b>Gerencia de Ventas</b><br>Firma y Aprobación Comercial</div>
    <div class="seal">SELLO OFICIAL FRUMIX<br>CALIDAD &amp; DESPACHO B2B</div>
  </div>
</body>
</html>"""


init_state()

if not st.session_state.auth_user:
    st.title("Frumix ERP B2B — FRUMIX C.A.")
    st.caption("RIF: J-40985632-1 • Acceso Seguro por Rol")
    with st.form("login_form"):
        username = (
            st.text_input(
                "Usuario", placeholder="dueno, ventas, operaciones, contabilidad"
            )
            .strip()
            .lower()
        )
        password = st.text_input("Contraseña", type="password")
        submitted = st.form_submit_button("Entrar al Sistema")
        if submitted:
            if username in USERS and USERS[username]["pass"] == password:
                st.session_state.auth_user = {"username": username, **USERS[username]}
                add_audit("Acceso", f"Inicio de sesión ({username}).")
                st.rerun()
            else:
                st.error("Usuario o contraseña incorrectos.")

    st.info(
        "Claves de acceso:\n"
        "- `dueno` / `Frumix2026*` (Dirección / Vendedor Principal)\n"
        "- `ventas` / `Ventas2026*` (Ventas B2B y HORECA)\n"
        "- `operaciones` / `Operaciones2026*` (Pedidos y Despacho)\n"
        "- `contabilidad` / `Conta2026*` (Contabilidad y Cobranzas)"
    )
    st.stop()

user = st.session_state.auth_user
top_col1, top_col2 = st.columns([4, 1])
with top_col1:
    st.markdown(f"### Frumix ERP B2B — {user['name']} ({user['role']})")
with top_col2:
    if st.button("Cerrar sesión"):
        add_audit("Salida", "Cierre de sesión.")
        st.session_state.auth_user = None
        st.rerun()

petty_balance = round(
    sum(float(x.get("Monto ($)", 0.0)) for x in st.session_state.petty_cash), 2
)

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Tablero",
    "Área de Ventas",
    "Cámaras de Frío y Pedidos",
    "Área de Despacho",
    "Mermas / Dev.",
    "Área Contable",
])

with tab1:
    total_sales = sum(float(o.get("total", 0.0)) for o in st.session_state.orders)
    total_boxes = sum(int(l.get("boxes", 0)) for l in st.session_state.lots)
    total_ar = sum(float(c.get("balance", 0.0)) for c in st.session_state.clients)
    dispatched_count = sum(
        1 for o in st.session_state.orders if o.get("despacho_estado") == "Despachado"
    )

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    c1.metric("Pedidos Totales", f"{len(st.session_state.orders)}")
    c2.metric("Despachados", f"{dispatched_count}")
    c3.metric("Ventas ($)", f"${total_sales:,.2f}")
    c4.metric("Cámaras Frío (Cajas)", f"{total_boxes}")
    c5.metric("Por Cobrar ($)", f"${total_ar:,.2f}")
    c6.metric("Caja Chica ($)", f"${petty_balance:,.2f}")

    st.subheader("Listado de Pedidos Realizados por Día")
    st.table(build_daily_summary(st.session_state.orders))

    st.subheader("Listado de Pedidos Realizados por Semana")
    st.table(build_weekly_summary(st.session_state.orders))

with tab2:
    st.subheader("Cotización / Lista de Precios Oficial Frumix")
    client_names = [c["name"] for c in st.session_state.clients]
    fruit_labels = [
        f"{l['product']} | Condición: {l.get('classification', 'Estándar / B2B')} | {format_caliber_display(bool(l.get('has_caliber', False)), l.get('caliber_text', ''))} - Base ${l['price']:.2f}"
        for l in st.session_state.lots
    ]

    cot_client = st.selectbox("Cuenta Clave / Cliente", client_names, key="cot_cli")
    cot_tarifa = st.selectbox(
        "Tarifa",
        [
            "Tarifa A (Mayorista)",
            "Tarifa B (Regular)",
            "Tarifa C (Preferencial / HORECA)",
        ],
        key="cot_tar",
    )
    cot_lot_idx = st.selectbox(
        "Seleccionar Fruta del Catálogo",
        range(len(st.session_state.lots)),
        format_func=lambda i: fruit_labels[i],
        key="cot_lot",
    )
    chosen_lot = st.session_state.lots[cot_lot_idx]

    c_opt1, c_opt2, c_opt3 = st.columns(3)
    with c_opt1:
        cot_class = st.selectbox(
            "Condición de la Fruta",
            CLASSIFICATIONS,
            index=CLASSIFICATIONS.index(chosen_lot.get("classification", "Estándar / B2B"))
            if chosen_lot.get("classification", "Estándar / B2B") in CLASSIFICATIONS
            else 0,
            key="cot_class",
        )
    with c_opt2:
        cot_has_cal = st.checkbox(
            "Esta fruta lleva calibre",
            value=bool(chosen_lot.get("has_caliber", False)),
            key="cot_has_cal",
        )
    with c_opt3:
        cot_cal_val = st.text_input(
            "Indicar Calibre (si lleva calibre)",
            value=chosen_lot.get("caliber_text", ""),
            disabled=not cot_has_cal,
            placeholder="Escribe el calibre aquí",
            key="cot_cal_val",
        )

    caliber_display = format_caliber_display(cot_has_cal, cot_cal_val)

    factor = (
        0.95
        if cot_tarifa.startswith("Tarifa A")
        else (0.97 if cot_tarifa.startswith("Tarifa C") else 1.0)
    )
    suggested_price = round(float(chosen_lot["price"]) * factor, 2)

    q_col1, q_col2, q_col3 = st.columns(3)
    with q_col1:
        cot_qty = st.number_input("Cantidad de Cajas", min_value=1, value=25, key="cot_qty")
    with q_col2:
        unit_price = st.number_input(
            "Precio Caja en Tiempo Real ($)",
            min_value=0.01,
            value=float(suggested_price),
            step=0.5,
            key="cot_unit_price",
        )
    with q_col3:
        cot_date = st.date_input(
            "Fecha de Emisión / Pedido", value=datetime.now().date(), key="cot_date"
        )

    kg_box = max(0.1, float(chosen_lot.get("kg_per_box", 18.0)))
    price_per_kg = round(float(unit_price) / kg_box, 2)
    cost_box = float(chosen_lot.get("cost", 0.0))
    margin_pct = (
        round(((float(unit_price) - cost_box) / float(unit_price)) * 100.0, 1)
        if unit_price > 0
        else 0.0
    )
    sub_val = round(float(unit_price) * int(cot_qty), 2)
    cot_num = f"COT-2026-{st.session_state.quote_seq}"
    valid_until = (cot_date + timedelta(days=3)).strftime("%Y-%m-%d")

    st.markdown("---")
    st.markdown("### **FRUMIX C.A.** — *RIF: J-40985632-1*")
    st.caption(
        f"Cotización N°: **{cot_num}** | Fecha Emisión: **{cot_date.strftime('%Y-%m-%d')}** | Vigente a partir de hoy | Vence el: **{valid_until}**"
    )
    st.info(
        "Leyenda institucional de calidad: Fruta importada seleccionada bajo cadena de frío controlada. Condición y calibre definidos por operación y sujetos a disponibilidad FIFO."
    )
    st.table([
        {
            "Cliente": cot_client,
            "Tarifa": cot_tarifa,
            "Fruta": chosen_lot["product"],
            "Condición": cot_class,
            "Calibre": caliber_display,
            "Cajas": cot_qty,
            "Precio Caja ($)": f"${float(unit_price):,.2f}",
            "Precio / Kg ($)": f"${price_per_kg:,.2f}",
            "Margen (%)": f"{margin_pct:.1f}%",
            "Subtotal ($)": f"${sub_val:,.2f}",
        }
    ])
    f_col1, f_col2 = st.columns(2)
    f_col1.markdown(
        "**___________________________**\n**Gerencia de Ventas**\nFirma y Aprobación Comercial"
    )
    f_col2.markdown("```\nSELLO OFICIAL FRUMIX\nCALIDAD Y DESPACHO B2B\n```")

    quote_html = build_quote_html(
        cot_num=cot_num,
        cot_date=cot_date.strftime("%Y-%m-%d"),
        valid_until=valid_until,
        client_name=cot_client,
        tarifa_label=cot_tarifa,
        fruit_name=chosen_lot["product"],
        classification=cot_class,
        caliber_display=caliber_display,
        boxes=int(cot_qty),
        unit_price=float(unit_price),
        price_per_kg=price_per_kg,
        margin_pct=margin_pct,
        subtotal=sub_val,
    )
    st.download_button(
        label="Descargar Cotización Oficial (HTML Imprimible)",
        data=quote_html,
        file_name=f"{cot_num}_FRUMIX.html",
        mime="text/html",
    )

    if st.button("Emitir y Guardar Cotización como Pedido"):
        if chosen_lot["boxes"] < cot_qty:
            st.error("Stock insuficiente en la fruta seleccionada.")
        else:
            chosen_lot["boxes"] -= cot_qty
            chosen_lot["classification"] = cot_class
            chosen_lot["has_caliber"] = cot_has_cal
            chosen_lot["caliber_text"] = cot_cal_val.strip() if cot_has_cal else ""

            for c in st.session_state.clients:
                if c["name"] == cot_client:
                    c["balance"] += sub_val
            d_str = cot_date.strftime("%Y-%m-%d")
            st.session_state.orders.insert(
                0,
                {
                    "num": cot_num,
                    "date": d_str,
                    "client": cot_client,
                    "product": chosen_lot["product"],
                    "classification": cot_class,
                    "has_caliber": cot_has_cal,
                    "caliber_text": cot_cal_val.strip() if cot_has_cal else "",
                    "cold_room": chosen_lot.get("cold_room", COLD_ROOMS[0]),
                    "boxes": cot_qty,
                    "total": sub_val,
                    "saneo": False,
                    "despacho_estado": "Listo para Despacho",
                    "driver": "Por asignar",
                    "dispatch_time": "-",
                },
            )
            st.session_state.accounting.insert(
                0,
                {
                    "Fecha": d_str,
                    "Ref": cot_num,
                    "Debe": "1103 Cuentas por Cobrar",
                    "Haber": "4101 Ventas B2B",
                    "Monto ($)": sub_val,
                },
            )
            st.session_state.quote_seq += 1
            add_audit(
                "Cotización / Pedido",
                f"Emitida {cot_num} ({d_str}) para {cot_client} | {chosen_lot['product']} | Condición: {cot_class} | {caliber_display} | {cot_qty} cajas (${sub_val:,.2f}).",
            )
            st.success("Cotización emitida, guardada y anotada en pedidos y despacho.")
            st.rerun()

    st.markdown("---")
    st.subheader("Flujo y Frecuencia de Pedidos por Cliente (Semanal y Mensual)")
    available_weeks = sorted(
        {date_to_week(o.get("date", "")) for o in st.session_state.orders}
        | {date_to_week(datetime.now().strftime("%Y-%m-%d"))},
        reverse=True,
    )
    available_months = sorted(
        {date_to_month(o.get("date", "")) for o in st.session_state.orders}
        | {date_to_month(datetime.now().strftime("%Y-%m-%d"))},
        reverse=True,
    )

    f_col_a, f_col_b = st.columns(2)
    with f_col_a:
        sel_week = st.selectbox("Semana a evaluar", available_weeks, key="flow_week")
    with f_col_b:
        sel_month = st.selectbox("Mes a evaluar", available_months, key="flow_month")

    client_flow_rows = []
    for c in st.session_state.clients:
        cname = c["name"]
        c_orders = [o for o in st.session_state.orders if o.get("client") == cname]
        w_cnt = sum(1 for o in c_orders if date_to_week(o.get("date", "")) == sel_week)
        m_cnt = sum(1 for o in c_orders if date_to_month(o.get("date", "")) == sel_month)
        c_boxes = sum(int(o.get("boxes", 0)) for o in c_orders)
        c_amt = sum(float(o.get("total", 0.0)) for o in c_orders)
        last_d = max((o.get("date", "-") for o in c_orders), default="-")
        client_flow_rows.append({
            "Cliente": cname,
            "Segmento": c.get("channel", "Cuenta Clave B2B"),
            f"Pedidos ({sel_week})": w_cnt,
            f"Pedidos ({sel_month})": m_cnt,
            "Pedidos Históricos": len(c_orders),
            "Cajas Pedidas": c_boxes,
            "Monto Total ($)": f"${c_amt:,.2f}",
            "Saldo ($)": f"${float(c.get('balance', 0.0)):,.2f}",
            "Último Pedido": last_d,
        })
    st.table(client_flow_rows)

    st.markdown("---")
    st.subheader("Editar Cliente o Agregar Cliente Nuevo")
    cli_edit_idx = st.selectbox(
        "Seleccionar Cliente a Editar",
        range(len(st.session_state.clients)),
        format_func=lambda i: f"{st.session_state.clients[i]['name']} (Saldo: ${float(st.session_state.clients[i].get('balance', 0.0)):,.2f})",
        key="cli_edit_sel",
    )
    target_cli = st.session_state.clients[cli_edit_idx]
    ce1, ce2, ce3 = st.columns(3)
    with ce1:
        ed_cli_name = st.text_input("Nombre Cliente", value=target_cli["name"], key="ed_cli_name")
    with ce2:
        ed_cli_chan = st.text_input("Segmento", value=target_cli.get("channel", "Cuenta Clave B2B"), key="ed_cli_chan")
    with ce3:
        ed_cli_bal = st.number_input("Saldo Pendiente ($)", value=float(target_cli.get("balance", 0.0)), step=10.0, key="ed_cli_bal")
    if st.button("Guardar Cambios del Cliente"):
        target_cli["name"] = ed_cli_name.strip() or target_cli["name"]
        target_cli["channel"] = ed_cli_chan.strip() or "Cuenta Clave B2B"
        target_cli["balance"] = round(float(ed_cli_bal), 2)
        add_audit("Edición Cliente", f"Actualizado {target_cli['name']} (Saldo: ${target_cli['balance']:,.2f}).")
        st.success("Cliente actualizado.")
        st.rerun()

    with st.expander("Agregar Nuevo Cliente"):
        nc1, nc2, nc3 = st.columns(3)
        with nc1:
            new_cli_name = st.text_input("Nombre del Nuevo Cliente", key="new_cli_name")
        with nc2:
            new_cli_chan = st.text_input("Segmento", value="Cuenta Clave B2B", key="new_cli_chan")
        with nc3:
            new_cli_bal = st.number_input("Saldo Inicial ($)", value=0.0, step=10.0, key="new_cli_bal")
        if st.button("Agregar Cliente"):
            if new_cli_name.strip():
                st.session_state.clients.append({
                    "name": new_cli_name.strip(),
                    "channel": new_cli_chan.strip() or "Cuenta Clave B2B",
                    "balance": round(float(new_cli_bal), 2),
                })
                add_audit("Nuevo Cliente", f"Agregado cliente {new_cli_name.strip()}.")
                st.success("Cliente agregado.")
                st.rerun()

with tab3:
    st.subheader("Cámaras de Frío y Edición Completa de Fruta (Condición, Calibre, Stock y Precios)")
    cfg_idx = st.selectbox(
        "Seleccionar Fruta para Editar",
        range(len(st.session_state.lots)),
        format_func=lambda i: f"{st.session_state.lots[i]['product']} | {st.session_state.lots[i].get('cold_room', COLD_ROOMS[0])} | Condición: {st.session_state.lots[i].get('classification', 'Estándar / B2B')} | {format_caliber_display(bool(st.session_state.lots[i].get('has_caliber', False)), st.session_state.lots[i].get('caliber_text', ''))}",
        key="cfg_fruit_sel",
    )
    cfg_lot = st.session_state.lots[cfg_idx]

    cfg_a1, cfg_a2, cfg_a3, cfg_a4 = st.columns(4)
    with cfg_a1:
        ed_product = st.text_input("Nombre de la Fruta", value=cfg_lot["product"], key="ed_product")
    with cfg_a2:
        new_cold_room = st.selectbox(
            "Cámara de Frío",
            COLD_ROOMS,
            index=COLD_ROOMS.index(cfg_lot.get("cold_room", COLD_ROOMS[0]))
            if cfg_lot.get("cold_room", COLD_ROOMS[0]) in COLD_ROOMS
            else 0,
            key="cfg_cold_room",
        )
    with cfg_a3:
        new_class = st.selectbox(
            "Condición de la Fruta",
            CLASSIFICATIONS,
            index=CLASSIFICATIONS.index(cfg_lot.get("classification", "Estándar / B2B"))
            if cfg_lot.get("classification", "Estándar / B2B") in CLASSIFICATIONS
            else 0,
            key="cfg_class",
        )
    with cfg_a4:
        new_has_cal = st.checkbox(
            "¿Esta fruta lleva calibre?",
            value=bool(cfg_lot.get("has_caliber", False)),
            key="cfg_has_cal",
        )

    cfg_b1, cfg_b2, cfg_b3, cfg_b4, cfg_b5 = st.columns(5)
    with cfg_b1:
        new_cal_text = st.text_input(
            "Calibre a asignar",
            value=cfg_lot.get("caliber_text", ""),
            disabled=not new_has_cal,
            placeholder="Escribe el calibre aquí",
            key="cfg_cal_text",
        )
    with cfg_b2:
        ed_boxes = st.number_input("Cajas en Cámara", min_value=0, value=int(cfg_lot.get("boxes", 0)), key="ed_boxes")
    with cfg_b3:
        ed_kg = st.number_input("Kg por Caja", min_value=0.1, value=float(cfg_lot.get("kg_per_box", 18.0)), step=0.5, key="ed_kg")
    with cfg_b4:
        ed_cost = st.number_input("Costo Caja ($)", min_value=0.0, value=float(cfg_lot.get("cost", 0.0)), step=0.5, key="ed_cost")
    with cfg_b5:
        ed_price = st.number_input("Precio Base Caja ($)", min_value=0.01, value=float(cfg_lot.get("price", 1.0)), step=0.5, key="ed_price")

    if st.button("Guardar Cambios de la Fruta / Cámara"):
        cfg_lot["product"] = ed_product.strip() or cfg_lot["product"]
        cfg_lot["cold_room"] = new_cold_room
        cfg_lot["classification"] = new_class
        cfg_lot["has_caliber"] = new_has_cal
        cfg_lot["caliber_text"] = new_cal_text.strip() if new_has_cal else ""
        cfg_lot["boxes"] = int(ed_boxes)
        cfg_lot["kg_per_box"] = float(ed_kg)
        cfg_lot["cost"] = float(ed_cost)
        cfg_lot["price"] = float(ed_price)
        add_audit(
            "Edición Fruta / Cámara",
            f"{cfg_lot['product']} -> {new_cold_room} | Condición: {new_class} | {format_caliber_display(new_has_cal, new_cal_text)} | Cajas: {int(ed_boxes)} | Precio: ${float(ed_price):,.2f}.",
        )
        st.success("Cambios de la fruta y cámara guardados.")
        st.rerun()

    with st.expander("Agregar Nueva Fruta a Cámara de Frío"):
        nf1, nf2, nf3 = st.columns(3)
        with nf1:
            new_fr_name = st.text_input("Nombre de la Fruta", key="new_fr_name")
        with nf2:
            new_fr_room = st.selectbox("Cámara de Frío", COLD_ROOMS, key="new_fr_room")
        with nf3:
            new_fr_class = st.selectbox("Condición Inicial", CLASSIFICATIONS, key="new_fr_class")
        nf4, nf5, nf6 = st.columns(3)
        with nf4:
            new_fr_has_cal = st.checkbox("Lleva calibre", value=False, key="new_fr_has_cal")
        with nf5:
            new_fr_cal = st.text_input("Calibre (si aplica)", disabled=not new_fr_has_cal, key="new_fr_cal")
        with nf6:
            new_fr_boxes = st.number_input("Cajas Iniciales", min_value=0, value=50, key="new_fr_boxes")
        nf7, nf8, nf9 = st.columns(3)
        with nf7:
            new_fr_kg = st.number_input("Kg por Caja", min_value=0.1, value=18.0, step=0.5, key="new_fr_kg")
        with nf8:
            new_fr_cost = st.number_input("Costo ($)", min_value=0.0, value=20.0, step=0.5, key="new_fr_cost")
        with nf9:
            new_fr_price = st.number_input("Precio Base ($)", min_value=0.01, value=30.0, step=0.5, key="new_fr_price")
        if st.button("Guardar Nueva Fruta"):
            if new_fr_name.strip():
                st.session_state.lots.append({
                    "code": f"LOT-2026-{10 + len(st.session_state.lots)}",
                    "date": datetime.now().strftime("%Y-%m-%d"),
                    "cold_room": new_fr_room,
                    "product": new_fr_name.strip(),
                    "classification": new_fr_class,
                    "has_caliber": new_fr_has_cal,
                    "caliber_text": new_fr_cal.strip() if new_fr_has_cal else "",
                    "kg_per_box": float(new_fr_kg),
                    "boxes": int(new_fr_boxes),
                    "cost": float(new_fr_cost),
                    "price": float(new_fr_price),
                })
                add_audit("Nueva Fruta", f"Agregada {new_fr_name.strip()} en {new_fr_room}.")
                st.success("Fruta agregada.")
                st.rerun()

    st.markdown("---")
    st.subheader("Anotación de Nuevo Pedido (Con Fecha, Condición, Calibre Manual y Stock en Cámara de Frío)")
    p_date = st.date_input(
        "Fecha del Pedido", value=datetime.now().date(), key="ord_date"
    )
    p_cli = st.selectbox(
        "Cliente / Cuenta Clave",
        [c["name"] for c in st.session_state.clients],
        key="ord_cli",
    )
    p_lot_idx = st.selectbox(
        "Fruta Disponible en Cámara de Frío",
        range(len(st.session_state.lots)),
        format_func=lambda i: (
            f"{st.session_state.lots[i]['product']} | {st.session_state.lots[i].get('cold_room', COLD_ROOMS[0])} | Condición:"
            f" {st.session_state.lots[i].get('classification', 'Estándar / B2B')} |"
            f" {format_caliber_display(bool(st.session_state.lots[i].get('has_caliber', False)), st.session_state.lots[i].get('caliber_text', ''))}"
            f" — Disp: {st.session_state.lots[i]['boxes']} cajas"
        ),
        key="ord_lot",
    )
    sel_p_lot = st.session_state.lots[p_lot_idx]

    p_c1, p_c2, p_c3 = st.columns(3)
    with p_c1:
        p_class = st.selectbox(
            "Condición para este Pedido",
            CLASSIFICATIONS,
            index=CLASSIFICATIONS.index(sel_p_lot.get("classification", "Estándar / B2B"))
            if sel_p_lot.get("classification", "Estándar / B2B") in CLASSIFICATIONS
            else 0,
            key="ord_class",
        )
    with p_c2:
        p_has_cal = st.checkbox(
            "Lleva calibre en este pedido",
            value=bool(sel_p_lot.get("has_caliber", False)),
            key="ord_has_cal",
        )
    with p_c3:
        p_cal_text = st.text_input(
            "Calibre del pedido (si lleva)",
            value=sel_p_lot.get("caliber_text", ""),
            disabled=not p_has_cal,
            key="ord_cal_text",
        )

    p_qty = st.number_input("Cantidad de Cajas", min_value=1, value=10, key="ord_qty")
    if st.button("Anotar Pedido"):
        l = st.session_state.lots[p_lot_idx]
        if l["boxes"] < p_qty:
            st.error("Stock insuficiente en la cámara de frío.")
        else:
            l["boxes"] -= p_qty
            l["classification"] = p_class
            l["has_caliber"] = p_has_cal
            l["caliber_text"] = p_cal_text.strip() if p_has_cal else ""

            tot = round(p_qty * l["price"], 2)
            for c in st.session_state.clients:
                if c["name"] == p_cli:
                    c["balance"] += tot
            d_str = p_date.strftime("%Y-%m-%d")
            num = f"PED-2026-{105 + len(st.session_state.orders)}"
            cal_disp = format_caliber_display(p_has_cal, p_cal_text)
            st.session_state.orders.insert(
                0,
                {
                    "num": num,
                    "date": d_str,
                    "client": p_cli,
                    "product": l["product"],
                    "classification": p_class,
                    "has_caliber": p_has_cal,
                    "caliber_text": p_cal_text.strip() if p_has_cal else "",
                    "cold_room": l.get("cold_room", COLD_ROOMS[0]),
                    "boxes": p_qty,
                    "total": tot,
                    "saneo": False,
                    "despacho_estado": "En Preparación",
                    "driver": "Por asignar",
                    "dispatch_time": "-",
                },
            )
            st.session_state.accounting.insert(
                0,
                {
                    "Fecha": d_str,
                    "Ref": num,
                    "Debe": "1103 Cuentas por Cobrar",
                    "Haber": "4101 Ventas B2B",
                    "Monto ($)": tot,
                },
            )
            add_audit(
                "Anotación Pedido",
                f"{num} ({d_str}) para {p_cli} | {l['product']} | Condición: {p_class} | {cal_disp} | {p_qty} cajas (${tot:,.2f}).",
            )
            st.success("Pedido anotado y guardado.")
            st.rerun()

    st.markdown("---")
    st.subheader("Editar o Eliminar Cualquier Pedido Anotado")
    if st.session_state.orders:
        o_edit_idx = st.selectbox(
            "Seleccionar Pedido a Editar / Eliminar",
            range(len(st.session_state.orders)),
            format_func=lambda i: f"{st.session_state.orders[i]['num']} | {st.session_state.orders[i].get('date', '-')} | {st.session_state.orders[i]['client']} ({st.session_state.orders[i]['boxes']} cajas - ${float(st.session_state.orders[i].get('total', 0.0)):,.2f})",
            key="ord_edit_sel",
        )
        t_ord = st.session_state.orders[o_edit_idx]
        oe1, oe2, oe3, oe4 = st.columns(4)
        with oe1:
            ed_ord_date = st.text_input("Fecha (YYYY-MM-DD)", value=t_ord.get("date", datetime.now().strftime("%Y-%m-%d")), key="ed_ord_date")
        with oe2:
            ed_ord_cli = st.selectbox(
                "Cliente",
                [c["name"] for c in st.session_state.clients],
                index=[c["name"] for c in st.session_state.clients].index(t_ord["client"])
                if t_ord["client"] in [c["name"] for c in st.session_state.clients]
                else 0,
                key="ed_ord_cli",
            )
        with oe3:
            ed_ord_boxes = st.number_input("Cajas", min_value=1, value=int(t_ord.get("boxes", 1)), key="ed_ord_boxes")
        with oe4:
            ed_ord_total = st.number_input("Monto Total ($)", min_value=0.0, value=float(t_ord.get("total", 0.0)), step=10.0, key="ed_ord_total")

        oe5, oe6, oe7 = st.columns(3)
        with oe5:
            ed_ord_class = st.selectbox(
                "Condición",
                CLASSIFICATIONS,
                index=CLASSIFICATIONS.index(t_ord.get("classification", "Estándar / B2B"))
                if t_ord.get("classification", "Estándar / B2B") in CLASSIFICATIONS
                else 0,
                key="ed_ord_class",
            )
        with oe6:
            ed_ord_has_cal = st.checkbox("Lleva calibre", value=bool(t_ord.get("has_caliber", False)), key="ed_ord_has_cal")
        with oe7:
            ed_ord_cal_txt = st.text_input("Calibre (si aplica)", value=t_ord.get("caliber_text", ""), disabled=not ed_ord_has_cal, key="ed_ord_cal_txt")

        b_save_o, b_del_o = st.columns(2)
        with b_save_o:
            if st.button("Guardar Cambios del Pedido"):
                t_ord["date"] = ed_ord_date.strip() or t_ord.get("date", datetime.now().strftime("%Y-%m-%d"))
                t_ord["client"] = ed_ord_cli
                t_ord["boxes"] = int(ed_ord_boxes)
                t_ord["total"] = round(float(ed_ord_total), 2)
                t_ord["classification"] = ed_ord_class
                t_ord["has_caliber"] = ed_ord_has_cal
                t_ord["caliber_text"] = ed_ord_cal_txt.strip() if ed_ord_has_cal else ""
                add_audit("Edición Pedido", f"Editado {t_ord['num']} ({t_ord['date']}, {t_ord['client']}, {t_ord['boxes']} cajas, ${t_ord['total']:,.2f}).")
                st.success("Pedido editado y guardado.")
                st.rerun()
        with b_del_o:
            if st.button("Eliminar Pedido Seleccionado"):
                removed_num = t_ord["num"]
                st.session_state.orders.pop(o_edit_idx)
                add_audit("Eliminar Pedido", f"Eliminado pedido {removed_num} por corrección.")
                st.success("Pedido eliminado.")
                st.rerun()

    st.subheader("Detalle de Pedidos Anotados")
    st.table([
        {
            "Pedido": o["num"],
            "Fecha": o.get("date", "-"),
            "Semana": date_to_week(o.get("date", "")),
            "Cliente": o["client"],
            "Fruta": o["product"],
            "Cámara": o.get("cold_room", COLD_ROOMS[0]),
            "Condición": o.get("classification", "Estándar / B2B"),
            "Calibre": format_caliber_display(bool(o.get("has_caliber", False)), o.get("caliber_text", "")),
            "Cajas": o["boxes"],
            "Total ($)": f"${float(o.get('total', 0.0)):,.2f}",
            "Despacho": o.get("despacho_estado", "En Preparación"),
        }
        for o in st.session_state.orders
    ])

    st.subheader("Inventario en Cámaras de Frío (FIFO)")
    st.table([
        {
            "Cámara de Frío": l.get("cold_room", COLD_ROOMS[0]),
            "Fruta": l["product"],
            "Condición": l.get("classification", "Estándar / B2B"),
            "Calibre": format_caliber_display(bool(l.get("has_caliber", False)), l.get("caliber_text", "")),
            "Kg / Caja": l.get("kg_per_box", 18.0),
            "Disponible": l["boxes"],
            "Tarifa ($)": f"${float(l.get('price', 0.0)):,.2f}",
        }
        for l in st.session_state.lots
    ])

with tab4:
    st.subheader("Área de Despacho — Control y Edición de Cámaras de Frío, Salida y Ruta")
    order_labels = [
        f"{o['num']} | {o.get('date', '-')} | {o['client']} | {o['product']} ({o.get('cold_room', COLD_ROOMS[0])} | {o.get('classification', 'Estándar / B2B')} - {format_caliber_display(bool(o.get('has_caliber', False)), o.get('caliber_text', ''))}) — {o.get('despacho_estado', 'En Preparación')}"
        for o in st.session_state.orders
    ]
    sel_ord_idx = st.selectbox(
        "Seleccionar Pedido para Despacho",
        range(len(st.session_state.orders)),
        format_func=lambda i: order_labels[i],
        key="disp_sel",
    )
    target_order = st.session_state.orders[sel_ord_idx]

    d_col1, d_col2, d_col3 = st.columns(3)
    with d_col1:
        driver_unit = st.text_input(
            "Chofer / Unidad de Transporte",
            value=target_order.get("driver", "Unidad 01"),
            key="disp_driver",
        )
        saneo_ok = st.checkbox(
            "Saneo previo y cadena de frío verificados en almacén",
            value=bool(target_order.get("saneo", False)),
            key="disp_saneo",
        )
    with d_col2:
        disp_status = st.selectbox(
            "Estado de Despacho",
            ["En Preparación", "Listo para Despacho", "Despachado"],
            index=["En Preparación", "Listo para Despacho", "Despachado"].index(
                target_order.get("despacho_estado", "En Preparación")
            ),
            key="disp_status",
        )
    with d_col3:
        ed_disp_time = st.text_input(
            "Hora de Despacho (Editable)",
            value=target_order.get("dispatch_time", "-"),
            key="ed_disp_time",
        )

    if st.button("Actualizar Despacho del Pedido"):
        target_order["driver"] = driver_unit
        target_order["saneo"] = saneo_ok
        target_order["despacho_estado"] = disp_status
        if disp_status == "Despachado" and (not ed_disp_time.strip() or ed_disp_time.strip() == "-"):
            target_order["dispatch_time"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        else:
            target_order["dispatch_time"] = ed_disp_time.strip() or "-"
        add_audit(
            "Despacho",
            f"{target_order['num']} -> {disp_status} | {target_order.get('cold_room', COLD_ROOMS[0])} | Unidad: {driver_unit} | Saneo:"
            f" {'OK' if saneo_ok else 'Pendiente'}.",
        )
        st.success("Estado de despacho actualizado y guardado.")
        st.rerun()

    st.subheader("Planilla de Despacho")
    st.table([
        {
            "Pedido": o["num"],
            "Fecha Pedido": o.get("date", "-"),
            "Cliente": o["client"],
            "Fruta": o["product"],
            "Cámara": o.get("cold_room", COLD_ROOMS[0]),
            "Condición": o.get("classification", "Estándar / B2B"),
            "Calibre": format_caliber_display(bool(o.get("has_caliber", False)), o.get("caliber_text", "")),
            "Cajas": o["boxes"],
            "Saneo": "OK" if o["saneo"] else "Pendiente",
            "Unidad / Chofer": o.get("driver", "Por asignar"),
            "Estado": o.get("despacho_estado", "En Preparación"),
            "Hora Despacho": o.get("dispatch_time", "-"),
        }
        for o in st.session_state.orders
    ])

with tab5:
    st.subheader("Registrar Merma")
    m_idx = st.selectbox(
        "Fruta / Cámara",
        range(len(st.session_state.lots)),
        format_func=lambda i: (
            f"{st.session_state.lots[i]['product']} | {st.session_state.lots[i].get('cold_room', COLD_ROOMS[0])} | Condición:"
            f" {st.session_state.lots[i].get('classification', 'Estándar / B2B')} |"
            f" {format_caliber_display(bool(st.session_state.lots[i].get('has_caliber', False)), st.session_state.lots[i].get('caliber_text', ''))}"
        ),
        key="mer_l",
    )
    m_qty = st.number_input("Cajas en Merma", min_value=1, value=2, key="mer_q")
    m_reason = st.text_input("Motivo / Detalle de Merma", value="Maduración / selección", key="mer_r")
    if st.button("Guardar Merma"):
        l = st.session_state.lots[m_idx]
        if l["boxes"] < m_qty:
            st.error("Cantidad mayor al stock disponible.")
        else:
            l["boxes"] -= m_qty
            loss = round(m_qty * float(l["cost"]), 2)
            st.session_state.shrinkage_total = round(float(st.session_state.shrinkage_total) + loss, 2)
            st.session_state.accounting.insert(
                0,
                {
                    "Fecha": datetime.now().strftime("%Y-%m-%d"),
                    "Ref": f"MER-{l['code']}",
                    "Debe": "5204 Mermas Perecederos",
                    "Haber": "1105 Inventario Frutas",
                    "Monto ($)": loss,
                },
            )
            add_audit(
                "Merma",
                f"{m_qty} cajas de {l['product']} ({format_caliber_display(bool(l.get('has_caliber', False)), l.get('caliber_text', ''))}) por {m_reason}"
                f" (${loss:,.2f}).",
            )
            st.success("Merma registrada y guardada.")
            st.rerun()

    with st.expander("Editar Total Acumulado de Mermas ($)"):
        ed_mer_tot = st.number_input("Total Mermas ($)", min_value=0.0, value=float(st.session_state.shrinkage_total), step=5.0, key="ed_mer_tot")
        if st.button("Guardar Total de Mermas"):
            st.session_state.shrinkage_total = round(float(ed_mer_tot), 2)
            add_audit("Edición Merma", f"Total de mermas ajustado a ${st.session_state.shrinkage_total:,.2f}.")
            st.success("Total de mermas actualizado.")
            st.rerun()

    st.markdown("---")
    st.subheader("Registrar Devolución (Chofer Exonerado)")
    r_ord = st.text_input("N° Pedido", value="PED-2026-101", key="ret_o")
    r_qty = st.number_input("Cajas Devueltas", min_value=1, value=3, key="ret_q")
    r_area = st.selectbox(
        "Área Responsable",
        [
            "Almacén / Saneo Previo",
            "Error en Toma de Pedido",
            "Rechazo Comercial Cliente",
        ],
        key="ret_a",
    )
    if st.button("Guardar Devolución"):
        d_now = datetime.now().strftime("%Y-%m-%d")
        st.session_state.returns_log.insert(
            0,
            {
                "Fecha": d_now,
                "Pedido": r_ord,
                "Cajas": int(r_qty),
                "Área Responsable": r_area,
                "Chofer": "Exonerado",
            },
        )
        add_audit(
            "Devolución",
            f"Pedido {r_ord}: {r_qty} cajas imputadas a {r_area}. Chofer exonerado.",
        )
        st.success("Devolución guardada y chofer exonerado.")
        st.rerun()

    st.table(st.session_state.returns_log)

with tab6:
    st.subheader("Registrar Cobranza")
    c_idx = st.selectbox(
        "Cliente",
        range(len(st.session_state.clients)),
        format_func=lambda i: (
            f"{st.session_state.clients[i]['name']} (Saldo:"
            f" ${float(st.session_state.clients[i].get('balance', 0.0)):,.2f})"
        ),
        key="cob_c",
    )
    c_amt = st.number_input(
        "Monto Cobrado ($)", min_value=1.0, value=500.0, step=10.0, key="cob_a"
    )
    if st.button("Registrar Cobro"):
        cli = st.session_state.clients[c_idx]
        cli["balance"] = max(0.0, round(float(cli.get("balance", 0.0)) - float(c_amt), 2))
        ref = f"COB-{datetime.now().strftime('%H%M%S')}"
        st.session_state.accounting.insert(
            0,
            {
                "Fecha": datetime.now().strftime("%Y-%m-%d"),
                "Ref": ref,
                "Debe": "1101 Bancos",
                "Haber": "1103 Cuentas por Cobrar",
                "Monto ($)": round(float(c_amt), 2),
            },
        )
        add_audit(
            "Cobranza",
            f"Cobro de ${float(c_amt):,.2f} aplicado a {cli['name']} (Ref: {ref}).",
        )
        st.success("Cobranza asentada y guardada en Libro Diario.")
        st.rerun()

    st.markdown("---")
    st.subheader("Caja Chica (Fondo, Reposiciones y Gastos)")
    st.metric("Saldo Actual en Caja Chica ($)", f"${petty_balance:,.2f}")
    pc_c1, pc_c2, pc_c3 = st.columns(3)
    with pc_c1:
        pc_type = st.selectbox("Movimiento", ["Gasto", "Reposición / Fondo"], key="pc_type")
    with pc_c2:
        pc_amt = st.number_input("Monto ($)", min_value=0.01, value=25.0, step=5.0, key="pc_amt")
    with pc_c3:
        pc_desc = st.text_input("Concepto / Soporte", value="Gasto operativo menor", key="pc_desc")

    if st.button("Registrar Movimiento de Caja Chica"):
        signed_amt = float(pc_amt) if pc_type == "Reposición / Fondo" else -float(pc_amt)
        ref_pc = f"CC-{datetime.now().strftime('%H%M%S')}"
        d_now = datetime.now().strftime("%Y-%m-%d")
        st.session_state.petty_cash.insert(
            0,
            {
                "Fecha": d_now,
                "Ref": ref_pc,
                "Tipo": pc_type,
                "Detalle": pc_desc,
                "Monto ($)": round(signed_amt, 2),
            },
        )
        if pc_type == "Reposición / Fondo":
            st.session_state.accounting.insert(
                0,
                {
                    "Fecha": d_now,
                    "Ref": ref_pc,
                    "Debe": "1102 Caja Chica",
                    "Haber": "1101 Bancos",
                    "Monto ($)": round(float(pc_amt), 2),
                },
            )
        else:
            st.session_state.accounting.insert(
                0,
                {
                    "Fecha": d_now,
                    "Ref": ref_pc,
                    "Debe": "5208 Gastos Operativos Caja Chica",
                    "Haber": "1102 Caja Chica",
                    "Monto ($)": round(float(pc_amt), 2),
                },
            )
        add_audit(
            "Caja Chica",
            f"{pc_type} por ${float(pc_amt):,.2f} ({pc_desc}) — Ref: {ref_pc}.",
        )
        st.success("Movimiento de caja chica registrado.")
        st.rerun()

    if st.session_state.petty_cash:
        with st.expander("Editar o Eliminar Movimiento de Caja Chica"):
            pc_idx = st.selectbox(
                "Seleccionar Movimiento",
                range(len(st.session_state.petty_cash)),
                format_func=lambda i: f"{st.session_state.petty_cash[i].get('Ref', '')} | {st.session_state.petty_cash[i].get('Detalle', '')} (${float(st.session_state.petty_cash[i].get('Monto ($)', 0.0)):,.2f})",
                key="pc_edit_sel",
            )
            t_pc = st.session_state.petty_cash[pc_idx]
            pce1, pce2, pce3 = st.columns(3)
            with pce1:
                ed_pc_ref = st.text_input("Referencia", value=t_pc.get("Ref", ""), key="ed_pc_ref")
            with pce2:
                ed_pc_desc = st.text_input("Detalle", value=t_pc.get("Detalle", ""), key="ed_pc_desc")
            with pce3:
                ed_pc_amt = st.number_input("Monto ($)", value=float(t_pc.get("Monto ($)", 0.0)), step=5.0, key="ed_pc_amt")
            pb1, pb2 = st.columns(2)
            with pb1:
                if st.button("Guardar Movimiento Caja Chica"):
                    t_pc["Ref"] = ed_pc_ref.strip() or t_pc.get("Ref", "CC")
                    t_pc["Detalle"] = ed_pc_desc.strip() or t_pc.get("Detalle", "")
                    t_pc["Monto ($)"] = round(float(ed_pc_amt), 2)
                    add_audit("Edición Caja Chica", f"Editado {t_pc['Ref']} (${t_pc['Monto ($)']:,.2f}).")
                    st.success("Movimiento actualizado.")
                    st.rerun()
            with pb2:
                if st.button("Eliminar Movimiento Caja Chica"):
                    rem_ref = t_pc.get("Ref", "")
                    st.session_state.petty_cash.pop(pc_idx)
                    add_audit("Eliminar Caja Chica", f"Eliminado movimiento {rem_ref}.")
                    st.success("Movimiento eliminado.")
                    st.rerun()

    st.table(st.session_state.petty_cash)

    st.markdown("---")
    st.subheader("Conciliación Bancaria")
    br_c1, br_c2, br_c3 = st.columns(3)
    with br_c1:
        br_bank = st.text_input("Banco / Cuenta", value="Banesco / Mercantil B2B", key="br_bank")
    with br_c2:
        br_book = st.number_input("Saldo en Libros ($)", value=12450.0, step=50.0, key="br_book")
    with br_c3:
        br_stmt = st.number_input("Saldo Estado de Cuenta ($)", value=12450.0, step=50.0, key="br_stmt")

    br_pending = st.number_input("Partidas en Tránsito / No Registradas ($)", value=0.0, step=10.0, key="br_pending")
    br_diff = round((float(br_stmt) + float(br_pending)) - float(br_book), 2)
    br_status = "Conciliado" if abs(br_diff) < 0.01 else "Con Diferencia"
    st.info(f"Diferencia calculada: **${br_diff:,.2f}** — Estado: **{br_status}**")

    if st.button("Guardar Conciliación Bancaria"):
        d_now = datetime.now().strftime("%Y-%m-%d")
        st.session_state.bank_reconciliations.insert(
            0,
            {
                "Fecha": d_now,
                "Banco / Cuenta": br_bank,
                "Saldo Libros ($)": round(float(br_book), 2),
                "Saldo Banco ($)": round(float(br_stmt), 2),
                "Partidas Pendientes ($)": round(float(br_pending), 2),
                "Diferencia Conciliada ($)": br_diff,
                "Estado": br_status,
            },
        )
        add_audit(
            "Conciliación Bancaria",
            f"{br_bank} ({d_now}): Libros ${float(br_book):,.2f} vs Banco ${float(br_stmt):,.2f} | Pendientes ${float(br_pending):,.2f} | Dif: ${br_diff:,.2f} ({br_status}).",
        )
        st.success("Conciliación bancaria guardada.")
        st.rerun()

    if st.session_state.bank_reconciliations:
        with st.expander("Editar o Eliminar Conciliación Bancaria"):
            br_idx = st.selectbox(
                "Seleccionar Conciliación",
                range(len(st.session_state.bank_reconciliations)),
                format_func=lambda i: f"{st.session_state.bank_reconciliations[i].get('Fecha', '')} | {st.session_state.bank_reconciliations[i].get('Banco / Cuenta', '')} (Dif: ${float(st.session_state.bank_reconciliations[i].get('Diferencia Conciliada ($)', 0.0)):,.2f})",
                key="br_edit_sel",
            )
            t_br = st.session_state.bank_reconciliations[br_idx]
            bre1, bre2, bre3, bre4 = st.columns(4)
            with bre1:
                ed_br_bank = st.text_input("Banco / Cuenta", value=t_br.get("Banco / Cuenta", ""), key="ed_br_bank")
            with bre2:
                ed_br_book = st.number_input("Saldo Libros ($)", value=float(t_br.get("Saldo Libros ($)", 0.0)), step=50.0, key="ed_br_book")
            with bre3:
                ed_br_stmt = st.number_input("Saldo Banco ($)", value=float(t_br.get("Saldo Banco ($)", 0.0)), step=50.0, key="ed_br_stmt")
            with bre4:
                ed_br_pend = st.number_input("Partidas Pendientes ($)", value=float(t_br.get("Partidas Pendientes ($)", 0.0)), step=10.0, key="ed_br_pend")
            brb1, brb2 = st.columns(2)
            with brb1:
                if st.button("Guardar Cambios Conciliación"):
                    new_diff = round((float(ed_br_stmt) + float(ed_br_pend)) - float(ed_br_book), 2)
                    t_br["Banco / Cuenta"] = ed_br_bank.strip() or t_br.get("Banco / Cuenta", "")
                    t_br["Saldo Libros ($)"] = round(float(ed_br_book), 2)
                    t_br["Saldo Banco ($)"] = round(float(ed_br_stmt), 2)
                    t_br["Partidas Pendientes ($)"] = round(float(ed_br_pend), 2)
                    t_br["Diferencia Conciliada ($)"] = new_diff
                    t_br["Estado"] = "Conciliado" if abs(new_diff) < 0.01 else "Con Diferencia"
                    add_audit("Edición Conciliación", f"Actualizada conciliación {t_br['Banco / Cuenta']} (Dif: ${new_diff:,.2f}).")
                    st.success("Conciliación editada.")
                    st.rerun()
            with brb2:
                if st.button("Eliminar Conciliación Seleccionada"):
                    rem_b = t_br.get("Banco / Cuenta", "")
                    st.session_state.bank_reconciliations.pop(br_idx)
                    add_audit("Eliminar Conciliación", f"Eliminada conciliación {rem_b}.")
                    st.success("Conciliación eliminada.")
                    st.rerun()

    st.table(st.session_state.bank_reconciliations)

    st.markdown("---")
    st.subheader("Libro Diario (Partida Doble)")
    if st.session_state.accounting:
        with st.expander("Editar o Eliminar Asiento del Libro Diario"):
            ac_idx = st.selectbox(
                "Seleccionar Asiento",
                range(len(st.session_state.accounting)),
                format_func=lambda i: f"{st.session_state.accounting[i].get('Fecha', '')} | {st.session_state.accounting[i].get('Ref', '')} | ${float(st.session_state.accounting[i].get('Monto ($)', 0.0)):,.2f}",
                key="ac_edit_sel",
            )
            t_ac = st.session_state.accounting[ac_idx]
            ace1, ace2, ace3, ace4, ace5 = st.columns(5)
            with ace1:
                ed_ac_date = st.text_input("Fecha", value=t_ac.get("Fecha", ""), key="ed_ac_date")
            with ace2:
                ed_ac_ref = st.text_input("Ref", value=t_ac.get("Ref", ""), key="ed_ac_ref")
            with ace3:
                ed_ac_deb = st.text_input("Debe", value=t_ac.get("Debe", ""), key="ed_ac_deb")
            with ace4:
                ed_ac_hab = st.text_input("Haber", value=t_ac.get("Haber", ""), key="ed_ac_hab")
            with ace5:
                ed_ac_amt = st.number_input("Monto ($)", value=float(t_ac.get("Monto ($)", 0.0)), step=10.0, key="ed_ac_amt")
            acb1, acb2 = st.columns(2)
            with acb1:
                if st.button("Guardar Cambios Asiento"):
                    t_ac["Fecha"] = ed_ac_date.strip() or t_ac.get("Fecha", "")
                    t_ac["Ref"] = ed_ac_ref.strip() or t_ac.get("Ref", "")
                    t_ac["Debe"] = ed_ac_deb.strip() or t_ac.get("Debe", "")
                    t_ac["Haber"] = ed_ac_hab.strip() or t_ac.get("Haber", "")
                    t_ac["Monto ($)"] = round(float(ed_ac_amt), 2)
                    add_audit("Edición Libro Diario", f"Editado asiento {t_ac['Ref']} (${t_ac['Monto ($)']:,.2f}).")
                    st.success("Asiento actualizado.")
                    st.rerun()
            with acb2:
                if st.button("Eliminar Asiento Seleccionado"):
                    rem_r = t_ac.get("Ref", "")
                    st.session_state.accounting.pop(ac_idx)
                    add_audit("Eliminar Asiento", f"Eliminado asiento {rem_r}.")
                    st.success("Asiento eliminado.")
                    st.rerun()

    st.table(st.session_state.accounting)

    st.subheader("Bitácora de Auditoría")
    st.table(st.session_state.audit[:30])
