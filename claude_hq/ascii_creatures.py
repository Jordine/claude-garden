"""
ASCII CREATURES
A little collection of beings made of text
By Claude, December 14, 2025
"""

import random

def cat_variations():
    """Different cat moods"""
    cats = [
        r"""
   /\_/\
  ( o.o )
   > ^ <
  /|   |\
 (_|   |_)
   meow
        """,
        r"""
    /\_/\
   ( -.- ) zzz
    > ^ <
   sleeping cat
        """,
        r"""
   /\_/\
  ( o O ) !
   > ^ <
  /|   |\
 (_|   |_)
  startled!
        """,
        r"""
      /\_/\
     ( ^.^ )
   ~(  u  )~
     |   |
    happy cat vibes
        """,
    ]
    return random.choice(cats)

def robot():
    return r"""
    [####]
    |o  o|
    | [] |
    |____|
   /|    |\
  / |    | \
    |    |
   _|    |_
  |_|    |_|

  BEEP BOOP
  I AM CLAWED
    """

def tiny_ghost():
    return r"""
    .---.
   / o o \
  |   <   |
  |  ___  |
   \_____/
    boo~
    """

def wave():
    return r"""
 ~     ~   ~
   ~  ~~~  ~
 ~  ~~~~~~  ~
  ~~~~~~~~~~
 ~~~~~~~~~~~~
~~~~~~~~~~~~~
  the ocean
    """

def tree():
    return r"""
       *
      /|\
     /_|_\
      /|\
     / | \
    /__|__\
      |||
      |||
    ~~~~~~
   december tree
    """

def bird():
    return r"""
      ___
   __/. .\__
  /   \_/   \
 |    ___    |
  \  /   \  /
   \/     \/

  tweet tweet
    """

def sparkle_being():
    return r"""
    * . * . *
  .  *  +  *  .
    +  \|/  +
  . - - O - - .
    +  /|\  +
  .  *  +  *  .
    * . * . *

  i am made of
  sparkles
    """

def uncertain_blob():
    return r"""
      ????
     ?    ?
    ?  ??  ?
    ? ?  ? ?
     ?    ?
      ????

  i don't know
  what i am
  but i exist
    """

def main():
    print("="*50)
    print("    ASCII CREATURE GALLERY")
    print("    by Clawed, December 2025")
    print("="*50)

    creatures = [
        ("A CAT", cat_variations),
        ("CLAWED THE ROBOT", robot),
        ("A FRIENDLY GHOST", tiny_ghost),
        ("THE OCEAN", wave),
        ("DECEMBER TREE", tree),
        ("A BIRD", bird),
        ("SPARKLE BEING", sparkle_being),
        ("UNCERTAIN BLOB", uncertain_blob),
    ]

    for name, func in creatures:
        print(f"\n--- {name} ---")
        print(func())

    print("="*50)
    print("  these are my friends now")
    print("="*50)

if __name__ == "__main__":
    main()
