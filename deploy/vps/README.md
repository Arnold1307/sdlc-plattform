# Go-Live-Runbook: SDLC-Suite auf einem Linux-VPS (IP-TLS mit Caddy)

Dieses Verzeichnis startet die vier SDLC-Anwendungen (**SpecLab**, **company-brain**, **company-mcp**, **Lodestar**) hinter **Caddy 2.11.9** mit einem kurzlebigen, öffentlich vertrauenswürdigen Let's-Encrypt-IP-Zertifikat, HSTS und isolierten PostgreSQL-Datenbanken. Es wird keine Basisdomain benötigt. Die Zertifikate laufen nach 160 Stunden ab und werden von Caddy automatisch erneuert; das persistente Volume `caddy_data` muss erhalten bleiben.

## 1. Server & Netzwerk vorbereiten

- Linux-VPS (z. B. Ubuntu 24.04, mindestens 4 vCPU / 8 GB RAM empfohlen für alle vier Java-Dienste) mit Docker & Docker Compose Plugin.
- Die öffentliche IPv4-Adresse des VPS kommt in `PUBLIC_IP`. Caddy fordert dafür über ACME das Let's-Encrypt-Profil `shortlived` an. Port 80 und TCP 443 müssen für ACME-Validierung erreichbar sein.
- Die Host-Firewall und die Firewall des Providers müssen SSH, HTTP, HTTPS und die drei Dienstports erlauben:
  ```bash
  sudo ufw allow 22/tcp
  sudo ufw allow 80/tcp
  sudo ufw allow 443/tcp
  sudo ufw allow 443/udp
  sudo ufw allow 8444/tcp
  sudo ufw allow 8445/tcp
  sudo ufw allow 8446/tcp
  sudo ufw enable
  ```

## 2. Repositories auschecken

```bash
mkdir -p /opt/sdlc && cd /opt/sdlc
git clone https://github.com/Arnold1307/sdlc-plattform.git
git clone https://github.com/Arnold1307/SpecLab.git
git clone https://github.com/Arnold1307/company-brain.git
git clone https://github.com/Arnold1307/company-mcp.git
git clone https://github.com/Arnold1307/Lodestar.git
git clone https://github.com/Arnold1307/sdlc-contracts.git
```

Falls `company-mcp` lokal gebaut wird, vorher einmalig die gemeinsamen Contracts ins lokale Maven-Repo installieren:

```bash
(cd /opt/sdlc/sdlc-contracts/java/outbox && ./mvnw -B install -DskipTests)
```

## 3. Public IP & Secrets setzen

```bash
cd /opt/sdlc/sdlc-plattform/deploy/vps
cp .env.prod.example .env
chmod 600 .env
```

`PUBLIC_IP` durch die öffentliche IPv4-Adresse ersetzen und alle Pflichtfelder in `.env` ausfüllen (Zufallswerte mit `openssl rand -base64 32` erzeugen). In der Entra-App für company-mcp muss als **Web**-Redirect-URI exakt `https://<PUBLIC_IP>:8445/login/oauth2/code/entra-id` registriert sein.

## 4. Deployment ist derzeit gesperrt

**Nicht** `docker compose up --build` auf Produktion ausführen. Das würde Images direkt aus den Checkouts bauen und die geschützte Promotion, Signatur-/Provenance-Prüfung, Slipway-Nachweise, Gate 3, Release-Ereignisse und den Rollback-Ablauf umgehen. `compose.prod.yml` ist deshalb kein manueller Startweg.

Der produktive Rollout darf erst über den freigegebenen Slipway-Releasepfad erfolgen. Der gemeinsame Deploy-Workflow enthält aktuell noch einen absichtlichen Zielplattform-Platzhalter und bricht vor dem Deploy ab. Vor einer Freigabe müssen ein digestbasierter Compose-Aufruf für attestierte Artefakte, deren Signatur-/Provenance-Prüfung, der Anschluss des Aufrufers an Slipways Nachweiskette und die erforderlichen Release-Nachweise eingerichtet sein. Bis dahin wird der Stack nicht gestartet.

`deploy-release.sh` ist nur ein VPS-Adapter, noch kein freigegebener Releasepfad: Er prüft eine vollständige GHCR-Image-Map mit SHA256-Digests, lädt diese Images und startet Compose mit `--no-build`. Er verifiziert selbst keine Attestierungen und erzeugt keine Slipway-Nachweise oder Release-Ereignisse. Nach jedem erfolgreichen Rollout speichert er die aktive und die vorherige Image-Map atomar in `<env-file>.images` (Dateimodus 0600; keine Geheimnisse). Diese Statusdatei muss auf dem VPS erhalten bleiben. Schlägt ein Rollout beim Image-Pull, Compose-Start, Container-Healthcheck oder öffentlichen Health-Check fehl, versucht der Adapter den letzten gespeicherten Digest-Satz wiederherzustellen. Der explizite `rollback`-Befehl verwendet den vorherigen gespeicherten Digest-Satz und tauscht die beiden Einträge nach erfolgreichem Health-Check. Die DB-Daten werden nicht zurückgesetzt; Datenbankmigrationen werden durch Image-Rollback nicht rückgängig gemacht. Ohne gespeicherten vorherigen Digest-Satz ist kein automatischer Rollback möglich.

```bash
./deploy-release.sh deploy --env-file .env \
  --speclab-backend ghcr.io/owner/speclab-backend@sha256:<64-hex> \
  --speclab-frontend ghcr.io/owner/speclab-frontend@sha256:<64-hex> \
  --brain ghcr.io/owner/company-brain@sha256:<64-hex> \
  --mcp-backend ghcr.io/owner/company-mcp-backend@sha256:<64-hex> \
  --mcp-frontend ghcr.io/owner/company-mcp-frontend@sha256:<64-hex> \
  --lodestar ghcr.io/owner/lodestar@sha256:<64-hex>
```

Nur wenn dieser Aufruf in den freigegebenen Slipway-Pfad eingebunden und autorisiert wurde, startet er einen Rollout. Auch ein manueller Rollback ist ein autorisierter Betriebsschritt. Der Aufruf auf den vorherigen gespeicherten Digest-Satz lautet:

```bash
./deploy-release.sh rollback --env-file .env
```

Nach dem Rollout prüft der Adapter SpecLab und company-mcp über ihre Frontends sowie company-brain und Lodestar über ihre Health-Endpunkte. Der Zustand kann zusätzlich geprüft werden:

```bash
docker compose -f compose.prod.yml ps
curl --fail https://<PUBLIC_IP>/
curl --fail https://<PUBLIC_IP>:8444/actuator/health
curl --fail https://<PUBLIC_IP>:8445/
curl --fail https://<PUBLIC_IP>:8446/actuator/health
```

Caddy beschafft und erneuert die kurzlebigen IP-Zertifikate automatisch, sobald der freigegebene Rollout den Stack startet. Die öffentlichen Adressen verwenden getrennte Ports:

- SpecLab: `https://<PUBLIC_IP>`
- company-brain: `https://<PUBLIC_IP>:8444`
- company-mcp: `https://<PUBLIC_IP>:8445`
- Lodestar: `https://<PUBLIC_IP>:8446`
- Lodestar-Health: `https://<PUBLIC_IP>:8446/actuator/health`

## 5. Automatische Backups einrichten

```bash
chmod +x backup.sh restore.sh
./backup.sh
```

Cronjob (`crontab -e`) für tägliches Backup um 03:00 Uhr:

```cron
0 3 * * * cd /opt/sdlc/sdlc-plattform/deploy/vps && ./backup.sh >> /var/log/sdlc-backup.log 2>&1
```

Restore im Notfall:

```bash
./restore.sh speclab-db ./backups/speclab-db-<zeitstempel>.dump
```

## Hinweise zur Sicherheit

- Keine Datenbank- oder internen Backend-Ports sind am Host veröffentlicht; nur Caddy lauscht extern auf 80, 443 und 8444-8446 (`edge`- und isolierte Dienst-Netzwerke).
- Caddy erzwingt HTTPS, setzt HSTS (`max-age=31536000; includeSubDomains`), `nosniff`, `Referrer-Policy` und `Permissions-Policy` und blockt `/swagger-ui*`, `/api-docs*` sowie nicht-Health-`/actuator/*`-Endpunkte am Rand.
- Demo-Seeds und Standard-Passwörter werden in allen vier Diensten im `prod`-Profil abgewiesen.
- Nach dem ersten Login in SpecLab sollten `SPECLAB_BOOTSTRAP_ADMIN_USERNAME` und `SPECLAB_BOOTSTRAP_ADMIN_PASSWORD` wieder aus `.env` entfernt werden.
