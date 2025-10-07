
from dataclasses import dataclass
from typing import Dict, Tuple, Optional, List
import json, re

@dataclass
class Transition:
    to_state: str
    write: str
    move: str

class TransitionFunction:
    def __init__(self):
        self.table: Dict[Tuple[str, str], Transition] = {}
    def add(self, from_state, read, to_state, write, move):
        self.table[(from_state, read)] = Transition(to_state, write, move)
    def get(self, state, read):
        return self.table.get((state, read))

class Tape:
    def __init__(self, blank='_'):
        self.blank = blank
        self.tape = {}
        self.head = 0
    def load(self, input_str):
        self.tape = {i: ch for i, ch in enumerate(input_str)}
        self.head = 0
    def read(self):
        return self.tape.get(self.head, self.blank)
    def write(self, ch):
        if ch == self.blank:
            self.tape.pop(self.head, None)
        else:
            self.tape[self.head] = ch
    def move_left(self):
        self.head -= 1
    def move_right(self):
        self.head += 1
    def compact_snapshot(self):
        if not self.tape:
            return ''
        mi, ma = min(self.tape.keys()), max(self.tape.keys())
        return ''.join(self.tape.get(i, self.blank) for i in range(mi, ma+1))

class TuringMachine:
    def __init__(self, config):
        self.states = set(config['states'])
        self.input_alphabet = set(config['inputAlphabet'])
        self.tape_alphabet = set(config['tapeAlphabet'])
        self.blank = config['blank']
        self.initial_state = config['initialState']
        self.accept_states = set(config['acceptStates'])
        self.reject_states = set(config.get('rejectStates', []))
        self.tf = TransitionFunction()
        for t in config['transitions']:
            self.tf.add(t['from'], t['read'], t['to'], t['write'], t['move'])
        self.tape = Tape(blank=self.blank)
        self.state = self.initial_state
        self.trace = []
    def reset(self, input_str):
        for ch in input_str:
            if ch not in self.input_alphabet:
                raise ValueError(f'Símbolo no válido: {ch}')
        import re
        if not re.fullmatch(r'0*1*', input_str):
            self.tape.load(input_str)
            self.state = next(iter(self.reject_states))
            self.trace = []
            self._record_trace(0)
            return
        self.tape.load(input_str)
        self.state = self.initial_state
        self.trace = []
        self._record_trace(0)
    def _record_trace(self, step):
        self.trace.append({
            'step': step, 'state': self.state, 'head': self.tape.head,
            'compact': self.tape.compact_snapshot()
        })
    def step(self):
        read_sym = self.tape.read()
        trans = self.tf.get(self.state, read_sym)
        if trans is None:
            if self.state in self.accept_states:
                return True, 'accept'
            if self.state in self.reject_states:
                return True, 'reject'
            return True, 'reject'
        self.tape.write(trans.write)
        self.tape.move_left() if trans.move == 'L' else self.tape.move_right()
        self.state = trans.to_state
        return False, None
    def run(self, max_steps=10000, record_every=1):
        step = 0
        if self.state in self.reject_states:
            self._record_trace(step)
            return ('reject', 0)
        while step < max_steps:
            halted, result = self.step()
            step += 1
            if step % record_every == 0:
                self._record_trace(step)
            if halted:
                self._record_trace(step)
                return (result, step)
        self._record_trace(step)
        return ('timeout', step)

def load_config(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)
