
import sys
import operator

from ..abcd import *
from ..futilities.aliases import *
from ..futilities.miscellaneous_debris import DefaultObject
from ..futilities.syntax_tricks import infix
from ..futilities.nestindextensions import nested_iterable, tuplify
from .ᴋᴇʀɴ import (
    ꓸꓸinternalizeꓸꓸ, 
    lru_cacheᐩᐩ, attrgetterᐩᐩ as attrgetter, 
    memmethod, 
    Unknown, Undefined, isunfinite, 
    )
from .ᴄᴏʀᴇ import (
    ꓽtupleꓸ__new__, 
    optupl, opstr, opjoint, 
    match, 
    )

__all__ = []
ꓸꓸinternꓸꓸ = method(ꓸꓸinternalizeꓸꓸ, __all__)
ꓸꓸinternedꓸꓸ = ꓸꓸinternꓸꓸ()


@ꓸꓸinternedꓸꓸ
def _cmp_get_indexes_where(cmp_method: Ⲉƒx[[object], PredicateTypage], pattern: optupl, expression: optupl):
    '''
    Returns the indices where ʻexpressionʼ contains ʻpatternʼ according to ʻcmp_methodʼ, which should be a comparison-getter of the form ℊ(p):→ƒᴘ, where ƒᴘ(q):→ƒ(p,q), and ƒ is a boolean relation.  When bound to a cmp_method, the function takes on the form Ƒ(pattern, expression):→indices, where (all([cmp_method(expression[idx])(pattern) for idx in indices]) == True).
    ____________________
    Predefined globals:
    |    cmp_get_matchindexes := memmethod(_cmp_get_indexes_where, attrgetter("match"))
    |    cmp_get_eqindexes := memmethod(_cmp_get_indexes_where, method(memmethod, operator.__eq__))
    ____________________
    '''
    if (not isinstance(pattern, optupl)):
        pattern = ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻˮ, pattern,))
    pattern_cmp = cmp_method(pattern)
    try:  return list(expression._indexes(pattern_cmp))#, maxdepth=(pattern.depth + 1)))
    except AttributeError:  pass
#    except AttributeError:  return [None] if pattern_cmp(expression) else []
    return [None] if pattern_cmp(expression) else []

ʻʻˮ = opjoint[""]
ʻʻᐩˮ = opjoint[" + "]
ʻʻᐩˣˮ = opjoint["+"]
ʻʻꘌꘌˮ = opjoint["=="]
ꓽtupleꓸ__new__ǁoptuplǁ = memmethod(ꓽtupleꓸ__new__, optupl)
ꓸꓸinternꓸꓸ("ꓽtupleꓸ__new__ǁoptuplǁ", 'ʻʻˮ', 'ʻʻᐩˮ', 'ʻʻꘌꘌˮ')

@ꓸꓸinternedꓸꓸ
@lru_cacheᐩᐩ
def _cmp_get_rewrite_indices(pattern: optupl, rewrite: optupl):
    "Retrieves the indices for which ‘rewrite’ can be constructed from the concatenation of ‘pattern’+‘rewrite’.  This will be mapped onto similarly-shaped concatenations of the rewrite with matched subterms in the matched expression."'''
    '''
    if nontuple := (not isinstance(rewrite, tuple)):
        rewrite = ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻᐩˣˮ, rewrite))
    source = ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻᐩˮ, pattern, rewrite))
    patt2rerite_indices = tuplify(rewrite, iterable_types=tuple, \
                            tuplify_as=list, item_wrapper=source.index)
    if nontuple:
        patt2rerite_indices = (patt2rerite_indices, 1)
    return rewrite, patt2rerite_indices

cmp_get_matchindexes = memmethod(_cmp_get_indexes_where, \
                                                    attrgetter("match"))
cmp_get_eqindexes = memmethod(_cmp_get_indexes_where, \
                                                    method(memmethod, operator.__eq__))

ꓸꓸinternꓸꓸ("cmp_get_matchindexes", "cmp_get_eqindexes")


@ꓸꓸinternedꓸꓸ
def matchrewriter(pattern: optupl, rewrite: optupl=None, expression: optupl=None, /):
    if (rewrite is None):  return memmethod(matchrewriter, pattern)
    if (expression is None):  return memmethod(matchrewriter, pattern, rewrite)
    match_indexes = cmp_get_matchindexes(pattern, expression) or [None]
    wrerite, wrindices = _cmp_get_rewrite_indices(pattern, rewrite)
    _expr = expr = expression
    for item in expr[match_indexes]:
        expr = expr.replace(item, ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻᐩˮ, item, wrerite))[wrindices])
    #print("vars()", *vars().items(), sep="\n    ")
    return expr

@ꓸꓸinternedꓸꓸ
def eq_rewriter(pattern: optupl, rewrite: optupl=None, expression: optupl=None, /):
    if (rewrite is None):  return memmethod(eq_rewriter, pattern)
    if (expression is None):  return memmethod(eq_rewriter, pattern, rewrite)
    match_indexes = cmp_get_eqindexes(pattern, expression) or [None]
    wrerite, wrindices = _cmp_get_rewrite_indices(pattern, rewrite)
    expr = expression
    for item in expr[match_indexes]:
        expr = expr.replace(item, ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻᐩˮ, item, wrerite))[wrindices])
    return expr


@ꓸꓸinternedꓸꓸ
def apply_rewrites_matchrewrite(canonref: dict, expression: optupl=None):
    if (expression is None):  return method(apply_rewrites_matchrewrite, mappingproxy(canonref))
    expr = expression
    for pattern, rewrite in canonref.items():
        if match_indexes := cmp_get_matchindexes(pattern, expression):
            wrerite, wrindices = _cmp_get_rewrite_indices(pattern, rewrite)
            for item in expr[match_indexes]:
                expr = expr.replace(item, ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻᐩˮ, item, wrerite))[wrindices])
    return expr

@ꓸꓸinternedꓸꓸ
def apply_rewrites_replacements(canonref: dict, expression: optupl=None):
    if (expression is None):  return method(apply_rewrites_replacements, mappingproxy(canonref))
    expr = expression
    for pattern, rewrite in canonref.items():
        if match_indexes := cmp_get_eqindexes(pattern, expression):
            wrerite, wrindices = _cmp_get_rewrite_indices(pattern, rewrite)
            for item in expr[match_indexes]:
                expr = expr.replace(item, ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻᐩˮ, item, wrerite))[wrindices])
    return expr


def apply_rewrites_replacements(canonref: dict, expression: optupl=None):
    if (type(canonref) is not tuple):
        canonref = tuple(canonref.items())
    if (expression is None):  return method(apply_rewrites_replacements, (canonref))
    expr = expression
    for pattern, rewrite in canonref: #.items():
        if match_indexes := cmp_get_eqindexes(pattern, expression):
            wrerite, wrindices = _cmp_get_rewrite_indices(pattern, rewrite) 
            for item in expr[match_indexes]:
                expr = expr.replace(item, ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻᐩˮ, item, wrerite))[wrindices])
    return expr



match.__globals__["apply_rewrites_replacements"] = apply_rewrites_replacements


"""
@lru_cacheᐩᐩ
def _cmp_transform(cmp_method: Ⲉƒx[[object], PredicateTypage], pattern: optupl, rewrite: optupl, expression: optupl):
    "Returns a new expression with all subterms matching ‘pattern’ (according to ʻcmp_methodʼ(pattern)(subterm)) transformed to match ‘rewriteʼ."'''
        >>> pattern = (a/b)
        >>> rewrite = (a*b**-1)
        >>> expression = (a/b - 3/c)
        >>> _cmp_transform(attrgetter("match"), pattern, rewrite, expression)
        (a*b**-1) - (3*c**-1)
        >>> _cmp_transform(method(memmethod, operator.__eq__), pattern, rewrite, expression)
        (a*b**-1) - (3/c)
    ____________________
    Predefined globals:
    |    cmp_matchtransform := memmethod(_cmp_transform, attrgetter("match"))
    |    cmp_eqtransform := memmethod(_cmp_transform, method(memmethod, operator.__eq__))
    ____________________
    '''
    expr = expression
    patt2rerite_indices = DefaultObject
    '''
    if (not isinstance(pattern, optupl)):
        pattern = ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻˮ, pattern,))
    pattern_cmp = cmp_method(pattern)
    try:
        match_indexes = list(expr._indexes(pattern_cmp))#, maxdepth=(pattern.depth + 1)))
    except AttributeError:
        if (not pattern_cmp(expr)):  return expr
        match_indexes = [None]
    '''
    match_indexes = _cmp_get_indexes_where(cmp_method, pattern, expr)
    if match_indexes:
        if (patt2rerite_indices is DefaultObject):
            rewrite, patt2rerite_indices = _cmp_get_rewrite_indices(pattern, rewrite)
        _expr = expr
        for item in expr[match_indexes]:
            source = ꓽtupleꓸ__new__ǁoptuplǁ((ʻʻᐩˮ, item, rewrite))
            repl = source[patt2rerite_indices]
            _expr = _expr.replace(item, repl)
        if (_expr != expr):
            expr = _expr
    return expr

cmp_matchtransform = memmethod(_cmp_transform, attrgetter("match"))
cmp_eqtransform = memmethod(_cmp_transform, method(memmethod, operator.__eq__))

def _rewriter(transformfunc: Ⲉƒx, pattern: optupl=None, rewrite: optupl=None, /):
    '''
    Binds ʻtransformfuncʼ (cmp_matchtransform, cmp_eqtransform, or other method(_cmp_transform, <cmp-func>)) to a ʻpatternʼ and a ʻrewriteʼ expression.  If called with incomplete args, the output is a partially-bound memmethod.  Fully-bound, returns a callable that can be applied to an expression object for rewrite or replace transformations:
        >>> matchrewriter = _rewriter(cmp_matchtransform)
        >>> rewriter = matchrewriter(X/Y, rewrite=X*Y**-1)
        >>> rewriter((a/2 - 3/b))
        (a*0.5 - 3*b**-1)
    ____________________
    Predefined globals:
    |    matchrewriter := memmethod(_rewriter, cmp_matchtransform)
    |    eq_rewriter := memmethod(_rewriter, cmp_eqtransform)
    ____________________
    '''
    if (pattern is None):  return memmethod(_rewriter, transformfunc)
    if (rewrite is None):  return memmethod(_rewriter, transformfunc, pattern)
    return memmethod(transformfunc, pattern, rewrite)

matchrewriter = memmethod(_rewriter, cmp_matchtransform)
eq_rewriter = memmethod(_rewriter, cmp_eqtransform)
"""

from .ᴏᴘꜱ import ǃǃ, ɴᴏᴛ, ᴏʀ, ᴀɴᴅ, ɪꜱ, ɪꜱ᯳ɴᴏᴛ, ꘌꘌ, ǃꘌ
from itertools import product

ꓽW, ꓽX, ꓽY, ꓽZ = ꓽwꓽxꓽyꓽzꓽ= [opstr('ꓽ'+ch, domain=ⲈOʙ) for ch in "WXYZ"]

_W, _X, _Y, _Z = ꓽwꓽxꓽyꓽzꓽ #[x[ⲈLᴛ] for x in ꓽwꓽxꓽyꓽzꓽ]
_ꓽʟⵁ = ꓽʟⵁ = opstr("ꓽʟⵁ", ⲈOᴠ, ⲈLᴛ)
_ꓽʟƲ = ꓽʟƲ = opstr("ꓽʟƲ", ⲈOʙ, ⲈLᴛ)

propertiesref_lattice_ops = {
    ~(~_X): (_X), 
    (~_ꓽʟⵁ): (_ꓽʟƲ),             (~_ꓽʟƲ): (_ꓽʟⵁ), 
    
    (_X | _X): (_X), 
    (_X | _ꓽʟⵁ): (_X),         (_ꓽʟⵁ | _X): (_X), 
    (_X | _ꓽʟƲ): (_ꓽʟƲ),         (_ꓽʟƲ | _X): (_ꓽʟƲ), 
    (_X | ~_X): (_ꓽʟƲ),         (~_X | _X): (_ꓽʟƲ), 
    
    (_X & _X): (_X), 
    (_X & _ꓽʟⵁ): (_ꓽʟⵁ),         (_ꓽʟⵁ & _X): (_ꓽʟⵁ), 
    (_X & _ꓽʟƲ): (_X),             (_ꓽʟƲ & _X): (_X),
    (_X & ~_X): (_ꓽʟⵁ),         (~_X & _X): (_ꓽʟⵁ), 
    
    (~_X | ~_Y): ~(_X & _Y), 
    (~_X & ~_Y): ~(_X | _Y), 
    
    (_X ^ _X): (_ꓽʟⵁ), 
    (_X ^ _ꓽʟⵁ): (_X),         (_ꓽʟⵁ ^ _X): (_X), 
    (_X ^ _ꓽʟƲ): (~_X),         (_ꓽʟƲ ^ _X): (~_X),  
}

cmp_ops = (opjoint["<"], opjoint["<="], opjoint[">"], opjoint[">="], opjoint["!="], opjoint["=="])


_W, _X, _Y, _Z = ꓽwꓽxꓽyꓽzꓽ #[x[Ⲉǃǃ] for x in ꓽwꓽxꓽyꓽzꓽ]
_ꓽF = opstr(False, domain=Ⲉǃǃ)
_ꓽT = opstr(True, domain=Ⲉǃǃ)

ʻǃǃʼ = ǃǃ
ʻǃʼ = ɴᴏᴛ

propertiesref_bool_ops = {
    ʻǃǃʼ|(ʻǃǃʼ|(_X)): ʻǃǃʼ|(_X), 
    ʻǃʼ|(ʻǃʼ|(_X)): ʻǃǃʼ|(_X), 
    ʻǃʼ|(ʻǃǃʼ|(_X)): ʻǃʼ|(_X),     ʻǃǃʼ|(ʻǃʼ|(_X)): ʻǃʼ|(_X), 
    ʻǃǃʼ|(_ꓽF): (_ꓽF),             ʻǃǃʼ|(_ꓽT): (_ꓽT),     ʻǃʼ|(_ꓽF): (_ꓽT),             ʻǃʼ|(_ꓽT): (_ꓽF), 
    
    (_X|ᴏʀ|_X): (_X),         (_X|ᴏʀ|_ꓽF): (_X),         (_ꓽF|ᴏʀ|_X): (_X), 
    (_X|ᴏʀ|_ꓽT): (_ꓽT),         (_ꓽT|ᴏʀ|_X): (_ꓽT),         (_X|ᴏʀ|ʻǃʼ|(_X)): (_ꓽT),         (ʻǃʼ|(_X)|ᴏʀ|_X): (_ꓽT), 
    
    (_X|ᴀɴᴅ|_X): (_X),         (_X|ᴀɴᴅ|_ꓽT): (_X),         (_ꓽT|ᴀɴᴅ|_X): (_X), 
    (_X|ᴀɴᴅ|_ꓽF): (_ꓽF),         (_ꓽF|ᴀɴᴅ|_X): (_ꓽF),     (_X|ᴀɴᴅ|ʻǃʼ|(_X)): (_ꓽF),         (ʻǃʼ|(_X)|ᴀɴᴅ|_X): (_ꓽF), 
    
    #_if_else_(_ꓽF, _X, _Y): (_Y),     _if_else_(_ꓽT, _X, _Y): (_X),     
#    _if_else_(_X, _Y, _Y): (_Y),     
    
    (_X|ꘌꘌ|_X): (_ꓽT),         (_X|ǃꘌ|_X): (_ꓽF), 
    
    (_X |ɪꜱ| _X): (_ꓽT),        (_X |ɪꜱ᯳ɴᴏᴛ| ɴᴏᴛ|(_X)): (_ꓽT),        (ɴᴏᴛ|(_X) |ɪꜱ᯳ɴᴏᴛ| _X): (_ꓽT),    
    
#    ~(~(_X)): (_X), 
#    ‘’
#    (_X | _X): (_X),         (_X | _ꓽF): (_X),         (_ꓽF | _X): (_X), 
#    (_X | _ꓽT): (_ꓽT),         (_ꓽT | _X): (_ꓽT),         (_X | ʻǃʼ|(_X)): (_ꓽT),         (ʻǃʼ|(_X) | _X): (_ꓽT), 
#    
#    (_X & _X): (_X),         (_X & _ꓽT): (_X),         (_ꓽT & _X): (_X),        
#    (_X & _ꓽF): (_ꓽF),         (_ꓽF & _X): (_ꓽF),         (_X & ʻǃʼ|(_X)): (_ꓽF),         (ʻǃʼ|(_X) & _X): (_ꓽF), 
#    
    (_X ^ _X): (_ꓽF), 
    (_X ^ _ꓽF): (_X),         (_ꓽF ^ _X): (_X),         (_X ^ _ꓽT): ʻǃʼ|(_X),         (_ꓽT ^ _X): ʻǃʼ|(_X),  
} | {opjoint[ꘌA](_X, opjoint[ꘌB](_Y, _Z)): \
        (opjoint[ꘌA](_X, _Y) |ᴀɴᴅ| opjoint[ꘌB](_Y <= _Z)) \
        for ꘌA, ꘌB in product(cmp_ops, repeat=2)}


simplify_lattice_ops = apply_rewrites_matchrewrite(propertiesref_lattice_ops)
simplify_bool_ops = apply_rewrites_matchrewrite(propertiesref_bool_ops)

ꓸꓸinternꓸꓸ('propertiesref_lattice_ops', 'propertiesref_bool_ops', 
                'simplify_lattice_ops', 'simplify_bool_ops')
