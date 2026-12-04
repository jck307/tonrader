#!/bin/python

import os
import sys
import runpy

sys.path.append("examples")
path = sys.argv[1]
path = path[len("examples/"):] if path.startswith("examples/") else path
path = path[:-len(".py")] if path.endswith(".py") else path
runpy.run_module(path)

