
# thodic
This package is home to 'operand', a general-purpose symbolic computation & rewrite engine.  The outer package is called 'thodic' (from 'methodic', in reference to the architechture of the rewrite engine in ᴛʀᴀɴꜱꜰᴏʀᴍ.py).  It grants access to the dependency modules 'abcd' (mathematical domains integrated into python’s typing system), and 'futilities' (mini-modules for utilities ∋ nested indexing [nestedindextensions], function- and class-object manipulation [miscellaneous_debris], function space permutations [functions], and syntax tricks).

This multipackage can be installed simply by copy-pasting the folder named 'thodic' into the desired input directory.  For cleaner installation, go to the terminal and execute:
```
cd /<parent directory>/thodic
pip install -e .
```
-OR-
```
cd /<parent directory>/thodic
python -m build --no-isolation
```
Support for installation via pip should be expected soon, but for now, this works well enough.  The parent directory can be the standard site-packages folder (or wherever else the local interpreter imports from), or it can be any arbitrary folder, which a given script can access using:
>>> import sys
>>> sys.path.append(f"{<parent directory>}")

Then importing whatever you need from the toolkit:
>>> from thodic.abcd import *
>>> from thodic.futilities.aliases import *
>>> from thodic.futilities import miscellaneous_debris as md, \
>>>                                                         nestindextensions as nst, \
>>>                                                         syntax_tricks as syx, \
>>>                                                         functions as fc
>>> from thodic.operand import *

Those are all the modules & submodules.  As a directory, they are structured like so:

f"{<parent directory>}/" + ...
"thodic/" + ...
| ★ "futilities/" + ...
|    |  → Various utility submodules.
|    |    • "aliases.py"
|    |      → Nonstandard builtin types as globals named after their .__name__ attributes.  So,
|    |        types.FunctionType is aliases.function, type(iter(tuple())) is aliases.tuple_iterator, etc..
|    |    • "functions.py"
|    |      → Collection of essential math/mathlike functions with a focus on mapping out the
|    |        combinations and permutations across the overal configuration space of functions.
|    |    • "miscellaneous_debris.py"
|    |      → A hodgepodge of various tools and utilities; mostly for development and backend.
|    |    • "nestedindextensions.py"
|    |      → Definitions for nested indexing protocol for irregular tree structures.  Enables 
|    |        expression tuple manipulation/node-access/traversal, and a secret ingredient of the 
|    |        rewrite engine.
|    |    • "syntax_tricks.py"
|    |      → Convenience types which misuse python operators and syntax in creative ways.  Defines
|    |        the infix type which emulates optimized custom operator definition.
| ★ "abcd/" + ...
|    |  → Domain system built upon python’s abstract base class and typing features.
|    |    • "_abcd_.py"
|    |      → Core definitions for ABCD (Abstract Base Class Domain) structures.
|    |    • "_numbers_abcd_.py"
|    |      → Alternative to the numbers module based on ABCDMeta instead of ABCMeta
|    |    • "_collections_abcd_.py"
|    |      → Alternative to the collections.abc module based on ABCDMeta instead of ABCMeta
|    |    • "_mathdomains_abcd_.py"
|    |      → Imports from the other 3 submodules and makes things more mathematical
|    |    • "sorting.py"
|    |      → Defines a modest system for sorting domains into an intuitive hierarchy
|    |    [† Everything imports directly from thodic.abcd; no need to access the submodules]
| ★ "operand/" + ...
|    |  → The primary module.  Optimized and flexible symbolic system for working with mathematical
|    |       expressions, formulas, equations, etc.  The expression construction is lightning fast, and the 
|    |       boilerplate is minimal and flexible, while still supporting the standard matematical paradigm.
|    |    • "ᴋᴇʀɴ.py"
|    |      → Minimal initializer for the module.  Exists mostly to enable “ from ᴋᴇʀɴ import
|    |        Unknown, Undefined ” for use in other projects.
|    |    • "ᴏᴘꜱ.py"
|    |      → Defines the ‘opjoint’ operator token type and initializes the suite of core operators.
|    |    • "ᴄᴏʀᴇ.py"
|    |      → Main engine for the module.  Defines the symbolic expression and operand types, 
|    |        ‘optupl’ and ‘opstr’.
|    |    • "ᴛʀᴀɴꜱꜰᴏʀᴍ.py"
|    |      → Defines the rewrite system, which uses a blend of builtin method object manipulation
|    |        and proprietary nested-indexing from futilities.nestindextensions for accurate and
|    |        swift copying and transforming of expression trees.  It was designed with customization
|    |        and optimization in mind, and it succeeds at both.
|    |    • "ᴛᴘʟ.py"
|    |      → Defines the nested tuple type that optupl inherits from.  Very minimal so it may be ported
|    |        to other projects which handle nested tree structures.
|    |    • "ᴅᴀᴛᴀ.py"
|    |      → Loads operator data from a .csv file to be used in ᴏᴘꜱ.py


Hereʼs a small use case to get started:
    >>> from thodic.operand import *
    >>> a, b, c, d = varlist = list(map(opstr, "abcd"))
    >>> w, x, y, z = varlist = list(map(opstr, "wxyz"))
    >>> expr = a + b / c
    >>> pattern = x / y
    >>> rewrite = y**-1 * x
    >>> matchrewriter(patternm, rewrite, expr)
    a + c**-1 * b
    >>> # Rewriters curry themselves as method objects when given incomplete args
    >>> rewriter_truediv = matchrewriter(pattern)
    >>> rewriter_truediv_to_mulinv = rewriter_truediv(rewrite)
    >>> rewriter_truediv_to_mulinv(a / (c - b))
    (c - b)**-1 * a

(Expect more soon)




Legal and community stuff:

Everything is free for academic use in proofs, theorems, abstract algebra etc. as long as I am credited directly.  No commercial use allowed without express permission and payment, since I am broke as hell and did a lot of development while literally sleeping on the streets.  That goes double for nested indexing and the rewtite architechture.  The abcd module is mostly modified python script, so you can do whatever you want with it (it isn’t as polished as everything else, but it is by far the most reliable domain system I’ve com up with, plus it cleanly passes for native ABCs with extra fearures in other code.  This is full of optimization tricks for python, which I will not begdrudge anyone for adopting here and there as long as it’s not blatant theft of the project’s character.

I am very open to collaboration, and would love to hear from anyone that makes use of this in general.  (Also, the documentation is severely lacking, so feel free to ask about implementation in the meantime).  Not to mention, I am a pure hobbyist, so please consider any corrections, clarifications, or criticisms as a form of charity.  And it should go without saying that I would be interested in any freelance gigs; especially python optimization, custom type structures for contexts needing flexibility, efficiency, & formal structure, under-the-hood stuff like in miscellaneous_debris.py, or whatever else you can glean from the project.  If what you’re working on is interesting enough, I might do it for free (or cheap enough).  Especially interested in evolution simulators; please share them whether you want to collaborate or not—like how people ask for pictures of dogs on social media.  Any of that on the table, you can reach me at "reputablepseudoscience@gmail.com"

Hope this project gets some mileage by real mathematicians; I’d love to see what you do with it.  And have fun!  It’s less crunchy inside than you’d think.


