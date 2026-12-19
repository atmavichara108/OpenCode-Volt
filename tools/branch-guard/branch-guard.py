#!/usr/bin/env python3
"""branch-guard для волта — обёртка над единым источником.

Источник (один): /home/rudra/dotfiles/tools/branch-guard/branch-guard.py
Логика не дублируется: эта обёртка задаёт репозиторий волта и вызывает источник.
Замок: <волт>/.git/pp-branch.lock — его читает плагин tree-hygiene (чужой
`git switch` в этом дереве получает отказ); TTL 24 ч — мёртвая сессия не
запирает волт навсегда (заявка ЦУ 17.12 / addendum СБ).
"""
import os
import runpy
import sys

SRC = "/home/rudra/dotfiles/tools/branch-guard/branch-guard.py"

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))          # <волт>/tools/branch-guard
    vault = os.path.dirname(os.path.dirname(here))              # <волт>
    os.environ.setdefault("BRANCH_GUARD_REPO", vault)
    sys.argv = [SRC] + sys.argv[1:]
    runpy.run_path(SRC, run_name="__main__")
