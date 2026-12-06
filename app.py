<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Frumix ERP B2B — FRUMIX C.A.</title>
<style>
  :root {
    --purple: #714B67;
    --purple-dark: #56364e;
    --teal: #017E84;
    --bg: #f3f4f6;
    --card: #ffffff;
    --border: #e5e7eb;
    --text: #1f2937;
    --muted: #6b7280;
  }
  * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif; }
  body { margin: 0; background: var(--bg); color: var(--text); }

  .login-wrap {
    min-height: 100vh; display: flex; align-items: center; justify-content: center;
    padding: 18px; background: linear-gradient(145deg, #2b182f 0%, #5c3a54 55%, #1e293b 100%);
  }
  .login-box {
    width: 100%; max-width: 420px; background: #fff; border-radius: 14px;
    overflow: hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.3);
  }
  .login-top { background: var(--purple); color: #fff; padding: 22px 20px; text-align: center; }
  .login-top h1 { margin: 4px 0 0; font-size: 21px; }
  .login-top p { margin: 4px 0 0; font-size: 12.5px; opacity: 0.9; }
  .login-form { padding: 22px 20px; }
  .field { margin-bottom: 13px; }
  .field label { display: block; font-size: 12.5px; font-weight: 700; margin-bottom: 5px; color: #374151; }
  .field input, .field select {
    width: 100%; padding: 10px 12px; border: 1px solid #cbd5e1; border-radius: 8px;
    font-size: 14px; background: #fff;
  }
  .btn-main {
    width: 100%; padding: 12px; border: none; border-radius: 8px;
    background: var(--purple); color: #fff; font-size: 15px; font-weight: 700; cursor: pointer;
  }
  .err-msg {
    background: #fef2f2; color: #b91c1c; border: 1px solid #fecaca;
    padding: 9px 11px; border-radius: 8px; font-size: 12.5px; margin-bottom: 12px; display: none;
  }
  .demo-users {
    margin-top: 14px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 9px;
    padding: 11px; font-size: 11.5px; color: #475569; line-height: 1.5;
  }

  #app-shell { display: none; padding-bottom: 78px; }
  .header {
    background: var(--purple); color: #fff; padding: 12px 14px;
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
    position: sticky; top: 0; z-index: 40;
  }
  .header-title { font-weight: 700; font-size: 15px; }
  .header-sub { font-size: 11px; opacity: 0.88; }
  .btn-exit {
    background: rgba(255,255,255,0.18); color: #fff; border: none;
    padding: 7px 10px; border-radius: 7px; font-size: 11.5px; font-weight: 700; cursor: pointer;
  }

  .wrap { padding: 14px; max-width: 1020px; margin: 0 auto; }
  .kpis { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-bottom: 14px; }
  .kpi {
    background: var(--card); border: 1px solid var(--border); border-radius: 10px;
    padding: 12px; border-left: 4px solid var(--purple);
  }
  .kpi.teal { border-left-color: var(--teal); }
  .kpi.amber { border-left-color: #d97706; }
  .kpi.red { border-left-color: #dc2626; }
  .kpi-lbl { font-size: 10.5px; font-weight: 700; color: var(--muted); text-transform: uppercase; }
  .kpi-num { font-size: 19px; font-weight: 800; margin: 4px 0 2px; }
  .kpi-note { font-size: 11px; color: var(--muted); }

  .card {
    background: var(--card); border: 1px solid var(--border); border-radius: 10px;
    padding: 14px; margin-bottom: 14px;
  }
  .card h3 { margin: 0 0 10px; font-size: 14.5px; font-weight: 700; color: #111827; }

  .btn {
    padding: 9px 12px; border-radius: 7px; border: none; font-size: 12.5px;
    font-weight: 700; cursor: pointer;
  }
  .btn-purple { background: var(--purple); color: #fff; }
  .btn-teal { background: var(--teal); color: #fff; }
  .btn-dark { background: #1e293b; color: #fff; }
  .btn-sm { padding: 5px 8px; font-size: 11px; }

  .table-wrap { overflow-x: auto; }
  table { width: 100%; border-collapse: collapse; font-size: 12px; min-width: 580px; }
  th { text-align: left; padding: 8px; background: #f8fafc; border-bottom: 2px solid var(--border); }
  td { padding: 8px; border-bottom: 1px solid var(--border); }

  .pill { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 10.5px; font-weight: 700; }
  .g { background: #dcfce7; color: #166534; }
  .a { background: #fef3c7; color: #92400e; }
  .r { background: #fee2e2; color: #991b1b; }
  .b { background: #dbeafe; color: #1e40af; }

  .tab { display: none; }
  .tab.active { display: block; }

  .quote-sheet {
    border: 2px solid #cbd5e1; border-radius: 10px; padding: 16px; background: #fff;
    margin-top: 12px;
  }
  .quote-header {
    display: flex; justify-content: space-between; align-items: flex-start; gap: 12px;
    border-bottom: 3px solid var(--purple); padding-bottom: 12px; margin-bottom: 12px;
    flex-wrap: wrap;
  }
  .frumix-logo-box { display: flex; align-items: center; gap: 10px; }
  .frumix-tricolor {
    display: flex; flex-direction: column; width: 12px; height: 42px; border-radius: 3px; overflow: hidden;
  }
  .frumix-tricolor span:nth-child(1) { flex: 1; background: #e11d48; }
  .frumix-tricolor span:nth-child(2) { flex: 1; background: #16a34a; }
  .frumix-tricolor span:nth-child(3) { flex: 1; background: #f59e0b; }
  .frumix-brand-name { font-size: 20px; font-weight: 900; letter-spacing: 0.6px; color: #1e293b; }
  .frumix-rif { font-size: 11px; color: #475569; font-weight: 600; }
  .quote-meta { font-size: 11.5px; color: #334155; text-align: right; line-height: 1.5; }
  .quote-legend {
    background: #f8fafc; border-left: 4px solid var(--teal); padding: 8px 11px;
    font-size: 11.5px; color: #334155; margin-bottom: 12px; border-radius: 0 6px 6px 0;
  }
  .quote-footer {
    margin-top: 18px; padding-top: 14px; border-top: 1px dashed #cbd5e1;
    display: flex; justify-content: space-around; align-items: center; flex-wrap: wrap; gap: 16px;
    text-align: center;
  }
  .sig-box { min-width: 210px; font-size: 11.5px; color: #334155; }
  .sig-line { border-top: 1px solid #334155; margin-bottom: 4px; padding-top: 4px; font-weight: 700; }
  .frumix-seal {
    display: inline-block; border: 2.5px solid #714B67; color: #714B67;
    border-radius: 8px; padding: 6px 12px; font-weight: 800; font-size: 11px;
    text-transform: uppercase; letter-spacing: 0.8px; transform: rotate(-4deg);
    background: rgba(113, 75, 103, 0.05);
  }

  .bottom-nav {
    position: fixed; bottom: 0; left: 0; right: 0; background: #fff;
    border-top: 1px solid var(--border); display: flex; justify-content: space-around;
    padding: 6px 4px; z-index: 45;
  }
  .bnav-btn {
    background: none; border: none; color: #64748b; font-size: 10.5px; font-weight: 700;
    padding: 6px 4px; border-radius: 6px; cursor: pointer; flex: 1;
  }
  .bnav-btn.active { color: var(--purple); background: #f3e8ff; }

  .toast {
    position: fixed; bottom: 68px; left: 50%; transform: translateX(-50%);
    background: #111827; color: #fff; padding: 9px 15px; border-radius: 999px;
    font-size: 12px; display: none; z-index: 100; white-space: nowrap;
  }

  @media print {
    .header, .bottom-nav, .no-print, #login-screen, #toast { display: none !important; }
    #app-shell { display: block !important; padding: 0; }
    .wrap { padding: 0; max-width: 100%; }
    .card { border: none; padding: 0; }
    .quote-sheet { border: 1px solid #94a3b8; }
  }
</style>
</head>
<body>

<div id="login-screen" class="login-wrap">
  <div class="login-box">
    <div class="login-top">
      <div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;opacity:0.85;">FRUMIX C.A. • RIF: J-40985632-1</div>
      <h1>Frumix ERP B2B</h1>
      <p>Acceso seguro desde tu teléfono • Caracas</p>
    </div>
    <div class="login-form">
      <div id="login-err" class="err-msg"></div>
      <div class="field">
        <label>Usuario</label>
        <input id="inp-user" type="text" placeholder="Ej: dueno, ventas, operaciones, contabilidad">
      </div>
      <div class="field">
        <label>Contraseña</label>
        <input id="inp-pass" type="password" placeholder="Escribe tu contraseña">
      </div>
      <button class="btn-main" onclick="doLogin()">Entrar al Sistema</button>
      <div class="demo-users">
        <strong>Claves de acceso:</strong><br>
        • <b>dueno</b> / <code>Frumix2026*</code><br>
        • <b>ventas</b> / <code>Ventas2026*</code><br>
        • <b>operaciones</b> / <code>Operaciones2026*</code><br>
        • <b>contabilidad</b> / <code>Conta2026*</code>
      </div>
    </div>
  </div>
</div>

<div id="app-shell">
  <div class="header">
    <div>
      <div class="header-title">Frumix ERP B2B</div>
      <div class="header-sub" id="session-info">Sesión activa</div>
    </div>
    <div style="display:flex;gap:6px;">
      <button class="btn-exit" onclick="resetPhoneData()">Reiniciar</button>
      <button class="btn-exit" onclick="doLogout()">Salir</button>
    </div>
  </div>

  <div class="wrap">
    <div id="tab-home" class="tab active">
      <div class="kpis" id="kpi-box"></div>
      <div class="card">
        <h3>Pedidos y Estado de Saneo</h3>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Pedido</th><th>Cliente</th><th>Calibre</th><th>Cajas</th><th>Total</th><th>Saneo</th><th>Acción</th></tr></thead>
            <tbody id="home-orders"></tbody>
          </table>
        </div>
      </div>
    </div>

    <div id="tab-cotiza" class="tab">
      <div class="card no-print">
        <h3>Generador de Cotización / Lista de Precios Oficial Frumix</h3>
        <div class="field">
          <label>Cuenta Clave / Cliente</label>
          <select id="cot-client" onchange="renderQuotePreview()"></select>
        </div>
        <div class="field">
          <label>Tarifa Comercial</label>
          <select id="cot-tarifa" onchange="renderQuotePreview()">
            <option value="A">Tarifa A — Mayorista / Gran Volumen</option>
            <option value="B">Tarifa B — Regular / Fruterías y Minimarkets</option>
            <option value="C">Tarifa C — Preferencial / Cliente Fiel / HORECA</option>
          </select>
        </div>
        <div class="field">
          <label>Fruta / Lote y Calibre</label>
          <select id="cot-lot" onchange="renderQuotePreview()"></select>
        </div>
        <div class="field">
          <label>Cantidad de Cajas a Cotizar</label>
          <input id="cot-qty" type="number" min="1" value="25" oninput="renderQuotePreview()">
        </div>
        <div class="field">
          <label>Vigencia de la Cotización</label>
          <input id="cot-vigencia" type="text" value="Vigente a partir de hoy • Vence en 72 horas" oninput="renderQuotePreview()">
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button class="btn btn-purple" style="flex:1;" onclick="saveQuoteToOrder()">Emitir y Guardar Cotización</button>
          <button class="btn btn-dark" onclick="window.print()">Imprimir / Guardar PDF</button>
        </div>
      </div>

      <div class="card">
        <h3>Vista Previa Oficial Imprimible / Descargable</h3>
        <div id="quote-preview" class="quote-sheet"></div>
      </div>
    </div>

    <div id="tab-ventas" class="tab">
      <div class="card">
        <h3>Nuevo Pedido (Valida Stock FIFO)</h3>
        <div class="field"><label>Cliente B2B / HORECA</label><select id="sel-client"></select></div>
        <div class="field"><label>Lote y Calibre Disponible</label><select id="sel-lot"></select></div>
        <div class="field"><label>Cantidad de Cajas</label><input id="inp-qty" type="number" min="1" value="10"></div>
        <button class="btn btn-purple" style="width:100%;" onclick="addOrder()">Registrar Pedido y Descontar Stock</button>
      </div>

      <div class="card">
        <h3>Inventario FIFO en Cámara Fría</h3>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Lote</th><th>Ingreso</th><th>Producto</th><th>Calibre</th><th>Disp.</th><th>Tarifa</th></tr></thead>
            <tbody id="lots-tbl"></tbody>
          </table>
        </div>
      </div>
    </div>

    <div id="tab-ops" class="tab">
      <div class="card">
        <h3>Registrar Merma (Sin Depender de una Sola Persona)</h3>
        <div class="field"><label>Lote</label><select id="mer-lot"></select></div>
        <div class="field"><label>Cajas en Merma</label><input id="mer-qty" type="number" min="1" value="2"></div>
        <div class="field"><label>Motivo</label><input id="mer-reason" type="text" value="Maduración / selección"></div>
        <button class="btn btn-teal" style="width:100%;" onclick="addShrinkage()">Guardar Merma y Asentar</button>
      </div>

      <div class="card">
        <h3>Registrar Devolución (Chofer Exonerado)</h3>
        <div class="field"><label>N° Pedido</label><input id="ret-ord" type="text" value="PED-2026-101"></div>
        <div class="field"><label>Cajas Devueltas</label><input id="ret-qty" type="number" min="1" value="3"></div>
        <div class="field"><label>Área Responsable</label>
          <select id="ret-area">
            <option>Almacén / Saneo Previo</option>
            <option>Error en Toma de Pedido</option>
            <option>Rechazo Comercial Cliente</option>
          </select>
        </div>
        <button class="btn btn-purple" style="width:100%;" onclick="addReturn()">Guardar Devolución</button>
      </div>
    </div>

    <div id="tab-conta" class="tab">
      <div class="card">
        <h3>Registrar Cobro / Abono a Cliente</h3>
        <div class="field"><label>Cliente con Saldo</label><select id="cob-client"></select></div>
        <div class="field"><label>Monto Cobrado ($)</label><input id="cob-amt" type="number" step="0.01" value="500"></div>
        <button class="btn btn-teal" style="width:100%;" onclick="addPayment()">Registrar Cobro</button>
      </div>

      <div class="card">
        <h3>Libro Diario (Partida Doble)</h3>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Fecha</th><th>Ref</th><th>Debe</th><th>Haber</th><th>Monto</th></tr></thead>
            <tbody id="conta-tbl"></tbody>
          </table>
        </div>
      </div>

      <div class="card">
        <h3>Auditoría (Usuario, Rol y Hora)</h3>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Hora</th><th>Usuario</th><th>Acción</th><th>Detalle</th></tr></thead>
            <tbody id="audit-tbl"></tbody>
          </table>
        </div>
      </div>
    </div>
  </div>

  <div class="bottom-nav">
    <button class="bnav-btn active" onclick="openTab('home', this)">Tablero</button>
    <button class="bnav-btn" onclick="openTab('cotiza', this)">Cotización</button>
    <button class="bnav-btn" onclick="openTab('ventas', this)">Ventas/FIFO</button>
    <button class="bnav-btn" onclick="openTab('ops', this)">Mermas/Dev.</button>
    <button class="bnav-btn" onclick="openTab('conta', this)">Contabilidad</button>
  </div>
</div>

<div id="toast" class="toast"></div>

<script>
const USERS = {
  dueno: { pass: "Frumix2026*", name: "Director General", role: "Dirección / Vendedor Principal" },
  ventas: { pass: "Ventas2026*", name: "Ventas B2B / HORECA", role: "Ventas" },
  operaciones: { pass: "Operaciones2026*", name: "Pedidos y Despacho", role: "Operaciones" },
  contabilidad: { pass: "Conta2026*", name: "Contabilidad", role: "Contabilidad y Finanzas" }
};

const SEED = {
  clients: [
    { id: 1, name: "Supermercados Central Caracas C.A.", channel: "Supermercado Gran Escala", caliber: "Calibre 88 / 100", balance: 6420 },
    { id: 2, name: "Distribuidora Mayorista Coche C.A.", channel: "Mayorista", caliber: "Calibre 113 / 125", balance: 3100 },
    { id: 3, name: "Hotel Altamira Suites & Dining", channel: "HORECA", caliber: "Calibre 72 / 88", balance: 890 },
    { id: 4, name: "Central Madeirense", channel: "Cuenta Clave B2B", caliber: "Calibre 88 / 100", balance: 0 },
    { id: 5, name: "Sigo / Río Caracas / Plan Suárez", channel: "Cuenta Clave B2B", caliber: "Calibre 100 / 113", balance: 0 }
  ],
  lots: [
    { id: 1, code: "LOT-2026-01", date: "2026-11-28", product: "Manzana Roja Importada", caliber: "Calibre 88", boxes: 140, cost: 22, price: 31 },
    { id: 2, code: "LOT-2026-02", date: "2026-11-30", product: "Manzana Roja Importada", caliber: "Calibre 100", boxes: 185, cost: 20.5, price: 29 },
    { id: 3, code: "LOT-2026-04", date: "2026-12-02", product: "Uva Red Globe", caliber: "Caja 8.2 kg", boxes: 95, cost: 26, price: 36 }
  ],
  orders: [
    { id: 101, num: "PED-2026-101", client: "Supermercados Central Caracas C.A.", product: "Manzana Roja Importada", caliber: "Calibre 88", boxes: 60, total: 1860, saneo: true },
    { id: 103, num: "PED-2026-103", client: "Distribuidora Mayorista Coche C.A.", product: "Manzana Roja Importada", caliber: "Calibre 100", boxes: 80, total: 2320, saneo: false }
  ],
  shrinkageTotal: 88,
  quoteSeq: 205,
  accounting: [
    { date: "2026-12-05", ref: "PED-2026-101", debit: "1103 Cuentas por Cobrar", credit: "4101 Ventas B2B", amount: 1860 },
    { date: "2026-12-05", ref: "MER-001", debit: "5204 Mermas Perecederos", credit: "1105 Inventario Frutas", amount: 88 }
  ],
  audit: [
    { time: "2026-12-06 08:30", user: "Sistema Frumix", action: "Inicio", detail: "Catálogo inicial de FRUMIX C.A. cargado." }
  ]
};

let DB = JSON.parse(localStorage.getItem("frumix_mobile_v2_db") || "null") || structuredClone(SEED);
let SESSION = JSON.parse(sessionStorage.getItem("frumix_mobile_v2_session") || "null");

function saveDB() { localStorage.setItem("frumix_mobile_v2_db", JSON.stringify(DB)); }
function nowStr() { return new Date().toISOString().replace("T", " ").slice(0, 16); }
function toast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg; el.style.display = "block";
  setTimeout(() => el.style.display = "none", 2600);
}
function logAud(action, detail) {
  const who = SESSION ? `${SESSION.name} (${SESSION.role})` : "Usuario";
  DB.audit.unshift({ time: nowStr(), user: who, action, detail });
}

function doLogin() {
  const u = document.getElementById("inp-user").value.trim().toLowerCase();
  const p = document.getElementById("inp-pass").value;
  if (USERS[u] && USERS[u].pass === p) {
    SESSION = { username: u, ...USERS[u] };
    sessionStorage.setItem("frumix_mobile_v2_session", JSON.stringify(SESSION));
    logAud("Acceso", `Ingreso al sistema desde teléfono (${u}).`);
    saveDB();
    showApp();
  } else {
    const err = document.getElementById("login-err");
    err.textContent = "Usuario o contraseña incorrectos.";
    err.style.display = "block";
  }
}

function doLogout() {
  logAud("Salida", "Cierre de sesión.");
  saveDB();
  SESSION = null;
  sessionStorage.removeItem("frumix_mobile_v2_session");
  document.getElementById("app-shell").style.display = "none";
  document.getElementById("login-screen").style.display = "flex";
}

function resetPhoneData() {
  if (!confirm("¿Restaurar datos iniciales?")) return;
  DB = structuredClone(SEED);
  saveDB();
  render();
  toast("Datos restaurados");
}

function showApp() {
  document.getElementById("login-screen").style.display = "none";
  document.getElementById("app-shell").style.display = "block";
  document.getElementById("session-info").textContent = `${SESSION.name} • ${SESSION.role}`;
  render();
}

function openTab(name, btn) {
  document.querySelectorAll(".tab").forEach(t => t.classList.remove("active"));
  document.querySelectorAll(".bnav-btn").forEach(b => b.classList.remove("active"));
  document.getElementById("tab-" + name).classList.add("active");
  btn.classList.add("active");
  if (name === "cotiza") renderQuotePreview();
}

function getTarifaFactor(t) {
  if (t === "A") return 0.95;
  if (t === "C") return 0.97;
  return 1.00;
}

function renderQuotePreview() {
  const cid = Number(document.getElementById("cot-client").value);
  const lid = Number(document.getElementById("cot-lot").value);
  const tarifa = document.getElementById("cot-tarifa").value;
  const qty = Math.max(1, Number(document.getElementById("cot-qty").value || 1));
  const vigencia = document.getElementById("cot-vigencia").value;

  const c = DB.clients.find(x => x.id === cid) || DB.clients[0];
  const l = DB.lots.find(x => x.id === lid) || DB.lots[0];
  const unitVal = Number((l.price * getTarifaFactor(tarifa)).toFixed(2));
  const totalVal = Number((unitVal * qty).toFixed(2));
  const cotNum = "COT-2026-" + DB.quoteSeq;

  document.getElementById("quote-preview").innerHTML = `
    <div class="quote-header">
      <div class="frumix-logo-box">
        <div class="frumix-tricolor"><span></span><span></span><span></span></div>
        <div>
          <div class="frumix-brand-name">FRUMIX C.A.</div>
          <div class="frumix-rif">RIF: J-40985632-1 • Importación y Distribución B2B</div>
        </div>
      </div>
      <div class="quote-meta">
        <div><b>Cotización N°:</b> ${cotNum}</div>
        <div><b>Fecha Emisión:</b> ${nowStr()}</div>
        <div><b>${vigencia}</b></div>
      </div>
    </div>

    <div class="quote-legend">
      <b>Leyenda Institucional de Calidad:</b> Fruta importada seleccionada y conservada bajo cadena de frío controlada. Calibres verificados en almacén y sujetos a disponibilidad FIFO.
    </div>

    <div style="font-size:12px;margin-bottom:10px;">
      <b>Cliente / Cuenta Clave:</b> ${c.name} &nbsp;|&nbsp; <b>Tarifa:</b> ${tarifa}
    </div>

    <table>
      <thead>
        <tr><th>Lote</th><th>Producto</th><th>Calibre</th><th>Cajas</th><th>Precio Unit. ($)</th><th>Subtotal ($)</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><b>${l.code}</b></td>
          <td>${l.product}</td>
          <td><b>${l.caliber}</b></td>
          <td>${qty}</td>
          <td>$${unitVal.toFixed(2)}</td>
          <td><b>$${totalVal.toFixed(2)}</b></td>
        </tr>
      </tbody>
    </table>

    <div class="quote-footer">
      <div class="sig-box">
        <div class="sig-line">Gerencia de Ventas</div>
        <div>Firma y Aprobación Comercial</div>
      </div>
      <div class="frumix-seal">
        SELLO OFICIAL FRUMIX<br>CALIDAD &amp; DESPACHO B2B
      </div>
    </div>
  `;
}

function saveQuoteToOrder() {
  const cid = Number(document.getElementById("cot-client").value);
  const lid = Number(document.getElementById("cot-lot").value);
  const tarifa = document.getElementById("cot-tarifa").value;
  const qty = Number(document.getElementById("cot-qty").value);
  const c = DB.clients.find(x => x.id === cid);
  const l = DB.lots.find(x => x.id === lid);
  if (!c || !l || qty <= 0 || l.boxes < qty) return alert("Verifica cajas y disponibilidad del lote.");

  l.boxes -= qty;
  const unitVal = Number((l.price * getTarifaFactor(tarifa)).toFixed(2));
  const totalVal = Number((unitVal * qty).toFixed(2));
  c.balance += totalVal;
  const cotNum = "COT-2026-" + DB.quoteSeq;
  DB.quoteSeq += 1;

  DB.orders.unshift({ id: Date.now(), num: cotNum, client: c.name, product: l.product, caliber: l.caliber, boxes: qty, total: totalVal, saneo: false });
  DB.accounting.unshift({ date: nowStr().slice(0,10), ref: cotNum, debit: "1103 Cuentas por Cobrar", credit: "4101 Ventas B2B", amount: totalVal });
  logAud("Cotización Oficial", `Emitida ${cotNum} para ${c.name} (Tarifa ${tarifa}, ${qty} cajas ${l.caliber}, $${totalVal.toFixed(2)}).`);
  saveDB(); render(); toast("Cotización oficial emitida y guardada");
}

function render() {
  const totalSales = DB.orders.reduce((a, b) => a + b.total, 0);
  const totalBoxes = DB.lots.reduce((a, b) => a + b.boxes, 0);
  const totalAR = DB.clients.reduce((a, b) => a + b.balance, 0);

  document.getElementById("kpi-box").innerHTML = `
    <div class="kpi"><div class="kpi-lbl">Ventas</div><div class="kpi-num">$${totalSales.toFixed(2)}</div><div class="kpi-note">${DB.orders.length} pedidos</div></div>
    <div class="kpi teal"><div class="kpi-lbl">Stock FIFO</div><div class="kpi-num">${totalBoxes}</div><div class="kpi-note">Cajas en cámara</div></div>
    <div class="kpi amber"><div class="kpi-lbl">Por Cobrar</div><div class="kpi-num">$${totalAR.toFixed(2)}</div><div class="kpi-note">B2B + HORECA</div></div>
    <div class="kpi red"><div class="kpi-lbl">Mermas</div><div class="kpi-num">$${DB.shrinkageTotal.toFixed(2)}</div><div class="kpi-note">Control continuo</div></div>
  `;

  document.getElementById("home-orders").innerHTML = DB.orders.map((o, idx) => `
    <tr>
      <td><b>${o.num}</b></td>
      <td>${o.client}</td>
      <td>${o.caliber}</td>
      <td>${o.boxes}</td>
      <td>$${o.total.toFixed(2)}</td>
      <td>${o.saneo ? '<span class="pill g">Saneado</span>' : '<span class="pill r">Pendiente</span>'}</td>
      <td>${!o.saneo ? `<button class="btn btn-teal btn-sm" onclick="approveSaneo(${idx})">Saneo</button>` : '<span class="pill b">OK</span>'}</td>
    </tr>
  `).join("");

  const clientOpts = DB.clients.map(c => `<option value="${c.id}">${c.name} (${c.caliber})</option>`).join("");
  document.getElementById("sel-client").innerHTML = clientOpts;
  document.getElementById("cot-client").innerHTML = clientOpts;

  const lotOpts = DB.lots.filter(l => l.boxes > 0).map(l =>
    `<option value="${l.id}">${l.code} | ${l.product} ${l.caliber} (${l.boxes} disp. - $${l.price})</option>`
  ).join("");
  document.getElementById("sel-lot").innerHTML = lotOpts;
  document.getElementById("cot-lot").innerHTML = lotOpts;
  document.getElementById("mer-lot").innerHTML = lotOpts;

  document.getElementById("lots-tbl").innerHTML = DB.lots.map(l => `
    <tr><td><b>${l.code}</b></td><td>${l.date}</td><td>${l.product}</td><td><b>${l.caliber}</b></td><td>${l.boxes}</td><td>$${l.price}</td></tr>
  `).join("");

  document.getElementById("cob-client").innerHTML = DB.clients.map(c =>
    `<option value="${c.id}">${c.name} — Saldo: $${c.balance.toFixed(2)}</option>`
  ).join("");

  document.getElementById("conta-tbl").innerHTML = DB.accounting.map(a => `
    <tr><td>${a.date}</td><td><b>${a.ref}</b></td><td>${a.debit}</td><td>${a.credit}</td><td><b>$${a.amount.toFixed(2)}</b></td></tr>
  `).join("");

  document.getElementById("audit-tbl").innerHTML = DB.audit.slice(0, 20).map(u => `
    <tr><td>${u.time}</td><td>${u.user}</td><td><b>${u.action}</b></td><td>${u.detail}</td></tr>
  `).join("");

  renderQuotePreview();
}

function addOrder() {
  const cid = Number(document.getElementById("sel-client").value);
  const lid = Number(document.getElementById("sel-lot").value);
  const qty = Number(document.getElementById("inp-qty").value);
  const c = DB.clients.find(x => x.id === cid);
  const l = DB.lots.find(x => x.id === lid);
  if (!c || !l || qty <= 0 || l.boxes < qty) return alert("Verifica cantidad y stock disponible.");
  l.boxes -= qty;
  const total = qty * l.price;
  c.balance += total;
  const num = "PED-2026-" + (100 + DB.orders.length + 5);
  DB.orders.unshift({ id: Date.now(), num, client: c.name, product: l.product, caliber: l.caliber, boxes: qty, total, saneo: false });
  DB.accounting.unshift({ date: nowStr().slice(0,10), ref: num, debit: "1103 Cuentas por Cobrar", credit: c.channel === "HORECA" ? "4102 Ventas HORECA" : "4101 Ventas B2B", amount: total });
  logAud("Pedido", `${num} para ${c.name} (${qty} cajas ${l.caliber}, $${total}).`);
  saveDB(); render(); toast("Pedido registrado");
}

function approveSaneo(idx) {
  DB.orders[idx].saneo = true;
  logAud("Saneo", `Aprobado saneo previo en ${DB.orders[idx].num}.`);
  saveDB(); render(); toast("Saneo aprobado");
}

function addShrinkage() {
  const lid = Number(document.getElementById("mer-lot").value);
  const qty = Number(document.getElementById("mer-qty").value);
  const reason = document.getElementById("mer-reason").value;
  const l = DB.lots.find(x => x.id === lid);
  if (!l || qty <= 0 || l.boxes < qty) return alert("Cantidad inválida.");
  l.boxes -= qty;
  const loss = qty * l.cost;
  DB.shrinkageTotal += loss;
  DB.accounting.unshift({ date: nowStr().slice(0,10), ref: "MER-" + l.code, debit: "5204 Mermas Perecederos", credit: "1105 Inventario Frutas", amount: loss });
  logAud("Merma", `${qty} cajas de ${l.product} (${l.caliber}) por ${reason} ($${loss}).`);
  saveDB(); render(); toast("Merma registrada");
}

function addReturn() {
  const ord = document.getElementById("ret-ord").value;
  const qty = Number(document.getElementById("ret-qty").value);
  const area = document.getElementById("ret-area").value;
  logAud("Devolución", `Pedido ${ord}: ${qty} cajas imputadas a ${area}. Chofer exonerado.`);
  saveDB(); render(); toast("Devolución guardada (chofer exonerado)");
}

function addPayment() {
  const cid = Number(document.getElementById("cob-client").value);
  const amt = Number(document.getElementById("cob-amt").value);
  const c = DB.clients.find(x => x.id === cid);
  if (!c || amt <= 0) return alert("Monto inválido.");
  c.balance = Math.max(0, c.balance - amt);
  DB.accounting.unshift({ date: nowStr().slice(0,10), ref: "COB-" + Math.floor(Math.random()*900+100), debit: "1101 Bancos", credit: "1103 Cuentas por Cobrar", amount: amt });
  logAud("Cobranza", `Cobro de $${amt.toFixed(2)} aplicado a ${c.name}.`);
  saveDB(); render(); toast("Cobranza asentada");
}

if (SESSION) showApp();
</script>
</body>
</html>
