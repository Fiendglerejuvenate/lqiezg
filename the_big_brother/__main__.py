#! /usr/bin/env python3
# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh

"""
Sherlock: Find Usernames Across Social Networks Module

This module contains the main logic to search for usernames at social
networks.
"""

import sys


if __name__ == "__main__":
    # Check if the user is using the correct version of Python
    python_version = sys.version.split()[0]

    if sys.version_info < (3, 9):
        print(f"The Big Brother requires Python 3.9+\nYou are using Python {python_version}, which is not supported by The Big Brother.")
        sys.exit(1)

    from the_big_brother import scanner
    scanner.main()
