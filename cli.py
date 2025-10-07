
import argparse
from turing import TuringMachine, load_config

def main():
    p = argparse.ArgumentParser(description='CLI Máquina de Turing (0^n1^n estricta)')
    p.add_argument('--config', required=True, help='Ruta del archivo JSON')
    p.add_argument('--input', default='', help='Cadena de entrada')
    p.add_argument('--show-trace', action='store_true')
    args = p.parse_args()
    cfg = load_config(args.config)
    tm = TuringMachine(cfg)
    tm.reset(args.input)
    result, steps = tm.run()
    print(f'Entrada: "{args.input}"  Resultado: {result}  Pasos: {steps}')
    if args.show_trace:
        for t in tm.trace:
            print(t)

if __name__ == '__main__':
    main()
