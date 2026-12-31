
import sys
import builtins, operator, math, cmath, statistics
import functools, itertools, more_itertools
import keyword as kw
from _typing import _idfunc
from .aliases import function, builtin_function_or_method
from .miscellaneous_debris import copy_function, rename_function
from ..abcd import (
    method as _method, 
    DomainType, 
    ⲈOʙ, ⲈOᴠ, ⲈXx, Ⲉƒx, 
    ⲈUɴ, ⲈCɴ, ⲈRɴ, ⲈQɴ, ⲈZɴ, ⲈNɴ, 
    ⲈLᴛ, Ⲉǃǃ, 
    ⲈCᴛ, ⲈSᴘ, 
    ⲈIᴛ, ⲈSવ, ⲈCʜ, ⲈVᴄ, 
    ⲈMᴘ, Hashable, Auto, 
    get_domain, get_ursets, 
    g_modulefuncfuncs, 
    )


__doc__ = "Implements a suite of elementary and common functions with robust metadata.  There are a couple of layers to this module.  The outermost is all function instances (types.FunctionType), which exists to be a standardized, accessible, and data-rich supplement to some of python’s builtin modules.  This is the next layer, where core functions from operator, builtins, math, cmath, etc. are consolidated under the same structure.  Along with other metadata, the type annotations here are all made using abstract domains inherited from the abcd module.  This is a custom hybrid system based on python’s native static typing, but with a more mathematical bend.  It just fills in some gaps, like adding a Natural subclass of Integral (modified from numbers; see abcd), as well as a Lattice type and subset Bool distinct from python int, among others."


__all__ = []


"  //  ____  //  DOMAIN OBJECTS  \\  ____  \\  "
ⲉꭥ = ⲈOʙ
ⲉᵿ = ⲈOᴠ
ⲉχꭙ = ⲈXx
ⲉƒ = Ⲉƒx
ⲉᴜₙ = ⲈUɴ
ⲉᴄₙ = ⲈCɴ
ⲉʀₙ = ⲈRɴ
ⲉવₙ = ⲈQɴ
ⲉᴢₙ = ⲈZɴ
ⲉɴₙ = ⲈNɴ
ⲉᴌ = ⲈLᴛ
ⲉǃǃ = Ⲉǃǃ
ⲉꓽⳟ = ⲈCᴛ
ⲉꓽø = ⲈSᴘ
ⲉꓽɪ = ⲈIᴛ
ⲉꓽꜱ = ⲈSવ
ⲉꓽα = ⲈCʜ
ⲉꓽᴠ = ⲈVᴄ

ⲉꓽᴍ = ⲈMᴘ
ⲉʜᴋ = Hashable
ᴠᴏɪᴅ = None
ⲉⲷⰵ = Auto

#['__name__', '__doc__', '__package__', '__loader__', '__spec__', '__file__', '__cached__', '__builtins__', 'sys', 'builtins', 'operator', 'math', 'cmath', 'functools', 'itertools', 'more_itertools', 'function', '_method', 'ⲈOʙ', 'ⲈOᴠ', 'ⲈXx', 'Ⲉƒx', 'ⲈUɴ', 'ⲈCɴ', 'ⲈRɴ', 'ⲈQɴ', 'ⲈZɴ', 'ⲈNɴ', 'ⲈLᴛ', 'Ⲉǃǃ', 'ⲈCᴛ', 'ⲈSᴘ', 'ⲈIᴛ', 'ⲈSવ', 'ⲈCʜ', 'ⲈVᴄ', 'ⲈMᴘ', 'Hashable', 'Auto', 'get_domain', 'g_modulefuncfuncs', '__all__', 'ⲉꭥ', 'ⲉᵿ', 'ⲉχꭙ', 'ⲉƒ', 'ⲉᴜn', 'ⲉᴄn', 'ⲉʀn', 'ⲉવn', 'ⲉᴢn', 'ⲉɴn', 'ⲉᴌ', 'ⲉǃǃ', 'ⲉꓽⳟ', 'ⲉꓽø', 'ⲉꓽɪ', 'ⲉꓽꜱ', 'ⲉꓽα', 'ⲉꓽᴠ', 'ⲉꓽᴍ', 'ⲉʜᴋ', 'ᴠᴏɪᴅ', 'ⲉⲷⰵ']
#print(list(globals()))
#exit()



_round, _abs, _len, _iter = builtins.round, builtins.abs, builtins.len, builtins.iter
_getattr, _delattr, _setattr = builtins.getattr, builtins.delattr, builtins.setattr
_divmod = builtins.divmod
_bool = builtins.bool
_int, _float, _complex = builtins.int, builtins.float, builtins.complex
_attrgetter = operator.attrgetter

_reduce = functools.reduce

_filter = builtins.filter
_filterfalse = itertools.filterfalse
_chain = itertools.chain
_chain_from_iterable = _chain.from_iterable
_islice = itertools.islice

_ilen = more_itertools.ilen
_unique_everseen = more_itertools.unique_everseen
_unique_to_each =  more_itertools.unique_to_each

_floor, _ceil, _trunc = math.floor, math.ceil, math.trunc
_phase = cmath.phase
_ln, _exp, _log2, _exp2, _log = cmath.log, cmath.exp, math.log2, math.exp2, cmath.log
_sum, _prod = builtins.sum, math.prod
_min, _max = builtins.min, builtins.max


_1j = 1j
_pi = math.pi
_tau = math.tau
_e = math.e
_nan = math.nan
_inf = math.inf



def funcdef(func: function=None, *, nin: int|float=None, name: str=None, opsym: str="ƒ()", \
argdomains: tuple[type]=None, codomain: type=None, varnames: tuple[str]=None, \
fallback: builtin_function_or_method=None, \
reverse: function|str=NotImplemented, 
family: str="generic", 
**kwargs):
    """
    Registers a function with metadata, either passed via the decorator, or 
    consolidated internally.  If data is passed that does not match the input, 
    the decorator will try to alter the function as much as possible so that it 
    does.
    
       nin :    (int | float('inf'))
           The number of input parameters, either a small integer (<≈16) or inf.
       name :    str
           Optional parameter to rename the function from the decorator.  Defaults to 
           getattr(func, '__name__') or str(func) otherwise.
       opsym :    str
           The syntactic operator the function or opertion is based on.  Defaults to 'ƒ()' for 
           generic function call.  An 'ƒ' in the symbol signifies being derived from more 
           elementary ops, otherwise, the function will be registered as the canonical carrier 
           for that symbol.  Alternatively, double backslash, '\\', can signal this as being a 
           compound op (as in '*\\2' for double_), and the slashes will be removed.
       argdomains :    tuple[DomainType]
           The expected domains of the input parameters, in-order.  Unless infinite, 
           'nin' should equal both len(argdomains) and len(varnames) [as well as the code 
           object’s .co_argcount].  Defaults to the type annotations if not specified.
       codomain :    DomainType
           The domain of the output; will be identical to func.__annotations__['return'], 
           (e.g. the one placed after '->' in the function definition).  Commonly set to 'Auto', 
           which is a generic ABCD meant to deligate to the argdomains.
       varnames :    tuple[str]
           Optional parameter to rename the function’s variable names from the decorator.  
           Defaults to the annotations or code object otherwise.
       
       fallback :    (builtin_function_or_method | str)
           The builtin function that should override this function for optimization.  Often, the 
           function definition will be little more than '(lambda *xyz: fallback(*xyz))', anyway.
       
       reverse :    (function | str | NotImplemented)
           Only applies to binary (nin=2) functions [see below].  Can be a string or another 
           binary function.  A string will be presumed as a name, and replaced internally 
           if a matching function is found.
    
    For reversible binary functions, setting nin=-2 will trigger the decorator to construct 
    a standard 'rfunc' and save it to the global namespace, and as the func’s 'reverse'.
    
    """
    if (func is None):
        kwg = dict(vars())
        kwg.update(kwg.pop('kwargs'))
        kwg.pop('func')
        return (lambda f: funcdef(f, **kwg))
    
    if (name is None):
        name = func.__name__
#    elif (name != func.__name__):
#        rename_function(func, name
    
    opsym_decomp = [opsym]
    _name = name
    if name.endswith('_'):
        _name = name.removesuffix('_')
    if kw.iskeyword(_name):
        _name += '_'
    #print(f"{name = }    {opsym = }")
    if fǀƒ := ('ƒ' in opsym) or ('\\' in opsym) or (_name in opsym):
        opsym_decomp = opsym.replace(_name, 'ƒ').replace('ƒ', '\\ƒ\\').replace('ƒ', _name).split('\\')
        opsym = ''.join(opsym_decomp)
#            if nonops := set(_filterfalse(funcdef_base_opsym_ref.__contains__, _base_ops)) - {name}:
#                raise ValueError(f"unrecognized base ops: {nonops}")
    elif (opsym in funcdef_base_opsym_ref):
        existing = funcdef_base_opsym_ref[opsym]
        if (existing == name):
            funcdef_base_opsym_ref[opsym] = func
        elif (existing is not func):
            raise ValueError(f"for name {name!r}; opsym {opsym!r} already registered as {existing!r}")
    else:
        funcdef_base_opsym_ref[opsym] = func
    
    fco = func.__code__
    _nin = fco.co_argcount
    if (nin is None):
        nin = _nin
    elif (math.isfinite(nin) and (nin != _nin)):
        if (nin == -2):
            nin = 2
            reverse = True
        else:  raise ValueError("({nin=}) not equal to nargs (={_nin})")
    
    if (fallback is None):
        fco_names = tuple(filter(func.__globals__.__contains__, fco.co_names))
        if (len(fco_names) == 1):
        #for (k in fco_names):
            v = func.__globals__[fco_names[0]]
            if callable(v):
                fallback = v
        del fco_names
    elif (fallback is ...):
        fallback = func
    
    if annots := dict(func.__annotations__):
        _codomain = annots.pop("return", Auto)
        if (codomain is None):
            codomain = _codomain
        _varnames, _argdomains = zip(*annots.items())
        if (argdomains is None):
            argdomains = _argdomains
        if (varnames is None):
            varnames = _varnames
    else:
        if (codomain is None):
            codomain = Auto
        if (argdomains is None):
            argdomains = (ⲉᵿ,) * nin if math.isfinite(nin) else (ⲉᵿ, ...)
    
    _varnames = fco.co_varnames[:_nin]
    if (varnames is None):
        varnames = _varnames
    elif (varnames != _varnames):
        if (len(varnames) != _nin):
            varnames = _varnames
        else:
            replacer = dict(zip(fco.co_varnames, varnames)).get
            func.__code__ = fco = fco.replace(co_varnames=varnames + fco.co_varnames[_nin:], 
                                                    co_names=tuple(replacer(n,n) for n in fco.co_names))
    
    _domnargs = len(argdomains)
    if math.isfinite(nin) and (len(varnames) != _domnargs):
        if (_domnargs < _nin):
            argdomains = tuple(argdomains) * int(math.ceil(_nin / _domnargs))
        argdomains = argdomains[:_nin]
    
    if existing := funcdef_funcs_by_name.get(name):
        _P = (name, nin, argdomains, codomain, varnames)
        _Q = _attrgetter('__name__', 'nin', 'argdomains', 'codomain', 'varnames')(existing)
        if (_P != _Q):
            raise ValueError(f"name collision for {name!r}:\n    {func=}: {_P}, \n    {existing=}: {_Q}")
        return existing
    funcdef_funcs_by_name[name] = func
#    funcdef_funcs_by_domain.setdefault(codomain, {}).setdefault(argdomains, []).append(func)
    funcdef_funcs_by_domain.setdefault((argdomains, codomain), []).append(func)
    
    annots = dict(zip(varnames, argdomains))|{'return': codomain}
    
    if (reverse is not NotImplemented) and (nin == 2):
        T = type(reverse)
        if (T is str):
            if (reverse == name):
                reverse = func
            elif (reverse in funcdef_funcs_by_name):
                reverse = funcdef_funcs_by_name[reverse]
                T = function
        if (T is function):
            rereverse = getattr(reverse, 'reverse', name)
            if (rereverse == name):
                rereverse = func
            elif (rereverse is not func):
                raise ValueError("the reverse of 'reverse' doesnʼt seem to match func")
        if (reverse is True):
            rname = f"r{name}"
            rvarnames = varnames[::-1]
            rargdomains = argdomains[::-1]
            code = fco.replace(co_name=rname, \
                                        co_qualname=fco.co_qualname.replace(name, rname),  
                                        co_varnames=rvarnames+fco.co_varnames[2:])
            rfunc = function(code=code, globals=funcdef.__globals__, 
                                        name=rname, argdefs=(), closure=func.__closure__, 
                                        kwdefaults=func.__kwdefaults__)
            rfunc = funcdef(rfunc, nin=2, name=rname, opsym=f'r{opsym}', 
                                        varnames=rvarnames, \
                                        argdomains=rargdomains, codomain=codomain, 
                                        fallback=fallback, reverse=name, 
                                        family=family) #(*)
            rfunc.fdata['reverse'] = rfunc.reverse = func
            rfunc.fdata['is_reverse'] = rfunc.is_reverse = True
            reverse = rfunc
            globals()[rname] = rfunc
    
    fdata = dict(name=name, nin=nin, varnames=varnames, 
                        argdomains=argdomains, codomain=codomain, 
                        opsym=opsym, opsym_decomp=tuple(opsym_decomp), 
                        fallback=fallback, reverse=reverse, 
                        family=family, 
                        **kwargs)
    
    #print("    ", *vars().items(), sep="\n    ")
    
    func.fdata = fdata
    func.__dict__.update(fdata)
    func.__annotations__ = annots
    #print(*fdata.items(), sep="\n    ")
    return func
funcdef_funcs_by_name: dict[str, function] = {}
funcdef_funcs_by_domain: dict[DomainType, function] = {}
funcdef_base_opsym_ref: dict[str, function] = {
    '()': 'call_',    '.': 'getattr_',    '[]': 'getitem_',    '': 'ident_', 
}

funcdef_fdata_basekeys = (
                'name', 'nin', 'varnames', 
                'argdomains', 'codomain', 
                'opsym', 'opsym_decomp', 
                'fallback', 'reverse', 
                'family')


'''t
_sysꓸ_getframe_1 = _method(sys._getframe, 1)
_attrget_ꓸf_backꓸf_globals = _attrgetter("f_back.f_globals")
_get_outerframe_globals = (lambda: _attrget_ꓸf_backꓸf_globals(_sysꓸ_getframe_1()))

def obtain_(k: ⲉꓽα) -> ⲉꭥ:  return _get_outerframe_globals()[k]
def delete_(k: ⲉꓽα) -> ᴠᴏɪᴅ:
    del _get_outerframe_globals()[k]
def assign_(k: ⲉꓽα, v: ⲉꭥ) -> ᴠᴏɪᴅ:
    _get_outerframe_globals()[k] = v

def delattr_(m: ⲉꭥ, n: ⲉꓽα) -> ᴠᴏɪᴅ:
    _delattr(m, n)
def delitem_(m: ⲉꓽⳟ, n: ⲉʜᴋ) -> ᴠᴏɪᴅ:
    del m[n]

def setattr_(m: ⲉꭥ, n: ⲉꓽα, o: ⲉꭥ) -> ᴠᴏɪᴅ:
    _setattr(m, n, o)
def setitem_(m: ⲉꓽⳟ, n: ⲉʜᴋ, o: ⲉꭥ) -> ᴠᴏɪᴅ:
    m[n] = o

def getattrs_(m: ⲉꭥ, *ijk: ⲉꓽα) -> ⲉꭥ:  return _reduce(_getattr, ijk, m)
def getitems_(m: ⲉꓽⳟ, *ijk: ⲉʜᴋ) -> ⲉꭥ:  return _reduce(getitem_, ijk, m)

'''


"  //  ____  //  ELEMENTARY FUNCTIONS  \\  ____  \\  "

#    PyCore
funcdef.__kwdefaults__["family"] = "pycore"
@funcdef(nin=_inf, fallback=operator.call, opsym="()")
def call_(f: ⲉƒ, *xyz: ⲉꭥ) -> ⲉꭥ:  return f(*xyz)
@funcdef(nin=1, fallback=..., opsym="ʽ⁰()")
def call_nullary_(f: ⲉƒ) -> ⲉꭥ:  return f()
@funcdef(nin=2, fallback=..., opsym="ʽ⁰(¹ʼ)")
def call_unary_(f: ⲉƒ, x: ⲉꭥ) -> ⲉꭥ:  return f(x)
@funcdef(nin=3, fallback=..., opsym="ʽ⁰(ʻ¹,²ʼ)")
def call_binary_(f: ⲉƒ, x: ⲉꭥ, y: ⲉꭥ) -> ⲉꭥ:  return f(x, y)
call_n_ary_ = call_

@funcdef(fallback=_getattr, opsym=".")
def getattr_(m: ⲉꭥ, k: ⲉꓽα) -> ⲉꭥ:  return _getattr(m, k)
@funcdef(fallback=operator.getitem, opsym="[]")
def getitem_(m: ⲉꓽⳟ, k: ⲉʜᴋ) -> ⲉꭥ:  return m[k]

#    Unary
funcdef.__kwdefaults__["family"] = "arithmetic"
@funcdef(fallback=_idfunc, opsym="◌"[:0])
def ident_(v: ⲉꭥ) -> ⲉꭥ:  return v

@funcdef(fallback=operator.invert, opsym="~")
def invert_(x: ⲉᴌ) -> ⲉᴌ:  return (~x)
@funcdef(fallback=operator.pos, opsym="+")
def pos_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return (+x)
@funcdef(fallback=operator.neg, opsym="-")
def neg_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return (-x)
@funcdef(fallback=(...), opsym="1/")#, opsym="ʽ⁰\\**\\-1")
def mulinv_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return (x**-1)

@funcdef(fallback=(...))
def sign_(x: ⲉʀₙ) -> ⲉʀₙ:  return x and (x/_abs(x))
@funcdef(fallback=(...))
def csign_(z: ⲉᴄₙ) -> ⲉᴜₙ: return _exp(phase_(z) * _1j)
@funcdef(fallback=_abs, _opsym="|◌|")
def abs_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return _abs(x)
@funcdef(fallback=_phase)
def phase_(z: ⲉᴄₙ) -> ⲉʀₙ: return _phase(z) if _bool(z) else _nan

@funcdef
def ln_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return _ln(x)
@funcdef#(opsym='e\\**\\ʽ⁰')
def exp_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return _exp(x)

_get_real = _attrgetter("real")
_get_imag = _attrgetter("imag")
_get_numerator = _attrgetter("numerator")
_get_denominator = _attrgetter("denominator")
@funcdef(fallback=_get_real, opsym='.ƒ')
def real_(z: ⲉᴄₙ) -> ⲉʀₙ:  return _getattr(z, "real")
@funcdef(fallback=_get_imag, opsym='.ƒ')
def imag_(z: ⲉᴄₙ) -> ⲉʀₙ:  return _getattr(z, "imag")
@funcdef(fallback=_get_numerator, opsym='.ƒ')
def numerator_(x: ⲉવₙ) -> ⲉᴢₙ:  return  _getattr(x, "numerator")
@funcdef(fallback=_get_denominator, opsym='.ƒ')
def denominator_(x: ⲉવₙ) -> ⲉɴₙ:  return _getattr(x, "denominator")

_methodcall_conjugate = operator.methodcaller("conjugate")
@funcdef(fallback=_methodcall_conjugate, opsym='.ƒ()')
def conjugate_(z: ⲉᴄₙ) -> ⲉᴄₙ:  return _getattr(z, "conjugate")()

#    Adjusters
@funcdef
def floor_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return _floor(x)
@funcdef
def ceil_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return _ceil(x)
@funcdef
def trunc_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return _trunc(x)
#def floor_(x: ⲉᴜₙ) -> ⲉᴜₙ:ꓽ
#    domain = get_domain(x)
#    if (not (domain >= ⲈCɴ)):  return _floor(x)
#    return _floor(x.real) + _floor(x.imag) * _1j

@funcdef(fallback=(...))
def baseround_(x: ⲉᴜₙ, n: ⲉᴢₙ=0, b: ⲉᴜₙ=2) -> ⲉᴜₙ:
    d = b**n
    return _round(x * d) / d
@funcdef(fallback=_round)
def deciround_(x: ⲉᴜₙ, n: ⲉᴢₙ=0) -> ⲉᴜₙ:  return baseround_(x, n, 10)
@funcdef(fallback=_round)
def nullround_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return deciround_(x, 0)

round_ = deciround_

#    [ȴꭊɕ]ᐩᐨ¹[ᶲᴸᴿᵀ]
#                 Canonical-Forward:    ȴƒᐩ¹ᶲ(a, b)→c                     •[pow](ȴƒᐩ¹ᶲ) — [rroot](ȴƒᐨ¹ᴸ) — [log](ȴƒᐨ¹ᴿ)
#                  Canonical-Reverse:    ꭊƒᐩ¹ᶲ(b, a)→c                    •[rpow](ꭊƒᐩ¹ᶲ) — [root](ꭊƒᐨ¹ᴸ) — [rlog](ꭊƒᐨ¹ᴿ)
#         (Canonical-Commutant):    ɕƒᐩ¹ᶲ((a|b), (b|a))→c       
#             Forward-Left-Inverse:    ȴƒᐨ¹ᴸ(c, b)→a                     •[rroot](ȴƒᐨ¹ᴸ) — [log](ȴƒᐨ¹ᴿ) — [rpow](ꭊƒᐩ¹ᶲ)
#              Reverse-Left-Inverse:    ꭊƒᐨ¹ᴸ(b, c)→a                    •[root](ꭊƒᐨ¹ᴸ) — [rlog](ꭊƒᐨ¹ᴿ) — [pow](ȴƒᐨ¹ᴿ)
#     (Commutant-Left-Inverse):    ɕƒᐨ¹ᴸ((c|b), (b|c))→a       
#          Forward-Right-Inverse:    ȴƒᐨ¹ᴿ(c, a)→b                     •[log](ȴƒᐨ¹ᴿ) — [rpow](ꭊƒᐩ¹ᶲ) — [root](ꭊƒᐨ¹ᴸ)
#           Reverse-Right-Inverse:    ꭊƒᐨ¹ᴿ(a, c)→b                     •[rlog](ꭊƒᐨ¹ᴿ) — [pow](ȴƒᐩ¹ᶲ) — [rroot](ȴƒᐨ¹ᴸ)
#  (Commutant-Right-Inverse):    ɕƒᐨ¹ᴿ((c|a), (a|c))→b        
#          [Forward-Full-Inverse]:    ȴƒᐨ¹ᵀ(c, (b|a))→(a|b)        
#           [Reverse-Full-Inverse]:    ꭊƒᐨ¹ᵀ((b|a), c)→(a|b)        
#  [[Commutant-Full-Inverse]):    ɕƒᐨ¹ᵀ(c|(b|a), (b|a)|c)→(a|b)  

#    Binary Arithmetic     (based on python dunders)
funcdef.__kwdefaults__["family"] = "lattice"
@funcdef(nin=-2, varnames=('p','q'), fallback=operator.or_, opsym='|')
def or_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return a | b
@funcdef(nin=-2, varnames=('p','q'), fallback=operator.and_, opsym='&')
def and_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return a & b
@funcdef(nin=-2, varnames=('p','q'), fallback=operator.xor, opsym='^')
def xor_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return a ^ b
@funcdef(nin=-2, varnames=('p','q'), fallback=(...))#, opsym='~\\ǀ')
def nor_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return ~(a | b)
@funcdef(nin=-2, varnames=('p','q'), fallback=(...))#, opsym='~\\&')
def nand_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return ~(a & b)
@funcdef(nin=-2, varnames=('p','q'), fallback=(...))#, opsym='~\\^')
def xnor_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return ~(a ^ b)

@funcdef(nin=-2, varnames=('p','q'), fallback=(...))#, opsym='ǀ\\~\\')
def imply_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return (~a) | b
@funcdef(nin=-2, varnames=('p','q'), fallback=(...))#, opsym='&\\\\~')
def nimply_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return a & (~b)

#@funcdef(nin=-2, fallback=(...), opsym='ǀ\\\\~')
#def rimply_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return a | (~b)
#@funcdef(nin=-2, fallback=(...), opsym='&\\~\\')
#def rnimply_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:  return (~a) & b


funcdef.__kwdefaults__["family"] = "arithmetic"
@funcdef(nin=-2, fallback=operator.add, opsym=" + ")
def add_(a: ⲉꭥ, b: ⲉꭥ) -> ⲉꭥ:  return a + b
@funcdef(nin=-2, fallback=operator.sub, opsym=" - ")
def sub_(c: ⲉᴜₙ, a: ⲉᴜₙ) -> ⲉᴜₙ:  return c - a
@funcdef(nin=-2, fallback=operator.mul, opsym="*")
def mul_(a: ⲉꭥ, b: ⲉꭥ) -> ⲉꭥ:  return a * b
@funcdef(nin=-2, fallback=operator.truediv, opsym="/")
def truediv_(c: ⲉᴜₙ, a: ⲉᴜₙ) -> ⲉᴜₙ:  return c / a
@funcdef(nin=-2, fallback=operator.pow, opsym="**")
def pow_(a: ⲉᴜₙ, b: ⲉᴜₙ) -> ⲉᴜₙ:  return a ** b
@funcdef(nin=-2, fallback=(...))#, opsym="**")
def root_(b: ⲉᴜₙ, c: ⲉᴜₙ) -> ⲉᴜₙ:  return c ** mulinv_(b)
#@funcdef(nin=-2, fallback=(...))
#def log_(c: ⲉᴜₙ, a: ⲉᴜₙ) -> ⲉᴜₙ:  return _log(c, a)
@funcdef(nin=-2, fallback=(...))
def log_(c: ⲉᴜₙ, a: ⲉᴜₙ) -> ⲉᴜₙ:  return (ln_(c) / ln_(a))

funcdef.__kwdefaults__["family"] = "vector"
@funcdef(nin=-2, fallback=operator.lshift, opsym="<<")
def lshift_(a: ⲉᴢₙ, b: ⲉɴₙ) -> ⲉᴢₙ:  return a << b
@funcdef(nin=-2, fallback=operator.rshift, opsym=">>")
def rshift_(a: ⲉᴢₙ, b: ⲉɴₙ) -> ⲉᴢₙ:  return a >> b
@funcdef(nin=-2, fallback=operator.matmul, opsym="@")
def matmul_(m0: ⲉꓽᴠ, m1: ⲉꓽᴠ) -> ⲉꓽᴠ:  return m0 @ m1

funcdef.__kwdefaults__["family"] = "arithmetic"
@funcdef(nin=-2, fallback=operator.floordiv, opsym="//")
def floordiv_(a: ⲉᴜₙ, b: ⲉᴜₙ) -> ⲉᴜₙ:  return a // b
@funcdef(nin=-2, fallback=operator.mod, opsym="%")
def mod_(a: ⲉᴜₙ, b: ⲉᴜₙ) -> ⲉᴜₙ:  return a % b
@funcdef(nin=-2, fallback=_divmod)
def divmod_(a: ⲉᴜₙ, b: ⲉᴜₙ) -> ⲉꓽꜱ[ⲉᴜₙ,ⲉᴜₙ]:  return _divmod(a, b)


#    In-Place Binary Arithmetic     (based on python dunders)
funcdef.__kwdefaults__["family"] = "inplace"
@funcdef(nin=2, varnames=('p','q'), fallback=operator.ior, opsym='|=', is_inplace=True)
def ior_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:
    a |= b;    return a;
@funcdef(nin=2, varnames=('p','q'), fallback=operator.iand, opsym='&=', is_inplace=True)
def iand_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:
    a &= b;    return a;
@funcdef(nin=2, varnames=('p','q'), fallback=operator.ixor, opsym='^=', is_inplace=True)
def ixor_(a: ⲉᴌ, b: ⲉᴌ) -> ⲉᴌ:
    a ^= b;    return a;
@funcdef(nin=2, fallback=operator.iadd, opsym="+=", is_inplace=True)
def iadd_(a: ⲉꭥ, b: ⲉꭥ) -> ⲉꭥ:
    a += b;    return a;
@funcdef(nin=2, fallback=operator.isub, opsym="-=", is_inplace=True)
def isub_(c: ⲉᴜₙ, a: ⲉᴜₙ) -> ⲉᴜₙ:
    c -= a;    return c;
@funcdef(nin=2, fallback=operator.imul, opsym="*=", is_inplace=True)
def imul_(a: ⲉꭥ, b: ⲉꭥ) -> ⲉꭥ:
    a *= b;    return a;
@funcdef(nin=2, fallback=operator.itruediv, opsym="/=", is_inplace=True)
def itruediv_(c: ⲉᴜₙ, a: ⲉᴜₙ) -> ⲉᴜₙ:
    c /= a;    return c;
@funcdef(nin=2, fallback=operator.ipow, opsym="**=", is_inplace=True)
def ipow_(a: ⲉᴜₙ, b: ⲉᴜₙ) -> ⲉᴜₙ:
    a **= b;    return a;
@funcdef(nin=2, fallback=(...), is_inplace=True)
def iroot_(b: ⲉᴜₙ, c: ⲉᴜₙ) -> ⲉᴜₙ:
    b = c ** mulinv_(b);    return b;
@funcdef(nin=2, fallback=(...), is_inplace=True)
def ilog_(c: ⲉᴜₙ, a: ⲉᴜₙ) -> ⲉᴜₙ:
    c = (ln_(c) / ln_(a));    return c;
@funcdef(nin=2, fallback=operator.ilshift, opsym="<<=", is_inplace=True)
def ilshift_(a: ⲉᴢₙ, b: ⲉɴₙ) -> ⲉᴢₙ:
    a <<= b;    return a;
@funcdef(nin=2, fallback=operator.irshift, opsym=">>=", is_inplace=True)
def irshift_(a: ⲉᴢₙ, b: ⲉɴₙ) -> ⲉᴢₙ:
    a >>= b;    return a;
@funcdef(nin=2, fallback=operator.imatmul, opsym="@=", is_inplace=True)
def imatmul_(m0: ⲉꓽᴠ, m1: ⲉꓽᴠ) -> ⲉꓽᴠ:
    m0 @= m1;    return m0;
@funcdef(nin=2, fallback=operator.ifloordiv, opsym="//=", is_inplace=True)
def ifloordiv_(a: ⲉᴜₙ, b: ⲉᴜₙ) -> ⲉᴜₙ:
    a //= b;    return a;
@funcdef(nin=2, fallback=operator.imod, opsym="%=", is_inplace=True)
def imod_(a: ⲉᴜₙ, b: ⲉᴜₙ) -> ⲉᴜₙ:
    a %= b;    return a;


#    Repetitors
funcdef.__kwdefaults__["family"] = "unary_from_bound_binary"
@funcdef(fallback=(...), opsym="+1")
def incr_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return x + 1
@funcdef(fallback=(...), opsym="-1")
def decr_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return x - 1
succ_ = incr_
precc_ = decr_
@funcdef(fallback=(...), opsym=" *2")
def double_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return x * 2
@funcdef(fallback=(...), opsym="/2")
def halve_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return x / 2
@funcdef(fallback=(...), opsym="**2")
def sqr_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return x ** 2
@funcdef(fallback=cmath.sqrt, opsym="**.5")
def sqrt_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return x ** mulinv_(2)
@funcdef
def log2_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return _log2(x)
@funcdef
def exp2_(x: ⲉᴜₙ) -> ⲉᴜₙ:  return _exp2(x)


#    Folds / Catamorphisms / Reductions
funcdef.__kwdefaults__["family"] = "iterative"
@funcdef(nin=_inf)
def sum_(*xyz: ⲉᴜₙ) -> ⲉᴜₙ:  return _sum(xyz)
@funcdef(nin=_inf)
def prod_(*xyz: ⲉᴜₙ) -> ⲉᴜₙ:  return _prod(xyz)


#    Statistics
@funcdef(nin=_inf)
def min_(*xyz: ⲉᴜₙ) -> ⲉᴜₙ:  return _min(xyz)
@funcdef(nin=_inf)
def max_(*xyz: ⲉᴜₙ) -> ⲉᴜₙ:  return _max(xyz)
@funcdef(nin=_inf, fallback=statistics.mean)
def mean_(*xyz: ⲉᴜₙ) -> ⲉᴜₙ:  return _sum(xyz) / _len(xyz)


#    Binary Comparison
funcdef.__kwdefaults__["family"] = "cmp"
@funcdef(reverse='eq_', fallback=operator.eq, opsym="==")
def eq_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p == q
@funcdef(reverse='le_', fallback=operator.ge, opsym=">=")
def ge_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p >= q
@funcdef(reverse=ge_, fallback=operator.le, opsym="<=")
def le_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p <= q
@funcdef(reverse='ne_', fallback=operator.ne, opsym="!=")
def ne_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p != q
@funcdef(reverse='lt_', fallback=operator.gt, opsym="<")
def gt_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p > q
@funcdef(reverse=gt_, fallback=operator.lt, opsym=">")
def lt_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p < q


#    BoolOps
funcdef.__kwdefaults__["family"] = "BOOL"
@funcdef(fallback=operator.not_, opsym="not ")
def NOT_(p: ⲉꭥ) -> ⲉǃǃ:  return (not p)
@funcdef(fallback=operator.truth, opsym="bool")
def TRU_(p: ⲉꭥ) -> ⲉǃǃ:  return _bool(p)

@funcdef(nin=-2, opsym=" or ")
def OR_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p or q
@funcdef(nin=-2, opsym=" and ")
def AND_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p and q
@funcdef(reverse='NOR_')
def NOR_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return not (p or q)
@funcdef(reverse='NAND_')
def NAND_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return not (p and q)
rNOR_ = NOR_
rNAND_ = NAND_

@funcdef(nin=-2)
def XOR_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return (not p) if q else p
@funcdef(nin=-2)
def XNOR_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p if q else (not p)
@funcdef(nin=-2)
def IMPLY_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return (not p) or q
@funcdef(nin=-2)
def NIMPLY_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return p and (not q)

@funcdef
def if_else_(o: ⲉǃǃ, p: ⲉꭥ, q: ⲉꭥ) -> ⲉꭥ:  return (p if o else q)

@funcdef(reverse='is_', fallback=operator.is_, opsym=" is ")
def is_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return (p is q)
@funcdef(reverse='is_not_', fallback=operator.is_not, opsym=" is not ")
def is_not_(p: ⲉꭥ, q: ⲉꭥ) -> ⲉǃǃ:  return (p is not q)

funcdef.__kwdefaults__["family"] = "container"
@funcdef(reverse='contains_', opsym=" in ")#, fallback=(...))
def in_(n: ⲉꭥ, m: ⲉꓽⳟ) -> ⲉǃǃ:  return (n in m)
@funcdef(reverse='not_contains_', opsym=" not in ")
def not_in_(n: ⲉꭥ, m: ⲉꓽⳟ) -> ⲉǃǃ:  return (n not in m)
@funcdef(reverse=in_, fallback=operator.contains)
def contains_(m: ⲉꓽⳟ, n: ⲉꭥ) -> ⲉǃǃ:  return (n in m)
@funcdef(reverse=not_in_)
def not_contains_(m: ⲉꓽⳟ, n: ⲉꭥ) -> ⲉǃǃ:  return (n not in m)
#in_.fdata['reverse'] = contains_
#not_in_.fdata['reverse'] = not_contains_
#contains_.fdata['reverse'] = in_
#not_contains_.fdata['reverse'] = not_in_


#    IterableOps & ContainerOps
@funcdef
def iter_(p: ⲉꓽɪ) -> ⲉꓽɪ:  return _iter(p)
@funcdef
def len_(p: ⲉꓽɪ) -> ⲉɴₙ:  return _len(p)


_indexof = operator.indexOf
_countof = operator.countOf
@funcdef(fallback=_indexof)
def indexof_(m: ⲉꓽⳟ, n: ⲉꭥ) -> ⲉɴₙ:  return _getattr(m, "index")(n)
@funcdef(fallback=_countof)
def countof_(m: ⲉꓽⳟ, n: ⲉꭥ) -> ⲉɴₙ:  return _getattr(m, "count")(n)

@funcdef(nin=_inf)
def startuple_(*xyz: ⲉꭥ) -> ⲉꓽꜱ:  return xyz

@funcdef(nin=-2, fallback=operator.concat)
def concat_(m0: ⲉꓽɪ, m1: ⲉꓽɪ) -> ⲉꓽɪ:  return m0 + m1
@funcdef(nin=-2, fallback=operator.mul)
def repseq_(m: ⲉꓽɪ, n: ⲉɴₙ) -> ⲉꓽɪ:  return m * n


"""
#    SetOps
def isdisjoint_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉǃǃ:
    try:  return p.isdisjoint(q)
    except AttributeError:
        return _ilen(_islice(_filter(p.__contains__, q), 1))
def issubset_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉǃǃ:
    try:  return p.issubset(q)
    except AttributeError:  return all(map(q.__contains__,  p))
def issuperset_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉǃǃ:
    try:  return p.issuperset(q)
    except AttributeError:  return all(map(p.__contains__,  q))
def issubset_strict_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉǃǃ:  return (p!=q) and issubset_(p, q)
def issuperset_strict_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉǃǃ:  return (p!=q) and issuperset_(p, q)

def _make_iterob(cls: type, *iterable):
    if (cls is tuple):  return iterable
    if (cls is str):  return ''.join(iterable)
    if (cls is bytes):  return b''.join(iterable)
    if (cls in (list, set, frozenset)):  return cls(iterable)
    try:  return cls(*iterable)
    except TypeError:  return cls(iterable)

def union_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉꓽø:
    try:  return p.union(q)
    except AttributeError:
        return _make_iterob(type(p), *_unique_everseen(_chain(p, q)))
def intersection_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉꓽø:
    try:  return p.intersection(q)
    except AttributeError:
        return _make_iterob(type(p), *_unique_everseen(_filter(p.__contains__, q)))
def symmetric_difference_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉꓽø:
    try:  return p.symmetric_difference(q)
    except AttributeError:
        return _make_iterob(type(p), *_unique_to_each(p, q))
def difference_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉꓽø:
    try:  return p.difference(q)
    except AttributeError:
        return _make_iterob(type(p), *_unique_everseen(_filterfalse(q.__contains__, p)))
def reverse_difference_(p: ⲉꓽø, q: ⲉꓽø) -> ⲉꓽø:
    try:  return p.reverse_difference(q)
    except AttributeError:
        return _make_iterob(type(p), *_unique_everseen(_filterfalse(p.__contains__, q)))
"""


#for _kname, _fvnk in funcdef_funcs_by_name.items():
#    if (_fvnk.reverse in funcdef_funcs_by_name.keys()):
#        _fvnk.reverse = _fvnk.fdata['reverse'] = funcdef_funcs_by_name[_fvnk.reverse]
#del _kname, _fvnk

funcdef.__kwdefaults__["family"] = "generic"

def _():
    def times0_(x): return x*0
    def divself_(x): return x/x
    
    #    ¹²³⁴⁵⁶⁷⁸⁹⁰ᐧ⁼₁₂₃₄₅₆₇₈₉₀.̣₌ₕᵢⱼₖₗ
    #    ᕐʷᵉʳᵗʸᵘⁱᵒᵖ⁽⁾ᴡᴇʀᴛʏᴜɪᴏᴘ₍₎ᵅᵝᵞˠᵟᵋᶿᶥᵠᶲᵡᶷ
    #    ⁺⁻₊₋ᵃˢᵈᶠᵍʰʲᵏˡᴀꜱᴅꜰɢʜᴊᴋʟₐᵦᵧᵨᵩᵪₓᵤᵥ
    #    ᐨᐩᕽᐟᶻˣᶜᵛᵇⁿᵐᴢᴄᴠʙɴᴍₑₘₙₒₚᵣₛₜₔ
    #    ᵂᴱᴲᴿᵀᵁᴵᴼᴾᴬᴭᴰᴳᴴꟸᴶᴷᴸᴮᴯᴹᴺᴻ
    #            f    x  y    z
    #            rf    y x    z
    #    lhf⁻¹ᴸ    z y    x
    #    lhf⁻¹ᴿ    z x    y
    #    rhf⁻¹ᴸ    y z    x#
    #    rhf⁻¹ᴿ    x z    y
    #     uf⁻¹ᴸ    ᴇᴸ x   x
    #     uf⁻¹ᴿ    x ᴇᴿ  x
    
    binop_complements = [
        (['a•b→c', 'b•a→c', 'c•b→a', 'c•a→b', 'b•c→a', 'a•c→b'], [('ieL|R'), 'a•°a→(ieL)', 'a•°a→(ieR)', '°b•b→(ieL)', '°b•b→(ieR)']), 
        ([add_, add_, sub_, sub_, rsub_, rsub_], [(0, 0), neg_, ...]), 
        ([sub_, rsub_, add_, rsub_, add_, sub_], [(None, 0, ), None, idf_, None, neg_]), 
        ([mul_, mul_, truediv_, truediv_, rtruediv_, rtruediv_], [(1, 1), mulinv_, ...]), 
        ([truediv_, rtruediv_, mul_, rtruediv_, mul_, truediv_], [(None, 1), None, idf_, None, mulinv_]), 
        ([pow_, rpow_, root_, log_, rroot_, rlog_], [(None, 1), None, times0_, None, divself_]), 
        ([lshift_, rlshift_, rshift_, (lambda z, x: log2(z)-log2(x)), rrshift_, (lambda x, z: log(z/x, 2))], [(None, 0), None, ...]), 
        ([rshift_, rrshift_, lshift_, (lambda z, x: log2(x)-log2(z)), rlshift_, (lambda x, z: log(x/z, 2))], [(None, 0), None, idf_, None, idf_]), 
        ]
    #a<<b=c    b(r<<)a=c    c>>b=a    log2(c/a)=b    b(r>>)c=a    log2((a/c)**-1)=b
    import numpy as np
    log2 = np.emath.log2
    ln2 = ln(2)
    #def log2(x): return ln(x) / ln2
    def ilog2(x): return log2(x).real // 1
    def logunlshift_(z, x): return ilog2(z) - ilog2(x)
    def logunrshift_(z, x): return z and (ilog2(x) - ilog2(z))
    def rlogunlshift_(x, z): return ilog2(z) - ilog2(x)
    def rlogunrshift_(x, z): return ilog2(x) - ilog2(z)
del _

#### from symbolic:
([
        'nc_ident', 
        'nc_eq', 'nc_ne', 'nc_ge', 'nc_le', 'nc_gt', 'nc_lt', 
        'nc_complex', 'nc_float', 'nc_int', 'nc_bool', 
        'nc_get_real', 'nc_get_imag', 'nc_get_numerator', 'nc_get_denominator', 
        'nc_conjugate', 'nc_count', 'nc_index', 
        'nc_pos', 'nc_neg', 'nc_invert', 'nc_abs', 
        'nc_floor', 'nc_ceil', 'nc_trunc', 'nc_round', 
        'nc_add', 'nc_sub', 'nc_mul', 'nc_truediv', 'nc_mod', 'nc_floordiv', 'nc_pow', 
        'nc_or', 'nc_and', 'nc_xor', 'nc_lshift', 'nc_rshift', 
        'nc_matmul', 'nc_divmod', 
        'nc_len', 'nc_iter', 'nc_contains', 'nc_getitem', 'nc_call', 'nc_getattr', 
####
        'nc_cast', 
        'nc_sign', 'nc_phase', 'nc_mulinv', 'nc_ln', 'nc_exp', 
        'nc_root', 'nc_log', 
        'nc_startuple', 
        'nc_NOT', 'nc_OR', 'nc_AND', 
        'nc_incr', 'nc_decr', 'nc_sum', 'nc_prod', 
        'nc_double', 'nc_halve', 'nc_sqr', 'nc_sqrt', 'nc_log2', 'nc_exp2', 
        'nc_flshift', 'nc_frshift', 'nc_logunlshift', 'nc_logunrshift', 
        'nc_intlogunlshift', 'nc_intlogunrshift', 
])
#### from opsymbolic:
['_ident_', '__pos__', '__neg__', '__invert__', '__abs__', '__floor__', '__ceil__', '__trunc__', '__round__', '_eq_', '_ne_', '__lt__', '__le__', '__gt__', '__ge__', '__add__', '__sub__', '__mul__', '__truediv__', '__pow__', '__floordiv__', '__mod__', '__or__', '__and__', '__xor__', '__lshift__', '__rshift__', '__matmul__', '_getitem_', '_getattribute_', '__iadd__', '__isub__', '__imul__', '__itruediv__', '__ipow__', '__ifloordiv__', '__imod__', '__ior__', '__iand__', '__ixor__', '__ilshift__', '__irshift__', '__imatmul__', '__setitem__', '__setattr__', '__call__', '_iter_', '_len_', '_startuple_', '_in_', '_not_in_', '_NOT_', '_TRU_', '_OR_', '_AND_', '_mulinv_', '_sign_', '_phase_', '_exp_', '_ln_', '_root_', '_log_', '_compose_', '_posǀneg_', '_negǀpos_', '_plusǀminus_', '_minusǀplus_']
#### from symalgebra:
[
    'op_call (f(*xyz,))', 
    'op_getattr (x.y)', 
    'op_ident (x)', 
    'op_startuple (*xyz,)', 
    'op_eq (x == y)', 'op_ne (x != y)', 'op_ge (x >= y)', 'op_le (x <= y)', 'op_gt (x > y)', 'op_lt (x < y)', 
    'op_bool (bool(x))', 'op_complex (complex(x))', 'op_float (float(x))', 'op_int (int(x))', 
    'op_get_real (x.real)', 'op_get_imag (x.imag)', 
        'op_get_numerator (x.numerator)', 'op_get_denominator (x.denominator)', 
    'op_pos (+x)', 'op_neg (-x)', 'op_mulinv (x ** -1)', 
        'op_sign (sign_(x))', 
        'op_abs (abs(x))', 'op_phase (phase_(x))', 'op_conjugate (x.conjugate(,))', 
        'op_ln (log_(x, ℮))', 'op_exp (℮ ** x)', 
    'op_floor (floor(x))', 'op_ceil (ceil(x))', 'op_trunc (trunc(x))', 'op_round (round(x, ndigits))', 
    'op_add (x + y)', 'op_sub (x - y)', 'op_mul (x * y)', 'op_truediv (x / y)', 
        'op_mod (x % y)', 'op_floordiv (x // y)', 
        'op_pow (x ** y)', 'op_root (c ** (b ** -1))', 'op_log (log_(c, a))', 
    'op_incr (x + 1)', 'op_decr (x - 1)', 
        'op_sum (*xyz+)', 'op_prod (*xyz*)', 
    'op_double (x * 2)', 'op_halve (x / 2)', 
        'op_sqr (x ** 2)', 'op_sqrt (x ** 0.5)', 'op_log2 (log_(x, 2))', 'op_exp2 (2 ** x)', 
    'op_lshift (x << y)', 'op_rshift (x >> y)', 
        'op_intlogunlshift (int(log_(c, 2)) - int(log_(b, 2)))', 'op_intlogunrshift (int(log_(b, 2)) - int(log_(c, 2)))', 
        'op_flshift (a * (2 ** b))', 'op_frshift (a / (2 ** b))', 
        'op_logunlshift (log_(c / b))', 'op_logunrshift (log_(b / c))', 
    'op_invert (~x)', 
        'op_or (x | y)', 'op_and (x & y)', 'op_xor (x ^ y)', 
    'op_NOT (not p)', 
        'op_OR (p or q)', 'op_AND (p and q)', 
    'op_matmul (x @ y)', 
    'op_divmod (divmod(x, y))', 
    'op_len (len(x))', 'op_iter (iter(x))', 
        'op_contains (y in x)', 
        'op_count (x.count(y,))', 'op_index (x.index(y,))', 
        'op_getitem (x[y])', 
    'op_cast (cast(x, y))', 
]

functions_unary = (
    )
functions_binary = (
    )
#functions_reversible = (
#    call_unary_, 
#    getattr_, delattr_, setattr_, 
#    add_, sub_, mul_, truediv_, pow_, mod_, floordiv_, matmul_, 
#    lshift_, rshift_, 
#    in_, not_in_, indexof_, countof_, getitem_, delitem_, setitem_, 
#    root_, log_, divmod_, 
#    difference_, concat_, repseq_, 
#    OR_, AND_, XOR_, XNOR_, IMPLY_, NIMPLY_, 
#    imply_, nimply_, 
#    )

functions_binary_cmp = (eq_, ge_, le_, ne_, gt_, lt_)
functions_arithmetic = (
#    ident_, pos_, neg_, invert_, abs_, nsign_, sign_, 
#    floor_, ceil_, trunc_, 
#    round_, 
#    real_, imag_, numerator_, denominator_, 
#    conjugate_, mulinv_, ln_, exp_, log2_, exp2_, 
#    add_, sub_, mul_, truediv_, pow_, mod_, floordiv_, matmul_, 
#    or_, and_, xor_, lshift_, rshift_, 
#    #iadd_, isub_, imul_, itruediv_, ipow_, imod_, ifloordiv_, imatmul_, 
#    #ior_, iand_, ixor_, ilshift_, irshift_, /
#    root_, log_, divmod_, 
#    incr_, decr_, double_, halve_, sqr_, sqrt_, 
#    nor_, nand_, xnor_, imply_, nimply_, 
    )
functions_bool_out = (
    )
functions_container = (
    )
functions_setops = (
    )
functions_latticeops = (
    )


functions_all = (
    call_nullary_, call_unary_, call_binary_, call_n_ary_, 
    
    getattr_, #delattr_, setattr_, 
    getitem_, #delitem_, setitem_, 
    
    ident_, 
    
    invert_, 
    pos_, neg_, mulinv_, 
    sign_, csign_, abs_, phase_, 
    ln_, exp_, 
    
    real_, imag_, numerator_, denominator_, 
    conjugate_, 
    
    incr_, decr_, double_, halve_, sqr_, sqrt_, log2_, exp2_, 
    
    floor_, ceil_, trunc_, 
    nullround_, deciround_, baseround_, 
    
    or_, and_, xor_, 
    nor_, nand_, xnor_, imply_, nimply_, 
    add_, sub_, mul_, truediv_, 
    pow_, root_, log_, 
    lshift_, rshift_, matmul_, 
    floordiv_, mod_, divmod_, 
    
    eq_, ge_, le_, ne_, gt_, lt_, 
    
    NOT_, TRU_, 
    OR_, AND_, 
    NOR_, NAND_, XOR_, XNOR_, IMPLY_, NIMPLY_, 
    if_else_, 
    
    is_, is_not_, in_, not_in_, 
    
    startuple_, 
    iter_, len_, 
    indexof_, countof_, contains_, not_contains_, 
    
#    isdisjoint_, issubset_, issuperset_, issubset_strict_, issuperset_strict_, 
#    #cardinality_, complement_, powerset_, 
#    union_, intersection_, symmetric_difference_, difference_, reverse_difference_, 
#    #cartesian_product_, cartesian_power_, 
    )


def reassign_globals(**kwargs):
    for name, value in kwargs.items():
        if (name.startswith('_') and (not (name.endswith('_') or name.count('__')))):
            __globals__[name] = value
    return operator.itemgetter(*kwargs)(__globals__)
__globals__ = reassign_globals.__globals__



__all__ext = [
    
    '_getattr', '_delattr', '_setattr', 
    '_iter', '_len', 
    '_bool', '_int', '_float', '_complex', 
    '_abs', '_floor', '_ceil', '_trunc', '_round', '_divmod', 
    '_ln', '_exp', '_log2', '_exp2', '_log', 
    '_1j', '_nan', 
    #'_get_real', '_get_imag', '_get_numerator', '_get_denominator', '_methodcall_conjugate', 
]

__all__ = __all__ext + [#'ⲈOʙ', 'ⲈOᴠ', 'ⲈXx', 'Ⲉƒx', 'ⲈUɴ', 'ⲈCɴ', 'ⲈRɴ', 'ⲈQɴ', 'ⲈZɴ', 'ⲈNɴ', 'ⲈLᴛ', 'Ⲉǃǃ', 'ⲈCᴛ', 'ⲈSᴘ', 'ⲈIᴛ', 'ⲈSવ', 'ⲈCʜ', 'ⲈVᴄ', 'ⲈMᴘ', 'Hashable', 
    'ⲉꭥ', 'ⲉᵿ', 'ⲉχꭙ', 'ⲉƒ', 
    'ⲉᴜn', 'ⲉᴄn', 'ⲉʀn', 'ⲉવn', 'ⲉᴢn', 'ⲉɴn', 
    'ⲉᴌ', 'ⲉǃǃ', 'ⲉꓽⳟ', 'ⲉꓽø', 'ⲉꓽɪ', 'ⲉꓽꜱ', 'ⲉꓽα', 'ⲉꓽᴠ', 'ⲉꓽᴍ', 
    'ⲉʜᴋ', 'ᴠᴏɪᴅ', 'ⲉⲷⰵ', 
    
    'reassign_globals', 
    
    'funcdef', 'funcdef_funcs_by_name', 
                       'funcdef_funcs_by_domain', 
                        'funcdef_base_opsym_ref', 
    'funcdef_fdata_basekeys', 
    
    'call_', 'call_nullary_', 'call_unary_', 'call_binary_', 'call_n_ary_', 
    'getattr_', #'delattr_', 'setattr_', 
    'getitem_', #'delitem_', 'setitem_', 
    #'obtain_', 'delete_', 'assign_', 
    
    'ident_', 'invert_', 'pos_', 'neg_', 'mulinv_', 'sign_', 'csign_', 'abs_', 'phase_', 'ln_', 'exp_', 
    'real_', 'imag_', 'numerator_', 'denominator_', 
        '_get_real', '_get_imag', '_get_numerator', '_get_denominator', 
    'conjugate_', 
       '_methodcall_conjugate', 
    'incr_', 'decr_', 'succ_', 'precc_', 'double_', 'halve_', 'sqr_', 'sqrt_', 'log2_', 'exp2_', 
    'floor_', 'ceil_', 'trunc_', 'nullround_', 'deciround_', 'baseround_', 'round_', 
    'or_', 'and_', 'xor_', 'nor_', 'nand_', 'xnor_', 'imply_', 'nimply_', 
    'add_', 'sub_', 'mul_', 'truediv_', 'pow_', 'root_', 'log_', 
    'lshift_', 'rshift_', 'matmul_', 'floordiv_', 'mod_', 'divmod_', 
    
    'sum_', 'prod_', 
    'min_', 'max_', 'mean_', 
    
    'eq_', 'ge_', 'le_', 'ne_', 'gt_', 'lt_', 
    'NOT_', 'TRU_', 'OR_', 'AND_', 'NOR_', 'NAND_', 'XOR_', 'XNOR_', 'IMPLY_', 'NIMPLY_', 'if_else_', 
    'is_', 'is_not_', 'in_', 'not_in_', 
    
    'startuple_', 
    'iter_', 'len_', 
    'indexof_', 'countof_', 
        '_indexof', '_countof', 
    'contains_', 'not_contains_', 
#    'isdisjoint_', 'issubset_', 'issuperset_', 'issubset_strict_', 'issuperset_strict_', 
#    'union_', 'intersection_', 'symmetric_difference_', 'difference_', 'reverse_difference_', 
    
    'functions_unary', 'functions_binary', 'functions_binary_cmp', 'functions_arithmetic', 
    'functions_bool_out', 'functions_container', 'functions_setops', 'functions_latticeops', 
    'functions_all', 
    ]

#ref = list(map(_attrgetter("__name__"), functions_all))
#print([k for k in globals() if k not in ref]

functions_unary = tuple(f for f in functions_all if (f.__code__.co_argcount==1))
functions_binary = tuple(f for f in functions_all if (f.__code__.co_argcount==2))


functions_arithmetic = tuple(f for f in functions_all \
                                                if all(((T <= ⲈUɴ or T <= ⲈLᴛ) \
                                                and not issubclass(T, (ⲈCᴛ, ⲈIᴛ))) for T in f.__annotations__.values()))
functions_bool_out = tuple(f for f in functions_all if (f.__annotations__["return"] == Ⲉǃǃ))
functions_container = tuple(f for f in functions_all \
                                                if (any(((ⲈCᴛ|ⲈIᴛ)>=T) for T in f.__annotations__.values())))
functions_setops = tuple(f for f in functions_all \
                                                if (any((ⲈSᴘ>=T) for T in f.__annotations__.values())))
functions_latticeops = tuple(f for f in functions_all \
                                                if (all((ⲈLᴛ>=T) and not (ⲈSᴘ>=T) for T in f.__annotations__.values())))

#print(list(map(_attrgetter("__name__"), functions_all)), 
#list(map(_attrgetter("__name__"), functions_arithmetic)), 
#(list(map(_attrgetter("__name__"), functions_bool_out))), 
#(list(map(_attrgetter("__name__"), functions_container))), 
#(list(map(_attrgetter("__name__"), functions_setops))), 
#(list(map(_attrgetter("__name__"), functions_latticeops))), 
#sep="\n\n")

