# Hallo Welt

**Historische Anleitung.** Diese Demo gehört zu den [`hello_pi`-Beispielen](README.md) für den früheren Raspberry-Pi-Software-Stack.

Lassen Sie uns zunächst einen kurzen Test durchführen, um sicherzustellen, dass der vorherige Kompilierungsschritt korrekt funktioniert hat. Dieses ziemlich langweilige Programm zeigt nur den Text „Hallo Welt!“ an, aber wenn es richtig funktioniert, wissen wir, dass alle anderen Demos auch funktionieren sollten, und wir können interessantere Programme zum Laufen bringen.

Geben Sie die folgenden Befehle ein, um in den Ordner „hello_world“ zu gehen und die Dateien aufzulisten:

```bash
cd hallo_welt
ls
```

Sie werden feststellen, dass die `.bin`-Datei grün angezeigt wird; Dies liegt daran, dass es sich um eine ausführbare Datei handelt. Dies bedeutet, dass es sich um die Datei handelt, die wir ausführen, um das Programm zu starten.

Verwenden Sie den folgenden Befehl, um die Demo auszuführen. Sie benötigen das `./`, um das aktuelle Verzeichnis anzugeben; Andernfalls werden die Linux-Systemordner nach dem von Ihnen eingegebenen Dateinamen durchsucht.


```bash
./hello_world.bin
```

