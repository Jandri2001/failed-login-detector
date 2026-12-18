# Failed login detector

[![Tests](https://github.com/Jandri2001/failed-login-detector/actions/workflows/tests.yml/badge.svg)](https://github.com/Jandri2001/failed-login-detector/actions/workflows/tests.yml)

A small Python program that reads a login log and warns when one address fails too many times in a short time. That pattern can be a brute-force attack: someone trying many passwords until one works.

It is a learning project. It only reads a text file with invented data, and it doesn't connect to anything.

I chose what counts as suspicious. An AI assistant wrote the code and explained each step to me.

## Example

Part of the log (`accesos.txt`):

```
2026-12-17 20:01:03 FAIL admin 203.0.113.5
2026-12-17 20:01:04 FAIL admin 203.0.113.5
2026-12-17 20:01:05 FAIL root 203.0.113.5
2026-12-17 20:02:30 FAIL marc 198.51.100.20
2026-12-17 20:02:41 OK marc 198.51.100.20
```

The program's output, in Spanish:

```
AVISO: 203.0.113.5 ha llegado a 3 fallos en 1 minuto
```

It means "203.0.113.5 has reached 3 failures in 1 minute". Marc failed once and then got in, so there is no warning about that address.

## How it works

1. It reads the log line by line and keeps only the failed logins.
2. For each address, it remembers the failures from the last minute.
3. If there are 3 or more, it shows a warning, once per address.

The limit is low, so it warns early. The downside is that it can also warn about someone who mistypes a password three times. It can be changed at the top of `detector.py`.

## Run it

You need Python 3.7 or later and nothing else.

```
python detector.py
python -m unittest
```

The tests cover slow failures, midnight, several addresses and broken lines. GitHub runs them by itself on every change.

## What it doesn't do yet

- It reads its own simple format, not real server logs.
- It misses an attack that comes from many addresses at once.
- It misses slow attacks that stay below the limit.
