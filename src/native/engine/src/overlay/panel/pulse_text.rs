//! Pulsar-specific navigation labels. Keep locale-independent action identifiers.
use crate::i18n::Locale;
pub(crate) fn label(locale:Locale,vi:&'static str,en:&'static str)->&'static str{
    if locale==Locale::Vi{return vi} if locale==Locale::En{return en}
    let row=match en{
        "Pulsar controls"=>["Pulsar 控制","Pulsar 操作","Pulsar 제어","Controles Pulsar","Controles Pulsar","Управление Pulsar","Pulsar-Steuerung"],
        "Connect"=>["连接","接続","연결","Conexión","Conectar","Подключение","Verbindung"],
        "Try / Tools"=>["体验 / 工具","試す / ツール","체험 / 도구","Probar / herramientas","Testar / ferramentas","Проба / инструменты","Testen / Werkzeuge"],
        "Try locally (no account)"=>["本地体验（无需账户）","ローカルで試す（アカウント不要）","로컬 체험 (계정 불필요)","Probar localmente (sin cuenta)","Testar localmente (sem conta)","Локальная проба (без аккаунта)","Lokal testen (ohne Konto)"],
        "Tools"=>["工具","ツール","도구","Herramientas","Ferramentas","Инструменты","Werkzeuge"],
        "Ready"=>["就绪","準備完了","준비 완료","Listo","Pronto","Готово","Bereit"],
        "Not ready"=>["未就绪","未接続","준비 안 됨","No listo","Não pronto","Не готово","Nicht bereit"],
        "Recently seen"=>["最近响应","応答あり","최근 응답","Respuesta reciente","Resposta recente","Недавний ответ","Kürzlich aktiv"],
        "Standby"=>["待机","待機中","대기 중","En espera","Aguardando","Ожидание","Standby"],
        "Online"=>["在线","接続済み","연결됨","En línea","Online","В сети","Verbunden"],
        "Seen"=>["已响应","応答あり","응답","Respuesta","Resposta","Ответ","Aktiv"],
        "Preview"=>["预览","プレビュー","미리보기","Vista previa","Prévia","Предпросмотр","Vorschau"],
        "Start"=>["开始","開始","시작","Iniciar","Iniciar","Старт","Start"],
        "Advanced controls"=>["高级控制","詳細操作","고급 제어","Controles avanzados","Controles avançados","Доп. управление","Erweitert"],
        "Connect saved tunnel"=>["连接已保存的隧道","保存済みトンネルに接続","저장된 터널 연결","Conectar túnel guardado","Conectar túnel salvo","Подключить сохранённый туннель","Gespeicherten Tunnel verbinden"],
        "Disconnect tunnel"=>["断开隧道","トンネルを切断","터널 연결 해제","Desconectar túnel","Desconectar túnel","Отключить туннель","Tunnel trennen"],
        "Edit tunnel ID / key"=>["编辑隧道 ID / 密钥","トンネル ID / キーを編集","터널 ID / 키 수정","Editar ID / clave","Editar ID / chave","Изменить ID / ключ","Tunnel-ID / Schlüssel ändern"],
        "Forget saved key"=>["忘记密钥","保存キーを削除","저장된 키 삭제","Olvidar clave guardada","Esquecer chave salva","Забыть ключ","Schlüssel vergessen"],
        "Open Inbox"=>["打开收件箱","受信フォルダー","받은 파일 열기","Abrir archivos recibidos","Abrir arquivos recebidos","Открыть входящие","Posteingang öffnen"],
        "Export plugin ZIP"=>["导出插件 ZIP","プラグイン ZIP を出力","플러그인 ZIP 내보내기","Exportar ZIP del plugin","Exportar ZIP do plugin","Экспорт ZIP плагина","Plugin-ZIP exportieren"],
        "Open ChatGPT Plugins"=>["打开 ChatGPT 插件","ChatGPT プラグイン","ChatGPT 플러그인 열기","Abrir plugins de ChatGPT","Abrir plugins do ChatGPT","Плагины ChatGPT","ChatGPT-Plugins öffnen"],
        "Windows startup folder"=>["Windows 启动文件夹","Windows スタートアップ","Windows 시작 폴더","Inicio de Windows","Inicialização do Windows","Автозагрузка Windows","Windows-Autostart"],
        _=>return en
    };
    row[match locale {Locale::ZhCn=>0,Locale::Ja=>1,Locale::Ko=>2,Locale::Es=>3,Locale::PtBr=>4,Locale::Ru=>5,Locale::De=>6,_=>0}]
}
