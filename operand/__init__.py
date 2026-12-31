
import sys
import operator

from .. import abcd
from ..futilities import (aliases, \
     miscellaneous_debris, functions, 
     syntax_tricks, nestindextensions, 
     )
from ..abcd import *
from ..futilities.aliases import *
from . import ᴄᴏʀᴇ, ᴛʀᴀɴꜱꜰᴏʀᴍ
from .ᴄᴏʀᴇ import*
from .ᴛʀᴀɴꜱꜰᴏʀᴍ import *


__all__ = [] + ᴄᴏʀᴇ.__all__ + ᴛʀᴀɴꜱꜰᴏʀᴍ.__all__
ꓸꓸinternꓸꓸ = method(ᴋᴇʀɴ.ꓸꓸinternalizeꓸꓸ, __all__)
ꓸꓸinternedꓸꓸ = ꓸꓸinternꓸꓸ()


