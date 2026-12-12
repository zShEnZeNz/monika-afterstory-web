# Python 3 compatibility for Ren'Py 8 and the web build.
#
# The event data checker in event-handler.rpy still lists Python 2's long
# type. Python 3 has no long, so the check raised NameError and stopped the
# event handler. int covers both Python 2 integer types.

init -1000 python in mas_ev_data_ver:
    long = int
