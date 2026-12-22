# Go-Live-Runbook: SDLC-Suite auf einem Linux-VPS (Auto-HTTPS mit Caddy)

Dieses Verzeichnis startet die vier öffentlichen SDLC-Anwendungen (**SpecLab**, **company-brain**, **company-mcp**, **Lodestar**) produktionsreif hinter **Caddy 2** mit automatischen Let's-Encrypt-Zertifikaten, HSTS und isolierten PostgreSQL-Datenbanken.

## 1. Server & DNS vorbereiten

- Linux-VPS (z. B. Ubuntu 24.04, mind. 4 vCPU / 8 GB RAM empfohlen für alle vier Java-Dienste) mit Docker & Docker Compose Plugin.
- DNS-A/AAAA-Records auf die Server-IP setzen für:
  - `speclab.<deine-domain>`
  - `brain.<deine-domain>`
  - `mcp.<deine-domain>`
  - `lodestar.<deine-domain>`
- Firewall absichern (nur SSH, HTTP, HTTPS offen):
  ```bash
  sudo ufw allow 22/tcp
  sudo ufw allow 80/tcp
  sudo ufw allow 443/tcp
  sudo ufw allow 443/udp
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

## 3. Secrets & Domains setzen

```bash
cd /opt/sdlc/sdlc-plattform/deploy/vps
cp .env.prod.example .env
chmod 600 .env
```

Alle Pflichtfelder in `.env` ausfüllen (Zufallswerte mit `openssl rand -base64 32` erzeugen).

## 4. Starten & prüfen

```bash
docker compose -f compose.prod.yml up -d --build
docker compose -f compose.prod.yml ps
```

Caddy beschafft die TLS-Zertifikate automatisch. Danach Erreichbarkeit prüfen:

- `https://<SPECLAB_DOMAIN>`
- `https://<BRAIN_DOMAIN>`
- `https://<MCP_DOMAIN>`
- `https://<LODESTAR_DOMAIN>/actuator/health`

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

- Keine Datenbank- oder internen Backend-Ports sind am Host veröffentlicht (`edge`- und isolierte Dienst-Netzwerke).
- Caddy erzwingt HTTPS, setzt HSTS (`max-age=31536000; includeSubDomains`), `nosniff`, `Referrer-Policy` und `Permissions-Policy` und blockt `/swagger-ui*`, `/api-docs*` sowie nicht-Health-`/actuator/*`-Endpunkte am Rand.
- Demo-Seeds und Standard-Passwörter werden in allen vier Diensten im `prod`-Profil abgewiesen.
- Nach dem ersten Login in SpecLab sollten `SPECLAB_BOOTSTRAP_ADMIN_USERNAME` und `SPECLAB_BOOTSTRAP_ADMIN_PASSWORD` wieder aus `.env` entfernt werden.
