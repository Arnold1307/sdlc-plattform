---
format: factory-spec/v1
ref: 'SPEC-GP-PASSWD'
title: 'Passwort zurücksetzen'
version: 1
state: approved
checksum: sha256:51a3b55918233b178c06474b5d42dd603131decb3c243716d34a3ea79f317085
---

## Ziel

Registrierte Nutzer können ihr Passwort per E-Mail-Link selbst zurücksetzen, ohne Support zu kontaktieren.

## Nicht-Ziele

- Keine SMS- oder App-basierte Verifikation in dieser Version
- Keine Änderung der Anmelde- oder Session-Verwaltung
- Kein Admin-Reset durch Support-Mitarbeiter

## Akzeptanzkriterien

### AK-1

- **Gegeben** ein registrierter Nutzer mit bekannter E-Mail-Adresse
- **Wenn** er die Funktion „Passwort vergessen“ mit seiner E-Mail auslöst
- **Dann** erhält er innerhalb von fünf Minuten einen einmaligen Reset-Link
- **Kritisch** ja

### AK-2

- **Gegeben** ein gültiger, noch nicht abgelaufener Reset-Token
- **Wenn** der Nutzer den Link öffnet und ein neues Passwort setzt
- **Dann** wird das Passwort aktualisiert und der Token ungültig

### AK-3

- **Gegeben** ein abgelaufener oder bereits verwendeter Reset-Link
- **Wenn** der Nutzer den Link öffnet
- **Dann** sieht er eine Fehlermeldung und erhält keinen Zugriff auf das Formular

## Hintergrund

Golden-Path-Demo-Spec für WS-05. Der Lauf hängt an `ref` später einen Zeitstempel an (`SPEC-GP-PASSWD-<ts>`).

## Ticket-Plan

### TP-1

- **Titel** Reset-Link anfordern und versenden
- **Requirement** REQ-GP-1
- **Aktion** create
- **Szenarien** AK-1
- **Blockiert durch** 
- **Ticket** 

### TP-2

- **Titel** Passwort mit gültigem Token setzen
- **Requirement** REQ-GP-1
- **Aktion** create
- **Szenarien** AK-2
- **Blockiert durch** TP-1
- **Ticket** 

### TP-3

- **Titel** Abgelaufenen Link ablehnen
- **Requirement** REQ-GP-1
- **Aktion** create
- **Szenarien** AK-3
- **Blockiert durch** TP-1
- **Ticket** 
