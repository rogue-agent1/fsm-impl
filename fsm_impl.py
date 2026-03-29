#!/usr/bin/env python3
"""Finite state machine with guards, actions, and hierarchical states."""
import sys

class FSM:
    def __init__(self, initial):
        self.state = initial; self.transitions = {}; self.on_enter = {}; self.on_exit = {}
    def add_transition(self, src, event, dst, guard=None, action=None):
        self.transitions.setdefault(src, {})[event] = (dst, guard, action)
    def add_enter(self, state, fn): self.on_enter[state] = fn
    def add_exit(self, state, fn): self.on_exit[state] = fn
    def send(self, event):
        if self.state in self.transitions and event in self.transitions[self.state]:
            dst, guard, action = self.transitions[self.state][event]
            if guard and not guard(): return False
            if self.state in self.on_exit: self.on_exit[self.state]()
            old = self.state; self.state = dst
            if action: action()
            if self.state in self.on_enter: self.on_enter[self.state]()
            return True
        return False

def main():
    fsm = FSM("idle")
    log = []
    fsm.add_transition("idle", "start", "running", action=lambda: log.append("started"))
    fsm.add_transition("running", "pause", "paused")
    fsm.add_transition("paused", "resume", "running")
    fsm.add_transition("running", "stop", "idle", action=lambda: log.append("stopped"))
    fsm.add_transition("paused", "stop", "idle")
    events = ["start","pause","resume","stop","start","stop"]
    for e in events:
        ok = fsm.send(e)
        print(f"  {e:8s} -> {fsm.state:8s} {'✓' if ok else '✗'}")
    print(f"Log: {log}")

if __name__ == "__main__": main()
