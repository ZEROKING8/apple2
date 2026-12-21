<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>النمرات // ZEROKING CONTROL MATRIX</title>
<style>
  :root {
    --bg: #05080d;
    --panel: rgba(9, 16, 26, 0.92);
    --panel-2: rgba(13, 25, 38, 0.9);
    --accent: #00f5a0;
    --accent-2: #00d9f5;
    --danger: #ff3b6b;
    --text: #e6fff7;
    --muted: #6f949a;
    --border: rgba(0, 245, 160, 0.22);
    --in-bg: #0e2130;
    --out-bg: #07382e;
  }
  * { box-sizing: border-box; font-family: "Courier New", Consolas, "Segoe UI", Tahoma, sans-serif; }
  body {
    margin: 0;
    min-height: 100vh;
    background:
      radial-gradient(circle at 15% 10%, rgba(0, 245, 160, 0.09), transparent 40%),
      radial-gradient(circle at 85% 90%, rgba(0, 217, 245, 0.09), transparent 40%),
      linear-gradient(180deg, #04070b 0%, var(--bg) 100%);
    color: var(--text);
    display: flex;
  }
  body::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    background-image: linear-gradient(rgba(0, 245, 160, 0.03) 1px, transparent 1px),
                      linear-gradient(90deg, rgba(0, 217, 245, 0.03) 1px, transparent 1px);
    background-size: 28px 28px;
    z-index: 0;
  }
  .sidebar {
    position: relative; z-index: 1;
    width: 270px;
    background: var(--panel);
    border-left: 1px solid var(--border);
    padding: 20px 14px;
    display: flex; flex-direction: column; gap: 8px;
    box-shadow: 0 0 35px rgba(0, 245, 160, 0.06);
  }
  .brand {
    text-align: center;
    padding-bottom: 14px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 6px;
  }
  .brand h2 {
    margin: 0;
    font-size: 22px;
    color: var(--accent);
    text-shadow: 0 0 12px rgba(0, 245, 160, 0.45);
    letter-spacing: 1px;
  }
  .brand small { color: var(--accent-2); font-size: 11px; }
  .nav-btn {
    width: 100%; text-align: right;
    background: rgba(0, 245, 160, 0.04);
    color: var(--text);
    border: 1px solid transparent;
    padding: 11px 13px; border-radius: 8px;
    cursor: pointer; font-size: 13px; transition: 0.18s;
  }
  .nav-btn:hover, .nav-btn.active {
    background: rgba(0, 245, 160, 0.15);
    border-color: var(--accent);
    color: var(--accent);
    box-shadow: inset 0 0 12px rgba(0, 245, 160, 0.12);
  }
  .main {
    position: relative; z-index: 1;
    flex: 1; padding: 20px;
    display: flex; flex-direction: column; gap: 16px;
    overflow-x: hidden;
  }
  .card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
  }
  .top-banner { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }
  .status-pill {
    padding: 7px 14px; border-radius: 999px; font-size: 12px; font-weight: bold;
    border: 1px solid var(--danger); color: #ff9cb5; background: rgba(255, 59, 107, 0.14);
  }
  .status-pill.ok {
    border-color: var(--accent); color: var(--accent); background: rgba(0, 245, 160, 0.14);
    box-shadow: 0 0 14px rgba(0, 245, 160, 0.2);
  }
  .connect-row { display: flex; gap: 10px; flex-wrap: wrap; align-items: flex-end; }
  .field { flex: 1; min-width: 210px; display: flex; flex-direction: column; gap: 5px; }
  .field label { font-size: 11px; color: var(--accent-2); }
  input, textarea, select {
    width: 100%; background: var(--panel-2); color: var(--text);
    border: 1px solid rgba(0, 217, 245, 0.22); border-radius: 8px;
    padding: 9px 11px; font-size: 13px; outline: none;
  }
  input:focus, textarea:focus, select:focus {
    border-color: var(--accent);
    box-shadow: 0 0 0 2px rgba(0, 245, 160, 0.15);
  }
  .btn {
    background: linear-gradient(135deg, var(--accent), var(--accent-2));
    color: #031012; border: 0; border-radius: 8px;
    padding: 10px 16px; font-weight: bold; cursor: pointer; white-space: nowrap;
  }
  .btn.ghost { background: rgba(0, 245, 160, 0.1); color: var(--accent); border: 1px solid var(--border); }
  .btn.danger { background: rgba(255, 59, 107, 0.2); color: #ff8aa6; border: 1px solid var(--danger); }
  .grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; }
  .opt-box {
    background: var(--panel-2); border: 1px solid rgba(0, 245, 160, 0.14);
    border-radius: 10px; padding: 11px; display: flex; flex-direction: column; gap: 6px;
  }
  .opt-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; font-size: 12px; color: var(--accent); font-weight: bold; }
  .toggle-row {
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    background: var(--panel-2); padding: 10px 12px; border-radius: 9px;
    border: 1px solid rgba(0, 245, 160, 0.14); font-size: 13px;
  }
  .toggle-row input[type="checkbox"] { width: auto; transform: scale(1.2); accent-color: var(--accent); }
  .chat-grid { display: grid; grid-template-columns: 295px 1fr; gap: 12px; min-height: 430px; }
  .client-list { background: var(--panel-2); border-radius: 10px; padding: 8px; overflow-y: auto; max-height: 510px; border: 1px solid var(--border); }
  .client-item { padding: 9px 11px; border-radius: 8px; cursor: pointer; margin-bottom: 6px; border: 1px solid transparent; }
  .client-item:hover, .client-item.active { background: rgba(0, 245, 160, 0.14); border-color: var(--accent); }
  .chat-box { background: var(--panel-2); border-radius: 10px; border: 1px solid var(--border); display: flex; flex-direction: column; overflow: hidden; }
  .chat-header { padding: 11px 14px; border-bottom: 1px solid var(--border); background: rgba(0,0,0,0.25); }
  .messages { flex: 1; padding: 14px; overflow-y: auto; display: flex; flex-direction: column; gap: 9px; max-height: 410px; }
  .bubble { max-width: 78%; padding: 9px 13px; border-radius: 11px; line-height: 1.5; white-space: pre-wrap; word-break: break-word; font-size: 13px; }
  .bubble.in { align-self: flex-start; background: var(--in-bg); border: 1px solid rgba(0,217,245,0.25); }
  .bubble.out { align-self: flex-end; background: var(--out-bg); border: 1px solid rgba(0,245,160,0.35); }
  .bubble-meta { font-size: 10px; color: var(--muted); margin-bottom: 3px; }
  .reply-bar { display: flex; gap: 8px; padding: 10px; border-top: 1px solid var(--border); background: rgba(0,0,0,0.25); }
  .tab-pane { display: none; }
  .tab-pane.active { display: block; }
  .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 10px; }
  .stat { background: var(--panel-2); border: 1px solid var(--border); border-radius: 10px; padding: 14px; text-align: center; }
  .stat .num { font-size: 24px; font-weight: bold; color: var(--accent); }
  .perms-box { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 8px; max-height: 320px; overflow-y: auto; }
  .toast {
    position: fixed; bottom: 20px; left: 50%; transform: translateX(-50%);
    background: #062b22; color: var(--accent); border: 1px solid var(--accent);
    padding: 11px 20px; border-radius: 10px; font-weight: bold; display: none; z-index: 9999;
  }
  .toast.err { background: #330916; color: #ff9cb5; border-color: var(--danger); }
  @media (max-width: 860px) {
    body { flex-direction: column; }
    .sidebar { width: 100%; flex-direction: row; overflow-x: auto; }
    .chat-grid { grid-template-columns: 1fr; }
  }
</style>
</head>
<body>
  <aside class="sidebar">
    <div class="brand">
      <h2>// النمرات</h2>
      <small>ZEROKING HACKER UI • V4</small>
    </div>
    <button class="nav-btn active" data-tab="chats">💬 شاتات العملاء</button>
    <button class="nav-btn" data-tab="controls30">🎛️ 30 خيار تحكم شامل</button>
    <button class="nav-btn" data-tab="bans">🚫 حظر اللاعبين والمستخدمين</button>
    <button class="nav-btn" data-tab="admins">👮 المشرفين والصلاحيات</button>
    <button class="nav-btn" data-tab="users">👥 المستخدمين</button>
    <button class="nav-btn" data-tab="stats">📊 الإحصائيات</button>
    <button class="nav-btn" data-tab="broadcast">📢 البث للكل</button>
  </aside>

  <main class="main">
    <div class="card top-banner">
      <div>
        <h3 style="margin:0 0 4px;color:var(--accent)">ROOT TERMINAL // بوت النمرات</h3>
        <small style="color:var(--muted)">تعديل الموقع، الرسائل، السكرينات، المشرفين، وحظر المستخدمين/اللاعبين</small>
      </div>
      <div id="conn_pill" class="status-pill">● OFFLINE</div>
    </div>

    <div class="card connect-row">
      <div class="field">
        <label>HOST URL</label>
        <input id="api_url" type="text" value="http://127.0.0.1:5000" />
      </div>
      <div class="field">
        <label>ADMIN KEY</label>
        <input id="admin_pass" type="password" value="12345" />
      </div>
      <button id="connect_btn" class="btn" type="button">⚡ CONNECT</button>
    </div>

    <section id="tab-chats" class="tab-pane active">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px">
          <h4 style="margin:0;color:var(--accent)">💬 سجل الشات الكامل (العميل + البوت + الأدمن)</h4>
          <div style="display:flex;gap:8px">
            <input id="search_input" type="text" placeholder="بحث بالاسم أو ID..." />
            <button id="refresh_btn" class="btn ghost" type="button">🔄 SYNC</button>
          </div>
        </div>
        <div class="chat-grid">
          <div id="client_list" class="client-list"></div>
          <div class="chat-box">
            <div class="chat-header">
              <div id="client_chat_header" style="font-weight:bold;color:var(--accent)">اختر عميلاً</div>
              <small id="client_chat_meta" style="color:var(--muted)">يعرض جميع الرسائل بالترتيب</small>
            </div>
            <div id="client_chat_messages" class="messages"></div>
            <div class="reply-bar">
              <input id="reply_input" type="text" placeholder="اكتب رد الأدمن..." />
              <button id="reply_btn" class="btn" type="button">SEND</button>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="tab-controls30" class="tab-pane">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:14px">
          <h4 style="margin:0;color:var(--accent)">🎛️ 30 خيار تعديل وإضافة (موقع + رسائل + بيانات + سكرينات + مشرفين)</h4>
          <div style="display:flex;gap:8px;flex-wrap:wrap">
            <button id="export_cfg_btn" class="btn ghost" type="button">📤 تصدير JSON</button>
            <button id="save_all_30_btn" class="btn" type="button">💾 حفظ كل الـ 30 خيار</button>
          </div>
        </div>

        <div class="grid-2">
          <div class="opt-box"><div class="opt-head"><span>01. عنوان الموقع / البوت</span><span>SITE</span></div><input data-cfg="bot_title" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>02. عبارة المطور</span><span>BRAND</span></div><input data-cfg="dev_label" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>03. عنوان لوحة الأدمن</span><span>PANEL</span></div><input data-cfg="admin_panel_title" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>04. كود البرومو</span><span>PROMO</span></div><input data-cfg="promo_code" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>05. رابط التسجيل</span><span>LINK</span></div><input data-cfg="download_link" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>06. ميزة البرومو</span><span>BONUS</span></div><input data-cfg="promo_benefit" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>07. الحد الأدنى للإيداع</span><span>MIN</span></div><input data-cfg="min_amount" type="number" /></div>
          <div class="opt-box"><div class="opt-head"><span>08. الحد الأقصى للإيداع</span><span>MAX</span></div><input data-cfg="max_amount" type="number" /></div>
          <div class="opt-box"><div class="opt-head"><span>09. رابط جروب VIP</span><span>VIP</span></div><input data-cfg="vip_group_link" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>10. رابط القناة</span><span>CHAN</span></div><input data-cfg="channel_link" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>11. لون النيون الأساسي</span><span>THEME</span></div><input data-cfg="admin_theme_accent" type="color" /></div>
          <div class="opt-box"><div class="opt-head"><span>12. لون الخلفية</span><span>BG</span></div><input data-cfg="admin_theme_bg" type="color" /></div>
          <div class="opt-box"><div class="opt-head"><span>13. سرعة التحديث (ثواني)</span><span>POLL</span></div><input data-cfg="admin_poll_seconds" type="number" /></div>
          <div class="opt-box"><div class="opt-head"><span>14. حد رسائل الشات</span><span>LOG</span></div><input data-cfg="admin_max_messages" type="number" /></div>
          <div class="opt-box"><div class="opt-head"><span>15. دور المشرف الافتراضي</span><span>ROLE</span></div><input data-cfg="admin_default_role" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>16. نص الدعم الفني</span><span>TEXT</span></div><input data-cfg="support_text" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>17. الأسئلة الشائعة</span><span>FAQ</span></div><input data-cfg="faq_text" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>18. إضافة/تعديل نص إضافي</span><span>NOTE</span></div><input data-cfg="fallback_msg" type="text" /></div>
          <div class="opt-box"><div class="opt-head"><span>19. رسالة الترحيب</span><span>MSG</span></div><textarea data-cfg="welcome_text" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>20. السؤال الأول</span><span>MSG</span></div><textarea data-cfg="first_question" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>21. رسالة بيري بلس</span><span>MSG</span></div><textarea data-cfg="perry_msg" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>22. رسالة باقي المنصات</span><span>MSG</span></div><textarea data-cfg="other_msg" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>23. رسالة التسجيل</span><span>MSG</span></div><textarea data-cfg="register_msg" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>24. رسالة الحد الأدنى</span><span>MSG</span></div><textarea data-cfg="min_msg" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>25. رسالة قبول التسجيل</span><span>MSG</span></div><textarea data-cfg="confirm_msg" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>26. رسالة رفض السكرين</span><span>SCREEN</span></div><textarea data-cfg="reject_register_msg" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>27. رسالة رفض الإيداع</span><span>SCREEN</span></div><textarea data-cfg="reject_deposit_msg" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>28. رسالة الصيانة</span><span>SYS</span></div><textarea data-cfg="maintenance_msg" rows="2"></textarea></div>
          <div class="opt-box"><div class="opt-head"><span>29. إضافة/تعديل المنصات</span><span>LIST</span></div><textarea data-cfg-list="platforms" rows="3"></textarea></div>
        </div>

        <div class="grid-2" style="margin-top:12px">
          <label class="toggle-row">
            <span>30. وضع الصيانة + إظهار ردود البوت + سجل التدقيق</span>
            <input data-cfg-bool="maintenance_mode" type="checkbox" />
          </label>
          <label class="toggle-row">
            <span>إظهار ردود البوت داخل الشات</span>
            <input data-cfg-bool="admin_show_bot_replies" type="checkbox" />
          </label>
        </div>
      </div>
    </section>

    <section id="tab-bans" class="tab-pane">
      <div class="card">
        <h4 style="margin-top:0;color:var(--danger)">🚫 حظر اللاعبين وحظر المستخدمين (محلي + مزامنة)</h4>
        <div class="connect-row" style="margin-bottom:12px">
          <div class="field"><label>ID أو اسم اللاعب / المستخدم</label><input id="ban_target" type="text" placeholder="مثال: 123456789 أو PlayerTag" /></div>
          <div class="field"><label>السبب</label><input id="ban_reason" type="text" placeholder="مخالفة / سكرين مزيف" /></div>
          <button id="add_ban_btn" class="btn danger" type="button">⛔ حظر الآن</button>
        </div>
        <div id="bans_list"></div>
      </div>
    </section>

    <section id="tab-admins" class="tab-pane">
      <div class="card">
        <h4 style="margin-top:0;color:var(--accent)">👮 إضافة المشرفين وتعديل الصلاحيات</h4>
        <div class="connect-row" style="margin-bottom:12px">
          <div class="field"><label>ID المشرف</label><input id="adm_uid" type="text" placeholder="7370281601" /></div>
          <div class="field"><label>الدور</label><input id="adm_role" type="text" value="moderator" /></div>
          <button id="save_adm_btn" class="btn" type="button">➕ حفظ المشرف</button>
        </div>
        <div id="adm_perms_box" class="perms-box" style="margin-bottom:12px"></div>
        <div id="admins_list"></div>
      </div>
    </section>

    <section id="tab-users" class="tab-pane">
      <div class="card">
        <h4 style="margin-top:0;color:var(--accent)">👥 المستخدمين</h4>
        <div id="users_list"></div>
      </div>
    </section>

    <section id="tab-stats" class="tab-pane">
      <div class="card">
        <h4 style="margin-top:0;color:var(--accent)">📊 الإحصائيات</h4>
        <div id="stats_grid" class="stats-grid"></div>
      </div>
    </section>

    <section id="tab-broadcast" class="tab-pane">
      <div class="card">
        <h4 style="margin-top:0;color:var(--accent)">📢 البث للكل</h4>
        <textarea id="broadcast_text" rows="4" placeholder="اكتب رسالة البث..." style="margin-bottom:10px"></textarea>
        <button id="broadcast_btn" class="btn" type="button">🚀 إرسال للجميع</button>
      </div>
    </section>
  </main>

  <div id="toast" class="toast"></div>

<script>
const STORAGE_KEY = 'numrat_hacker_auth_v4';
const BANS_KEY = 'numrat_hacker_bans_v4';
const PERMS = [
  ['review_screenshots','مراجعة السكرينات'],['view_users','عرض المستخدمين'],['delete_users','حذف المستخدمين'],
  ['message_users','مراسلة المستخدمين'],['view_user_details','تفاصيل المستخدم'],['view_statistics','الإحصائيات'],
  ['view_platforms','عرض المنصات'],['add_platforms','إضافة منصة'],['delete_platforms','حذف منصة'],
  ['edit_templates','تعديل الرسائل'],['broadcast_messages','البث العام'],['manage_admins','إدارة المشرفين']
];

let allClientChats = [];
let selectedClientId = null;
let pollTimer = null;

function showToast(msg, isErr = false) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.className = 'toast' + (isErr ? ' err' : '');
  t.style.display = 'block';
  clearTimeout(t._timer);
  t._timer = setTimeout(() => { t.style.display = 'none'; }, 3500);
}
function escapeHtml(s) {
  return String(s ?? '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
}
function getAuth() {
  return {
    baseUrl: document.getElementById('api_url').value.trim().replace(/\/+$/, ''),
    pass: document.getElementById('admin_pass').value.trim()
  };
}
function authHeaders() {
  const { pass } = getAuth();
  return { 'Content-Type': 'application/json', 'X-Admin-Password': pass, 'Authorization': 'Bearer ' + pass };
}
function setConnected(ok) {
  const p = document.getElementById('conn_pill');
  p.textContent = ok ? '● ONLINE // النمرود'● OFFLINE';
  p.className = 'status-pill' + (ok ? ' ok' : '');
}
function applyTheme(cfg) {
  if (cfg.admin_theme_accent) document.documentElement.style.setProperty('--accent', cfg.admin_theme_accent);
  if (cfg.admin_theme_bg) document.documentElement.style.setProperty('--bg', cfg.admin_theme_bg);
}
function fillConfigForm(cfg) {
  applyTheme(cfg);
  document.querySelectorAll('[data-cfg]').forEach(el => { if (cfg[el.dataset.cfg] !== undefined) el.value = cfg[el.dataset.cfg]; });
  document.querySelectorAll('[data-cfg-list]').forEach(el => { if (Array.isArray(cfg[el.dataset.cfgList])) el.value = cfg[el.dataset.cfgList].join('\n'); });
  document.querySelectorAll('[data-cfg-bool]').forEach(el => { if (cfg[el.dataset.cfgBool] !== undefined) el.checked = Boolean(cfg[el.dataset.cfgBool]); });
}
function collectConfigForm() {
  const payload = {};
  document.querySelectorAll('[data-cfg]').forEach(el => payload[el.dataset.cfg] = el.value);
  document.querySelectorAll('[data-cfg-list]').forEach(el => payload[el.dataset.cfgList] = el.value.split('\n').map(s => s.trim()).filter(Boolean));
  document.querySelectorAll('[data-cfg-bool]').forEach(el => payload[el.dataset.cfgBool] = el.checked);
  payload.admin_auto_scroll = true;
  payload.admin_show_user_ids = true;
  payload.admin_allow_delete_users = true;
  payload.admin_allow_edit_admins = true;
  payload.admin_allow_broadcast = true;
  payload.admin_audit_enabled = true;
  return payload;
}

function getBans() {
  try { return JSON.parse(localStorage.getItem(BANS_KEY) || '[]'); } catch (_) { return []; }
}
function saveBans(list) {
  localStorage.setItem(BANS_KEY, JSON.stringify(list));
  renderBans();
}
function renderBans() {
  const list = getBans();
  const box = document.getElementById('bans_list');
  box.innerHTML = list.length ? list.map((b, i) => `
    <div class="toggle-row" style="margin-bottom:8px">
      <div><b>🚫 ${escapeHtml(b.target)}</b> — <small style="color:var(--muted)">${escapeHtml(b.reason || 'بدون سبب')}</small></div>
      <button class="btn ghost" onclick="removeBan(${i})">فك الحظر</button>
    </div>
  `).join('') : '<p style="color:var(--muted)">لا يوجد محظورون حالياً.</p>';
}
function removeBan(i) {
  const list = getBans();
  list.splice(i, 1);
  saveBans(list);
  showToast('✅ تم فك الحظر');
}

function normalizeConversations(data) {
  const raw = Array.isArray(data) ? data : (data.conversations || data.clients || data.chats || []);
  const map = new Map();
  for (const item of raw) {
    const cid = String(item.chat_id ?? item.user_id ?? item.id ?? '');
    if (!cid) continue;
    if (!map.has(cid)) map.set(cid, { id: cid, name: item.name || ('مستخدم ' + cid), username: item.username || '', messages: [] });
    const client = map.get(cid);
    if (Array.isArray(item.messages)) {
      for (const m of item.messages) {
        client.messages.push({ direction: m.direction || 'in', kind: m.kind || '', text: m.text ?? '', time: m.time || '' });
      }
    }
  }
  return Array.from(map.values());
}

async function connectAndLoad(silent = false) {
  const { baseUrl, pass } = getAuth();
  if (!baseUrl) return showToast('اكتب رابط السيرفر', true);
  try {
    const h = await fetch(`${baseUrl}/api/health`);
    if (!h.ok) throw new Error('Health failed');
    const r = await fetch(`${baseUrl}/api/config`, { headers: authHeaders() });
    if (r.status === 401) { setConnected(false); if (!silent) showToast('كلمة المرور غلط', true); return; }
    if (!r.ok) throw new Error('HTTP ' + r.status);
    const cfg = await r.json();
    fillConfigForm(cfg);
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ baseUrl, pass }));
    setConnected(true);
    if (!silent) showToast('✅ تم الربط ببوت النمرات');
    await Promise.all([loadConversations(), loadStats(), loadAdminsAndUsers()]);
    clearInterval(pollTimer);
    pollTimer = setInterval(() => loadConversations().catch(() => {}), Math.max(2, Math.min(30, Number(cfg.admin_poll_seconds || 4))) * 1000);
  } catch (e) {
    setConnected(false);
    if (!silent) showToast('❌ ' + e.message, true);
  }
}

async function loadConversations() {
  const { baseUrl } = getAuth();
  const r = await fetch(`${baseUrl}/api/conversations?full=1`, { headers: authHeaders() });
  if (!r.ok) return;
  allClientChats = normalizeConversations(await r.json());
  renderClientList();
  renderClientChatThread(false);
}

async function loadStats() {
  const { baseUrl } = getAuth();
  const r = await fetch(`${baseUrl}/api/stats`, { headers: authHeaders() });
  if (!r.ok) return;
  const s = await r.json();
  document.getElementById('stats_grid').innerHTML = `
    <div class="stat"><div class="num">${s.total_users ?? 0}</div><div>العملاء</div></div>
    <div class="stat"><div class="num">${s.total_messages ?? 0}</div><div>الرسائل</div></div>
    <div class="stat"><div class="num">${s.bot_replies ?? 0}</div><div>ردود البوت</div></div>
    <div class="stat"><div class="num">${getBans().length}</div><div>المحظورين</div></div>
  `;
}

async function loadAdminsAndUsers() {
  const { baseUrl } = getAuth();
  const [aRes, uRes] = await Promise.all([
    fetch(`${baseUrl}/api/admins`, { headers: authHeaders() }),
    fetch(`${baseUrl}/api/users`, { headers: authHeaders() })
  ]);
  if (aRes.ok) {
    const admins = await aRes.json();
    const entries = Object.entries(admins || {});
    document.getElementById('admins_list').innerHTML = entries.length ? entries.map(([uid, info]) => `
      <div class="toggle-row" style="margin-bottom:8px">
        <div><b>${escapeHtml(uid)}</b> — <small style="color:var(--muted)">${escapeHtml(info.role || 'admin')}</small></div>
        <button class="btn danger" onclick="deleteAdmin('${escapeHtml(uid)}')">حذف</button>
      </div>
    `).join('') : '<p style="color:var(--muted)">لا يوجد مشرفون إضافيون.</p>';
  }
  if (uRes.ok) {
    const users = await uRes.json();
    const entries = Object.entries(users || {});
    document.getElementById('users_list').innerHTML = entries.length ? entries.map(([uid, info]) => `
      <div class="toggle-row" style="margin-bottom:8px">
        <div><b>${escapeHtml(info.name || 'مستخدم')}</b> (${escapeHtml(uid)})</div>
        <div style="display:flex;gap:6px">
          <button class="btn danger" onclick="quickBan('${escapeHtml(uid)}')">حظر</button>
          <button class="btn ghost" onclick="deleteUser('${escapeHtml(uid)}')">حذف</button>
        </div>
      </div>
    `).join('') : '<p style="color:var(--muted)">لا يوجد مستخدمون.</p>';
  }
}
function quickBan(uid) {
  const list = getBans();
  if (!list.some(x => x.target === uid)) list.unshift({ target: uid, reason: 'حظر سريع من اللوحة' });
  saveBans(list);
  showToast('🚫 تم حظر ' + uid);
}
async function deleteAdmin(uid) {
  const { baseUrl } = getAuth();
  if ((await fetch(`${baseUrl}/api/admins/${encodeURIComponent(uid)}`, { method: 'DELETE', headers: authHeaders() })).ok) {
    showToast('✅ تم حذف المشرف'); loadAdminsAndUsers();
  }
}
async function deleteUser(uid) {
  const { baseUrl } = getAuth();
  if ((await fetch(`${baseUrl}/api/users/${encodeURIComponent(uid)}`, { method: 'DELETE', headers: authHeaders() })).ok) {
    showToast('✅ تم حذف المستخدم'); loadAdminsAndUsers();
  }
}

function renderClientList() {
  const q = document.getElementById('search_input').value.trim().toLowerCase();
  const list = document.getElementById('client_list');
  const filtered = allClientChats.filter(c => String(c.id).toLowerCase().includes(q) || String(c.name).toLowerCase().includes(q));
  list.innerHTML = filtered.length ? filtered.map(c => {
    const last = c.messages[c.messages.length - 1];
    return `<div class="client-item ${String(c.id) === String(selectedClientId) ? 'active' : ''}" data-id="${escapeHtml(c.id)}">
      <div style="font-weight:bold">${escapeHtml(c.name)}</div>
      <small style="color:var(--muted)">${escapeHtml(last ? last.text.slice(0, 38) : 'لا توجد رسائل')}</small>
    </div>`;
  }).join('') : '<p style="color:var(--muted);text-align:center">لا يوجد عملاء</p>';
  list.querySelectorAll('.client-item').forEach(el => el.addEventListener('click', () => {
    selectedClientId = el.dataset.id; renderClientList(); renderClientChatThread(true);
  }));
}

function renderClientChatThread(forceScroll = false) {
  const box = document.getElementById('client_chat_messages');
  const client = allClientChats.find(c => String(c.id) === String(selectedClientId));
  if (!client) {
    document.getElementById('client_chat_header').textContent = 'اختر عميلاً';
    box.innerHTML = '<p style="color:var(--muted);margin:auto">اختر عميلاً من القائمة.</p>';
    return;
  }
  document.getElementById('client_chat_header').textContent = `💬 ${client.name} (${client.id})`;
  document.getElementById('client_chat_meta').textContent = `إجمالي الرسائل: ${client.messages.length}`;
  box.innerHTML = client.messages.map(m => {
    const out = ['out','bot','admin','assistant'].includes(String(m.direction || '').toLowerCase());
    const tag = !out ? '👤 العميل' : (m.kind === 'admin' ? '🛡️ أدمن' : (m.kind === 'broadcast' ? '📢 بث' : '🤖 البوت'));
    return `<div class="bubble ${out ? 'out' : 'in'}"><div class="bubble-meta">${tag} · ${escapeHtml(m.time || '')}</div><div>${escapeHtml(m.text || '')}</div></div>`;
  }).join('');
  if (forceScroll) box.scrollTop = box.scrollHeight;
}

document.getElementById('adm_perms_box').innerHTML = PERMS.map(([k, l]) =>
  `<label class="toggle-row"><span>${l}</span><input type="checkbox" class="adm-perm" value="${k}" /></label>`
).join('');

document.getElementById('add_ban_btn').addEventListener('click', () => {
  const target = document.getElementById('ban_target').value.trim();
  if (!target) return showToast('اكتب ID أو اسم اللاعب', true);
  const reason = document.getElementById('ban_reason').value.trim();
  const list = getBans();
  list.unshift({ target, reason });
  saveBans(list);
  document.getElementById('ban_target').value = '';
  document.getElementById('ban_reason').value = '';
  showToast('🚫 تمت الإضافة لقائمة الحظر');
});

document.getElementById('save_adm_btn').addEventListener('click', async () => {
  const uid = document.getElementById('adm_uid').value.trim();
  if (!uid) return showToast('اكتب ID المشرف', true);
  const role = document.getElementById('adm_role').value.trim() || 'moderator';
  const permissions = Array.from(document.querySelectorAll('.adm-perm:checked')).map(el => el.value);
  const { baseUrl } = getAuth();
  const r = await fetch(`${baseUrl}/api/admins`, { method: 'POST', headers: authHeaders(), body: JSON.stringify({ uid, role, permissions }) });
  if (r.ok) { showToast('✅ تم حفظ المشرف'); loadAdminsAndUsers(); } else showToast('❌ فشل الحفظ', true);
});

document.getElementById('save_all_30_btn').addEventListener('click', async () => {
  const { baseUrl } = getAuth();
  const payload = collectConfigForm();
  const r = await fetch(`${baseUrl}/api/config`, { method: 'POST', headers: authHeaders(), body: JSON.stringify(payload) });
  if (r.ok) { applyTheme(payload); showToast('✅ تم حفظ كل الـ 30 خيار'); } else showToast('❌ فشل الحفظ', true);
});

document.getElementById('export_cfg_btn').addEventListener('click', () => {
  const blob = new Blob([JSON.stringify(collectConfigForm(), null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'numrat_config_30.json';
  a.click();
});

document.querySelectorAll('.nav-btn').forEach(btn => btn.addEventListener('click', () => {
  document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));
  btn.classList.add('active');
  document.getElementById('tab-' + btn.dataset.tab).classList.add('active');
  if (btn.dataset.tab === 'stats') loadStats();
  if (btn.dataset.tab === 'bans') renderBans();
}));

document.getElementById('connect_btn').addEventListener('click', () => connectAndLoad(false));
document.getElementById('refresh_btn').addEventListener('click', () => loadConversations());
document.getElementById('search_input').addEventListener('input', renderClientList);
document.getElementById('reply_btn').addEventListener('click', async () => {
  if (!selectedClientId) return showToast('اختر عميلاً', true);
  const text = document.getElementById('reply_input').value.trim();
  if (!text) return;
  const { baseUrl } = getAuth();
  const r = await fetch(`${baseUrl}/api/reply`, { method: 'POST', headers: authHeaders(), body: JSON.stringify({ chat_id: selectedClientId, text }) });
  if (r.ok) { document.getElementById('reply_input').value = ''; showToast('✅ تم الإرسال'); await loadConversations(); }
});
document.getElementById('broadcast_btn').addEventListener('click', async () => {
  const text = document.getElementById('broadcast_text').value.trim();
  if (!text) return;
  const { baseUrl } = getAuth();
  const r = await fetch(`${baseUrl}/api/broadcast`, { method: 'POST', headers: authHeaders(), body: JSON.stringify({ text }) });
  if (r.ok) { document.getElementById('broadcast_text').value = ''; showToast('✅ تم البث'); }
});

window.addEventListener('DOMContentLoaded', () => {
  renderBans();
  try {
    const s = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}');
    if (s.baseUrl) document.getElementById('api_url').value = s.baseUrl;
    if (s.pass) document.getElementById('admin_pass').value = s.pass;
  } catch (_) {}
  connectAndLoad(true);
});
</script>
</body>
</html>
