```markdown
# mixed log ip checker

basic python script i wrote while getting into cybersecurity and scripting. 
it reads a log file with mixed lines (ssh failures, 401/403 web hits, firewall denies) and prints any 
ip that shows up 3 or more times.

## what it does
- loops through a log file line by line
- checks a few simple cases (`401`/`403`, `Failed`, `status=401`, `failure;`, `DENY`) to grab the ip
- strips `:port` if an ip has one
- counts how many times each ip shows up and flags ones with `>= 3` hits

## how to run
put a log file named `mixed_security.log` in the same folder and run:

```bash
python3 script.py

```

## limits / what's janky

* it uses hardcoded word positions (`line[-8]`, `line[-5]`, etc.), so if a log line's spacing or format changes even a bit, it can grab the wrong thing or break
* it only counts total hits per ip right now, not what kind of event each one was
* still learning, so this is super basic and mostly just `if`/`elif` checks

```

```