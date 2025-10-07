## para ejecutar ==>

python cli.py --config tm_0n1n_strict.json [--input CADENA] [--show-trace]

# Ejecutar con cadena vacía ==>
python cli.py --config tm_0n1n_strict.json

# Ejecutar con cadena valida ==>
python cli.py --config tm_0n1n_strict.json --input 01

# Ejecutar con 0011 ==>
python cli.py --config tm_0n1n_strict.json --input 0011

# Ejecutar con una cadena incorrecta ==>
python cli.py --config tm_0n1n_strict.json --input 001

# Probar un caso mal formado (ceros después de unos) ==>
python cli.py --config tm_0n1n_strict.json --input 0101

# para mostrar el trazado paso a paso agregar ==>
--show-trace , al final del comando

# Ejemplo Simple ==>
python cli.py --config tm_0n1n

# Ejecutar las pruebas automáticas (pytest) ==>
python -m pytest -v tests

| Propósito                           | Comando                                                                |
| ----------------------------------- | ---------------------------------------------------------------------- |
| Ver resultado simple                | `python cli.py --config tm_0n1n_strict.json --input 0011`              |
| Ver pasos/traza completa            | `python cli.py --config tm_0n1n_strict.json --input 0011 --show-trace` |
| Ejecutar sin entrada (cadena vacía) | `python cli.py --config tm_0n1n_strict.json`                           |
| Verificar con casos incorrectos     | `python cli.py --config tm_0n1n_strict.json --input 0101`              |
| Ejecutar todas las pruebas          | `python -m pytest -v tests`                                                            |
| Usar desde código                   | Usa el bloque Python con `from turing import TuringMachine`            |

