#!/bin/python

import os
import sys
import runpy

os.chdir("examples")
sys.path.append("..")
runpy.run_path(sys.argv[1].lstrip("examples/").rstrip(".py") + ".py")

