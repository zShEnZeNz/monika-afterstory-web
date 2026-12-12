# MAS event validation still checks for Python 2's long type. Ren'Py Web runs
# Python 3, where int covers both Python 2 integer types.
init -1000 python in mas_ev_data_ver:
    long = int
