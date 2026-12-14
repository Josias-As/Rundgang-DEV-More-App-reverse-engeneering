# Baut den Flow „RG Mangel Teams-Aufgabe“ (Paket 41, Schritt 4) als Importpaket (Power Automate, „Paket importieren (Legacy)“).
# Alle Ausdrücke und die Karte werden wörtlich aus pakete/PAKET_41_TEAMS_AUFGABE.md gelesen bzw. gegen das Dokument geprüft.
# Liste und Spalten: Builder-Export 14.12. 08:17 (References/DataSources.json, RG_Maengel).
# Aufruf (im Repo-Wurzelordner): python3 -I werkzeuge/flow_p41.py
import json, os, re, sys, zipfile, uuid, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = open(os.path.join(ROOT, "pakete", "PAKET_41_TEAMS_AUFGABE.md"), encoding="utf-8").read()
ZIEL = os.path.join(ROOT, "arbeit", "2026-12-14_Abschlussplan", "P41_Flow_Import")

SITE = "https://technoformgroup.sharepoint.com/sites/IMSKonzept"   # belegt: DatasetName im Builder-Export
LISTE = "499cf280-95bc-4f64-920e-88a837ff1b59"                      # belegt: TableName RG_Maengel im Builder-Export
TESTEMPFAENGER = "Josias.Assefaw@technoform.com"                    # belegt: creator im Export-Manifest
NAME = "RG Mangel Teams-Aufgabe"

def aus_md(s):
    # jeder Ausdruck muss wörtlich im Paket stehen
    if s not in MD:
        sys.exit(f"ABBRUCH: nicht wörtlich im Paket: {s}")
    return s

# Schritt 4 aus dem Dokument schneiden
s4 = MD[MD.index("## Schritt 4"):MD.index("## Test")]
trig_bed = re.search(r"```\n\s*(@and\(.*?)\n\s*```", s4, re.S).group(1).strip()
karte = json.loads(re.search(r"\*\*JSON für `KarteJSON`:\*\*\s*```json\n(.*?)\n```", s4, re.S).group(1))

SP = {"connectionName": "shared_sharepointonline", "operationId": None,
      "apiId": "/providers/Microsoft.PowerApps/apis/shared_sharepointonline"}
def sp(op, params, after):
    h = dict(SP); h["operationId"] = op
    p = {"dataset": SITE, "table": LISTE}; p.update(params)
    return {"type": "OpenApiConnection", "inputs": {"host": h, "parameters": p,
            "authentication": "@parameters('$authentication')"}, "runAfter": after}

T = "@triggerOutputs()?['body/"
ID = "@triggerOutputs()?['body/ID']"
TITEL = "@triggerOutputs()?['body/Title']"
OK = ["Succeeded"]

e_karte_am = aus_md("triggerOutputs()?['body/AufgabeGesendetAm']")
e_empf = aus_md("if(empty(variables('Testempfaenger')), triggerOutputs()?['body/ZustaendigEmail'], variables('Testempfaenger'))")
e_msg = aus_md("string(outputs('KarteJSON'))")
e_upd = aus_md("Danke, Antwort ist angekommen.")
e_jetzt_am = aus_md("body('Jetzt')?['AufgabeGesendetAm']")
e_jetzt_st = aus_md("body('Jetzt')?['Status']?['Value']")
e_aktion = aus_md("body('Karte')?['data']?['aktion']")
e_am = aus_md("convertFromUtc(utcNow(), 'W. Europe Standard Time', 'yyyy-MM-dd')")
e_von = aus_md("body('Karte')?['responder']?['displayName']")
e_vonmail = aus_md("toLower(coalesce(body('Karte')?['responder']?['email'], body('Karte')?['responder']?['userPrincipalName']))")
e_komm = aus_md("body('Karte')?['data']?['kommentar']")
e_antw_ok = aus_md("concat('Erledigt (', body('Karte')?['responder']?['displayName'], ', ', convertFromUtc(utcNow(), 'W. Europe Standard Time', 'dd.MM.yyyy HH:mm'), ')')")
e_antw_nein = aus_md("concat('Geht nicht (', body('Karte')?['responder']?['displayName'], ', ', convertFromUtc(utcNow(), 'W. Europe Standard Time', 'dd.MM.yyyy HH:mm'), '): ', coalesce(body('Karte')?['data']?['kommentar'], '-'))")
aus_md("P14D"); aus_md("`Erledigt`"); aus_md("`Offen`"); aus_md("`erledigt`")

actions = {
    "Variable_initialisieren_Testempfaenger": {
        "type": "InitializeVariable",
        "inputs": {"variables": [{"name": "Testempfaenger", "type": "string", "value": TESTEMPFAENGER}]},
        "runAfter": {}},
    "Merken": sp("PatchItem", {"id": ID, "item/Title": TITEL, "item/AufgabeKarteAm": "@" + e_karte_am},
                 {"Variable_initialisieren_Testempfaenger": OK}),
    "KarteJSON": {"type": "Compose", "inputs": karte, "runAfter": {"Merken": OK}},
    "Karte": {
        "type": "OpenApiConnectionWebhook",
        "inputs": {"host": {"connectionName": "shared_teams", "operationId": "PostCardAndWaitForResponse",
                            "apiId": "/providers/Microsoft.PowerApps/apis/shared_teams"},
                   "parameters": {"poster": "Flow bot", "location": "Chat with Flow bot",
                                  "body/body/messageBody": "@" + e_msg,
                                  "body/body/updateMessage": e_upd,
                                  "body/body/recipient/to": "@" + e_empf},
                   "authentication": "@parameters('$authentication')"},
        "limit": {"timeout": "P14D"},
        "runAfter": {"KarteJSON": OK}},
    "Jetzt": sp("GetItem", {"id": ID}, {"Karte": OK}),
    "NochAktuell": {
        "type": "If",
        "expression": {"and": [
            {"equals": ["@" + e_jetzt_am, "@" + e_karte_am]},
            {"not": {"equals": ["@" + e_jetzt_st, "Erledigt"]}}]},
        "actions": {
            "Bedingung_Antwort_Erledigt": {
                "type": "If",
                "expression": {"and": [{"equals": ["@" + e_aktion, "erledigt"]}]},
                "actions": {
                    "Element_aktualisieren_Erledigt": sp("PatchItem", {
                        "id": ID, "item/Title": TITEL, "item/Status/Value": "Erledigt",
                        "item/ErledigtAm": "@" + e_am, "item/ErledigtVon": "@" + e_von,
                        "item/ErledigtVonEmail": "@" + e_vonmail, "item/ErledigtKommentar": "@" + e_komm,
                        "item/AufgabeAntwort": "@" + e_antw_ok}, {})},
                "else": {"actions": {
                    "Element_aktualisieren_Geht_nicht": sp("PatchItem", {
                        "id": ID, "item/Title": TITEL, "item/Status/Value": "Offen",
                        "item/AufgabeAntwort": "@" + e_antw_nein}, {})}},
                "runAfter": {}}},
        "else": {"actions": {}},
        "runAfter": {"Jetzt": OK}},
}

trigger = {"Wenn_ein_Element_erstellt_oder_geaendert_wird": {
    "type": "OpenApiConnection",
    "recurrence": {"interval": 1, "frequency": "Minute"},
    "splitOn": "@triggerOutputs()?['body/value']",
    "conditions": [{"expression": trig_bed}],
    "inputs": {"host": {"connectionName": "shared_sharepointonline", "operationId": "GetOnUpdatedItems",
                        "apiId": "/providers/Microsoft.PowerApps/apis/shared_sharepointonline"},
               "parameters": {"dataset": SITE, "table": LISTE},
               "authentication": "@parameters('$authentication')"}}}

FLOW_ID = "6b1f4a41-0000-4e41-9a41-000000000041"
definition = {
    "name": FLOW_ID, "id": f"/providers/Microsoft.Flow/flows/{FLOW_ID}", "type": "Microsoft.Flow/flows",
    "properties": {
        "apiId": "/providers/Microsoft.PowerApps/apis/shared_logicflows",
        "displayName": NAME,
        "definition": {
            "$schema": "https://schema.management.azure.com/providers/Microsoft.Logic/schemas/2016-06-01/workflowdefinition.json#",
            "contentVersion": "1.0.0.0",
            "parameters": {"$connections": {"defaultValue": {}, "type": "Object"},
                           "$authentication": {"defaultValue": {}, "type": "SecureObject"}},
            "triggers": trigger, "actions": actions},
        "connectionReferences": {
            "shared_sharepointonline": {"connectionName": "shared-sharepointonl-p41", "source": "Embedded",
                                        "id": "/providers/Microsoft.PowerApps/apis/shared_sharepointonline", "tier": "NotSpecified"},
            "shared_teams": {"connectionName": "shared-teams-p41", "source": "Embedded",
                             "id": "/providers/Microsoft.PowerApps/apis/shared_teams", "tier": "NotSpecified"}},
        "flowFailureAlertSubscribed": False, "isManaged": False}}

R_API_SP, R_CON_SP, R_API_T, R_CON_T = (str(uuid.uuid5(uuid.NAMESPACE_URL, "p41/" + x)) for x in
                                        ("api_sp", "con_sp", "api_t", "con_t"))
R_FLOW = FLOW_ID  # Prüfung H1: Ressourcen-Schlüssel = Ordnername = assetPaths (wie in echten Exporten)
def api(name, disp, icon):
    return {"id": f"/providers/Microsoft.PowerApps/apis/{name}", "name": name, "type": "Microsoft.PowerApps/apis",
            "suggestedCreationType": "Existing", "details": {"displayName": disp, "iconUri": icon},
            "configurableBy": "System", "hierarchy": "Child", "dependsOn": []}
def con(disp, icon, api_r):
    return {"type": "Microsoft.PowerApps/apis/connections", "suggestedCreationType": "Existing",
            "creationType": "Existing", "details": {"displayName": disp, "iconUri": icon},
            "configurableBy": "User", "hierarchy": "Child", "dependsOn": [api_r]}
I_SP = "https://connectoricons-prod.azureedge.net/releases/v1.0.1720/1.0.1720.3925/sharepointonline/icon.png"
I_T = "https://connectoricons-prod.azureedge.net/releases/v1.0.1722/1.0.1722.3936/teams/icon.png"
manifest = {"schema": "1.0",
            "details": {"displayName": NAME, "description": "Paket 41 Schritt 4, erzeugt mit werkzeuge/flow_p41.py",
                        "createdTime": "2026-12-14T12:00:00.0000000Z",
                        "packageTelemetryId": str(uuid.uuid5(uuid.NAMESPACE_URL, "p41/tel")),
                        "creator": TESTEMPFAENGER, "sourceEnvironment": ""},
            "resources": {
                R_FLOW: {"type": "Microsoft.Flow/flows", "suggestedCreationType": "New",
                         "creationType": "Existing, New, Update", "details": {"displayName": NAME},
                         "configurableBy": "User", "hierarchy": "Root",
                         "dependsOn": [R_API_SP, R_CON_SP, R_API_T, R_CON_T]},
                R_API_SP: api("shared_sharepointonline", "SharePoint", I_SP),
                R_CON_SP: con("SharePoint", I_SP, R_API_SP),
                R_API_T: api("shared_teams", "Microsoft Teams", I_T),
                R_CON_T: con("Microsoft Teams", I_T, R_API_T)}}

os.makedirs(ZIEL, exist_ok=True)
dpath = os.path.join(ZIEL, "definition.json")
json.dump(definition, open(dpath, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "werkzeuge", "validate_flow.py"), dpath],
                   capture_output=True, text=True)
print(r.stdout.strip())
if r.returncode:
    sys.exit("ABBRUCH: Validierung")

# eigene Prüfungen
ds = json.dumps(definition, ensure_ascii=False)
for feld in ("ZustaendigEmail", "AufgabeGesendetAm", "AufgabeKarteAm", "AufgabeAntwort", "ErledigtAm", "ErledigtVon",
             "ErledigtVonEmail", "ErledigtKommentar", "Frage", "RundgangName", "KategorieName", "Wert", "Kommentar",
             "Massnahme", "Frist", "FotoUrls", "Status"):
    assert feld in ds, feld
assert trig_bed.startswith("@and(") and trig_bed.count("(") == trig_bed.count(")")
assert [a["title"] for a in karte["actions"]] == ["Erledigt", "Geht nicht"]
assert {a["data"]["aktion"] for a in karte["actions"]} == {"erledigt", "gehtnicht"}
assert any(b.get("id") == "kommentar" for b in karte["body"])

zip_pfad = os.path.join(ZIEL, "RG_Mangel_Teams-Aufgabe_P41.zip")
with zipfile.ZipFile(zip_pfad, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=1))
    z.writestr("Microsoft.Flow/flows/manifest.json",
               json.dumps({"packageSchemaVersion": "1.0", "flowAssets": {"assetPaths": [FLOW_ID]}}))
    b = f"Microsoft.Flow/flows/{FLOW_ID}/"
    z.writestr(b + "definition.json", json.dumps(definition, ensure_ascii=False))
    z.writestr(b + "apisMap.json", json.dumps({"shared_sharepointonline": R_API_SP, "shared_teams": R_API_T}))
    z.writestr(b + "connectionsMap.json", json.dumps({"shared_sharepointonline": R_CON_SP, "shared_teams": R_CON_T}))
print("ok", os.path.relpath(zip_pfad, ROOT), "Aktionen:", 9, "Triggerbedingung:", trig_bed[:60] + "…")
