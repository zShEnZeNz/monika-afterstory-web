# Let players use any nickname, including names in MAS's awkward and bad lists.
# Keep the checks for empty names and the player's current name in the original
# input flow; only disable the two content filters.
init 100 python:
    mas_awk_name_comp = re.compile(r"(?!)")
    mas_bad_name_comp = re.compile(r"(?!)")
