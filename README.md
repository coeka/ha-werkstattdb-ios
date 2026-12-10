# WerkstattDB – PWA

Mobile-first Progressive Web App für die HA WerkstattDB.

## Architektur

- Dieses Repository enthält die eigenständige PWA-Oberfläche.
- Die Daten bleiben ausschließlich im Home-Assistant-Backend `coeka/ha-werkstattdb`.
- Die PWA spricht die vorhandene REST-API unter `/api` an.
- Für den produktiven Einsatz wird der Inhalt dieses Repositories nach `werkstattdb/app/static/` im Backend-Repository übernommen. Dadurch laufen Oberfläche und API unter derselben Home-Assistant-Ingress-Adresse; es ist keine separate Anmeldung oder CORS-Freigabe erforderlich.

## Lokaler Test

Die Dateien benötigen einen Webserver (Service Worker funktionieren nicht zuverlässig über `file://`). Zum Beispiel:

```bash
python3 -m http.server 8000
```

Die API-Funktionen benötigen zusätzlich ein erreichbares WerkstattDB-Backend. Für lokale Entwicklung kann in `app.js` die API-Basis angepasst werden; produktiv bleibt sie relativ zur Ingress-Adresse.

## iPhone

In Safari öffnen → Teilen → Zum Home-Bildschirm. Die PWA benötigt für Datenzugriffe eine Verbindung zu Home Assistant. Die App-Shell kann offline geladen werden; Bestände werden nicht lokal zwischengespeichert.

## Aktueller Umfang

- Artikelübersicht und Suche
- Bestand pro Artikel anzeigen
- Bestandszugang und -entnahme mit Sicherheitsprüfung im Backend
- Lagerortpfade anzeigen
- Sprachsuche über die Web Speech API, sofern vom Browser unterstützt

Sprachbefehle, die Bestände verändern, werden erst nach expliziter Bestätigung ausgeführt.
