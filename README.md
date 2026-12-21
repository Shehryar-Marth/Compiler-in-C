# ForgeC – Compiler in C

Ein experimenteller Compiler für eine kleine Sprache mit Ganzzahlausdrücken und print-Anweisungen.

## Start (Linux, macOS oder WSL)

```bash
cc -std=c11 -Wall -Wextra FORGEC.c -o forgec
./forgec example.fc demo
./demo
```

Beispiel: `print 2 + 3 * 4;` ergibt `14`.

## Aufbau

Quelltext → rekursiver Parser → abstrakter Syntaxbaum (AST) → semantische Prüfung → C-Code → nativer Compiler.

Unterstützt werden Klammern, Vorzeichen und die Operatoren +, -, *, / und %. Ganzzahlüberläufe und Division durch null werden geprüft. Mit `--emit-c` kann der generierte C-Code ausgegeben werden.

## Tests

`python3 test_forgec.py`

## Grenzen

Keine Variablen, Schleifen oder Funktionen. Benötigt eine POSIX-Umgebung und GCC oder Clang.
