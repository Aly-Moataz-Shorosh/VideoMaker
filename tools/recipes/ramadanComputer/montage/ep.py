"""Which episode the tools work on: RAM_EP=2 in front of any command (default = the episode being made now). E = its folder, TMP = the working drive."""
import os
EP = 'ep' + os.environ.get('RAM_EP', '2')
V = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')).replace('\\', '/')
P = V + '/projects/2026-12-07 youtube ramadanComputer'
E = P + '/input/' + EP
TMP = os.environ.get('RAM_TMP', 'G:/Temp/ram')
