```markdown
# ssh failed login checker

my first python script while learning cybersecurity and basic scripting. it reads an ssh auth log (`auth_sample.log`), 
finds failed login attempts, pulls out the ip address, and prints a warning if any ip fails 5 or more times.

## what it does
- reads `auth_sample.log` line by line
- checks if a line has `"Failed"` at the expected spot
- grabs the ip after `"from"` (and handles lines where `"invalid user <name>"` shifts the word positions)
- counts failed attempts per ip and flags any ip with `>= 5` hits

## how to run
put `auth_sample.log` in the same folder and run:

```bash
python3 script.py

```

## limits / what's janky

* relies on fixed word positions (`lst[5]`, `lst[9]`, etc.), so different log formats will break it
* only checks for `"Failed"` lines and assumes `"from"` is always somewhere after index 9
* very basic first try, just getting used to file reading, loops, and dictionaries

```

```