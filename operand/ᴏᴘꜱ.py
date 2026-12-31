
from _typing import _idfunc
from _collections import _tuplegetter, defaultdict
import builtins, operator, math, cmath
from operator import (
    attrgetter, itemgetter, methodcaller, 
    is_ as operatorꓸ__is__, __eq__ as operatorꓸ__eq__, __call__ as operatorꓸ__call__, 
    )
from math import  floor, ceil, trunc, nan
from itertools import chain

from ..abcd import *
from ..futilities.aliases import (
    method, function, mappingproxy, SimpleNamespace, 
    )
from ..futilities.miscellaneous_debris import (
    _ꜱᴛʀ, _ʟɪꜱᴛ, sovereign, 
    copy_function, edit_function, rename_function, 
    hashproperty, classproperty, 
    get_func, 
    )
from ..futilities.nestindextensions import (
    _get_nested_utils_typed, 
    nested_iterable, nested_indices, stringify_indices, 
    tuplify, replaceitems, 
    )
from ..futilities.syntax_tricks import ǂ, infix, quiktyp, fprint, argskwargs
from ..futilities import functions as fc
from . import ᴋᴇʀɴ, ᴅᴀᴛᴀ
from .ᴋᴇʀɴ import *
from .ᴅᴀᴛᴀ import op_data_refꓸcsvꓽꓽLOAD, op_data_ref_sundered, _op_data_fields_annotated, dictform



__all__ = []
ꓸꓸinternꓸꓸ = method(ᴋᴇʀɴ.ꓸꓸinternalizeꓸꓸ, __all__)
ꓸꓸinternedꓸꓸ = ꓸꓸinternꓸꓸ()

ꓽtupleꓸ__new__ = tuple.__new__

ꓽstrꓸ__new__ = str.__new__
ꓽstrꓸ__getitem__ = str.__getitem__
ꓽstrꓸisidentifier = str.isidentifier


inf = math.inf



@ꓸꓸinternedꓸꓸ
@sovereign(base=str, inheritable=False, ignore_from_cls_namespace=True)
class fstring(str):
    __slots__ = ("__dict__",)
    __dict__: SimpleNamespace
    
    format: function | type(''.format) = property(attrgetter("__dict__.format"))
    
    __self__: str = property(attrgetter("format.__self__"))
    
    _instances: dict = {}
    def __new__(cls, string: str, /, formatter: function=None):
        if existing := cls._instances.get(string):  return existing
        self = ꓽstrꓸ__new__(cls, string)
        self.__dict__ = SimpleNamespace()
        if (formatter is None):
            self.format = str.format.__get__(self, cls)
        else:
            if (type(formatter) is function):
                formatter.__self__ = self
                formatter.format = formatter
            self.format = formatter
        cls._instances[string] = self
        return self




def proxyunarymethod(sundername: str|function, dundername: str=None, n_ary: bool=False, sunder_as_attribute: bool=False, **kwargs):
    if isinstance(sundername, opjoint):
        ˍᴏᴘˍ = sundername._opjoin_
        sundername = sundername.name or sundername
    elif (type(sundername) is not str):
        ˍᴏᴘˍ = get_func(sundername)
        sundername = get_name(ˍᴏᴘˍ)
        if (sundername is Undefined):
            sundername = get_name_ext(ˍᴏᴘˍ)
    else:
        ˍᴏᴘˍ = globals().get(sundername)
    
    if (dundername is None):
        dundername = f"__{sundername.strip('_')}__"
    
    if sunder_as_attribute:
        if n_ary:
            def ˍˍᴏᴘˍˍ(self, *args):  return self.ˍᴏᴘˍ(*args)
        else:
            def ˍˍᴏᴘˍˍ(self):  return self.ˍᴏᴘˍ()
    elif n_ary:
        def ˍˍᴏᴘˍˍ(self, *args):  return ˍᴏᴘˍ(self, *args)
    else:
        def ˍˍᴏᴘˍˍ(self):  return ˍᴏᴘˍ(self)
    
    rename_function(ˍˍᴏᴘˍˍ, dundername, \
                                alter_localnames=True, ˍᴏᴘˍ=sundername)
    return ˍˍᴏᴘˍˍ


def proxybinopmethod(sundername: str, dundername: str=None, include_reverse: bool=True, sunder_as_attribute: bool=False, **kwargs):
    if isinstance(sundername, opjoint):
        ˍᴏᴘˍ = sundername._opjoin_
        sundername = sundername.name or sundername
    elif (type(sundername) is not str):
        ˍᴏᴘˍ = get_func(sundername)
        sundername = get_name(ˍᴏᴘˍ)
        if (sundername is Undefined):
            sundername = get_name_ext(ˍᴏᴘˍ)
    else:
        ˍᴏᴘˍ = globals().get(sundername)
    
    if (dundername is None):
        dundername = f"__{sundername.strip('_')}__"
    
    if sunder_as_attribute:
        def ˍˍᴏᴘˍˍ(self, other):
            if self._op_eval_check(other):  return NotImplemented
            return self.ˍᴏᴘˍ(other)
    else:
        def ˍˍᴏᴘˍˍ(self, other):
            if self._op_eval_check(other):  return NotImplemented
            return ˍᴏᴘˍ(self, other)
    
    rename_function(ˍˍᴏᴘˍˍ, dundername, \
                                    alter_localnames=True, ˍᴏᴘˍ=sundername)
    if (not include_reverse):  return ˍˍᴏᴘˍˍ
    
    if sunder_as_attribute:
        def ˍˍʀᴏᴘˍˍ(self, other):  return type(self).ˍᴏᴘˍ(other, self)
    else:
        def ˍˍʀᴏᴘˍˍ(self, other):  return ˍᴏᴘˍ(other, self)
     
    rename_function(ˍˍʀᴏᴘˍˍ, "{0}r{1}{2}".format(*dundername.partition(dundername.strip('_'))), \
                                    alter_localnames=True, ˍᴏᴘˍ=sundername)
    return ˍˍᴏᴘˍˍ, ˍˍʀᴏᴘˍˍ



@ꓸꓸinternedꓸꓸ
class saferef(dict):
    "Bypasses hash errors for numpy compatability."
    __slots__ = ("dormant",)
    dormant: bool
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.dormant = False
    
    def get(self, key, default=None):
        if (self.dormant):  return default
        return dict.get(self, key, default)
    
    def __setitem__(self, key, value):
        if (self.dormant):  return
        return dict.__setitem__(self, key, value)
#        except TypeError:  return dict.__getitem__(self, hashify(key))


hashify = lambda x: (tuplify(x, item_wrapper=str) if isinstance(x, (tuple)) else str(x))



@ꓸꓸinternedꓸꓸ
def _opjoin_(op: str, *args, **kwargs):
    op = opjoint[op]
    key = op, *args
    if existing := optupl[key]:  return existing
    term = ꓽtupleꓸ__new__(optupl, (key))
    optupl._instances[key] = term
    return term
#optupl = None


mathꓸinf = float('inf')

@ꓸꓸinternedꓸꓸ
@sovereign(base=str, inheritable=False, ignore_from_cls_namespace=True)
class opjoint(_ꜱᴛʀ):
    __slots__ = ("ˍɴᴀᴍᴇ", "ˍꜰᴜɴᴄ", "ˍᴅᴏᴍꜱɪɢ", "ˍꜰᴏʀᴍᴀᴛ")
    ˍɴᴀᴍᴇ: ⲈCʜ
    #__slots__ = ("ˍꜰᴜɴᴄ", "ˍᴅᴏᴍꜱɪɢ")
    ˍꜰᴜɴᴄ: Ⲉƒx
    ˍᴅᴏᴍꜱɪɢ: ⲈSᴘ
    ˍꜰᴏʀᴍᴀᴛ: method
    
    symbol: ⲈCʜ = property(method(str.__new__, str), doc=\
                    "The literal symbol which should be an executable syntactic operator.")
    name: ⲈCʜ = property(attrgetter("ˍɴᴀᴍᴇ"), doc=\
                    "The name by which the op or its ._opjoin_() method is accessed within a namespace.")
    executable: Ⲉƒx = property(attrgetter("ˍꜰᴜɴᴄ"), doc=\
                    "The executable which should return the same object as the syntactic operator.")
    domsig: ⲈSᴘ = property(attrgetter("ˍᴅᴏᴍꜱɪɢ"), doc=\
                    "Domain/type annotations as an instance of abcd._ⲈƒxGenericAlias type.")
    
#    _sundername_ref: dict = {}
#    ˍɴᴀᴍᴇ: str = hashproperty(_sundername_ref, True, False)
#    
#    _formatter_ref: dict = {}
#    ˍꜰᴏʀᴍᴀᴛ: method = hashproperty(_formatter_ref, True, False)
    formatter:  method = property(attrgetter("ˍꜰᴏʀᴍᴀᴛ"))
    
    template: str = property(attrgetter("formatter.__self__"))
    sym: ⲈCʜ = symbol;    value: ⲈOʙ = executable;    domain: ⲈSᴘ = domsig;
    
    opdomains: tuple[tuple, ⲈSᴘ] = property(attrgetter("ˍᴅᴏᴍꜱɪɢ.__args__"))
    codomain: ⲈSᴘ = property(lambda self: self.opdomains[-1] if self.is_op(True) else self.domain)
    argdomains: ⲈSᴘ = property(lambda self: self.opdomains[:-1] if self.is_op(True) \
                                                                            else ((self.domain,) if self.is_var() else ()))
    
    def is_op(self, strict: bool=False):
        "Returns True if the symbol is an operator rather than an operand.  \n"\
        "If ‘strict’, only instances whose .domain is a _ⲈƒxGenericAlias object will return True."
        if (self in canonical_ops):  return True
        if strict:  return (type(self.domain) is _ⲈƒxGenericAlias)
        return True
    def is_bool_relation(self, strict: bool=False):
        "Returns True if .is_op() and has a boolean codomain.  "\
        "If ʻstrictʼ, union domains like (Auto|Ⲉǃǃ) donʼt count."
        if (self.domain is not Undefined):
            codomain = self.codomain
            if (not strict) and isinstance(codomain, ABCD_UnionSet):
                return (Ⲉǃǃ <= codomain)
            return (codomain <= Ⲉǃǃ)
        return False
    
    def is_valid_identifier(self):
        "Returns True if the symbolʼs string is a bindable python identifier."
        return (ꓽstrꓸisidentifier(self) and (not ꓽstrꓸ__getitem__(self, 0).isnumeric()))
    
    def get_nin(self):
        "Returns the arity of an operator symbol, or for operands, returns 1 for vars and 0 for consts."
        domain = self.domain
        if (type(domain) is not _ⲈƒxGenericAlias):  return mathꓸinf
        argdomains = self.argdomains
        return mathꓸinf if (... in argdomains) else len(argdomains)
    nin: int = property(lru_cacheᐩᐩ(get_nin))
    
    _op_decomposition_ref: dict = {}
    op_decompositiion: tuple|None = property(_op_decomposition_ref.get,  doc=\
                "The base operator and bound operands that compose a compound op.")
    
#    
    _opjoin_: function = _opjoin_
    
    _precedence_ref: dict[str, int] = defaultdict(lambda: 0)
    _ops_precedences_canonical: dict = {
        0: ("",),     1: ("(, )", "[, ]", "{:,}", "{,}", ),     2: ("[]", "()", ".",),     3: ("await ",), 
        4: ("**",),     5: ("+", "-", "~", ),     6: ("*", "@", "/", "//", "%"),     7: (" + ", " - ", ), 
        8: ("<<", ">>",),     9: ("&", ),     10: ("^", ),     11: ("|", ), 
        12: ("<", "<=", ">", ">=", "!=", "==", " in ", " not in ", " is ", " is not ",), 
        13: ("not ",),     14: (" and ",),     15: (" or ",),     16: (" if else ",), 
        17: ("lambda : ",),     18: (", ",),     19: ("yield ", ), 
        20: ("=", ":=", "[]=", ".=", "**=", "*=", "@=", "/=", "//=", "%=", "+=", "-=", "<<=", ">>=", "&=", "^=", "|="), 
    }
    _ops_precedences_canonical[None] \
        = tuple(chain.from_iterable(_ops_precedences_canonical.values()))
    precedence: int = hashproperty(_precedence_ref, False, False, doc=\
                "The evaluation order according to python syntax rules; canonically an int in range(0, 21), sometimes set to -1 or 21 for emphasis.")
    
    op_eval_priority: int = 10
    
    _instances: dict = {}
    _instances_named: dict = {}
    __class_getitem__ = staticmethod(_instances.get)
    def __new__(cls, opsym: str, func: Ⲉƒx=Undefined, domain: _ⲈƒxGenericAlias=Ⲉƒx, template: str=None, precedence: int=None):
        if existing := cls[opsym]:  return existing
        self = ꓽstrꓸ__new__(cls, opsym)
        self.ˍɴᴀᴍᴇ = None
        self.ˍꜰᴜɴᴄ = func
        self.ˍᴅᴏᴍꜱɪɢ = domain
        if (template is None):
            template = opsyms_formatter_ref_literal.get(opsym, None)
            if (template is None):
                template = _expressionstring_get_op_template(self, self.nin).format
            else:
                template = template.format
        self.ˍꜰᴏʀᴍᴀᴛ = template
        if (opsym in cls._ops_precedences_canonical[None]):
            for k, v in cls._ops_precedences_canonical.items():
                if (opsym in v):
                    precedence = k
                    break
        if (precedence is not None):
            cls._precedence_ref[self] = precedence
        cls._instances[opsym] = self
        return self
    
    __call__: Ⲉƒx = _opjoin_
    
    def __set_name__(self, owner: type, name: str):
        if (self.name is None):
            self.ˍɴᴀᴍᴇ = name
        #else:
            #print(self.name, vars())
        __class__.__set_name__.__globals__[name] = self.__get__(None, None)
        __class__._instances_named[name] = self
    
    def __get__(self, instance: object, owner: type):
        if (owner is None):  return self._opjoin_
        if (instance is None):  return self
        return memmethod(self._opjoin_, instance)
    
    def __repr__(self):
        sym = self.sym
        var0 = self.__class_getitem__(sym)
        if (var0 is self):  return f"opjoint[{sym!r}]"
        return f"opjoint[{sym!r}][{self.domain}]"
    __str__ = str.__str__
    
    __hash__ = str.__hash__
    
    def __iter__(self):  yield self.symbol
    def __len__(self):  return 1
    
    def __contains__(self, other):  return (self == other)
    
    def __bool__(self):  return True
    
    def join(op, iterable: tuple[str]):  return str.join(op, iterable)
    def format(op, *args, outer_prec: int=None, **kwargs):
        T = type(op)
        #print(f"    ({T.__name__})({op!r}) % {args} @ {outer_prec}")
        if (T is not __class__):
            if (T is not optupl):  return str(op)
            op, args = op.opꓹargs
        #print(f"        ==> ({type(op).__name__})({op!r}) % {args} @ {outer_prec}")
        prec = op.precedence
        strf = __class__.format
        string = op.formatter(*(strf(x, outer_prec=prec) for x in args))
        #print(f"        ==>     ==> ({type(op).__name__})({op!r}) % {args} @ {outer_prec}")
        if should_parenthesize(prec, outer_prec):  return f"({string})"
        return string
    #format = formatter




_n_ary_expression_templates = ["".format] + [
    "{0}".join(str({i}) for i in range(1, j+1)).format \
    for j in range(32)]
_n_ary_expression_templates[1] = "{0}".format
_n_ary_expression_templates[2] = "{0}{1}"
ꓸꓸinternꓸꓸ("_n_ary_expression_templates")
_curly_intsets = tuple({i} for i in range(32))

@ꓸꓸinternedꓸꓸ
@lru_cacheᐩᐩ(maxsize=256, typed=False)
def _expressionstring_get_op_template(op: str, nargs: int):
    "Helper for the “ʻexpression_string()” function."
    #if ǁꜰᴍᴛǁ := opsyms_formatter_ref_symbolic.get(op):
    #    if (op.nin is None) or (op.nin == nargs):  return ǁꜰᴍᴛǁ
    
    if (op == "[]"):
        if (nargs == 2):  return "{0}[{1}]"
        return ("{0}" + ''.join(f'[{{{i+1}}}]' for i in range(nargs)))
    if (op == "()"):
        ǁꜰᴍᴛǁ = (lambda f, *xyz: f"{f}({', '.join(map(str, xyz))})")
        ǁꜰᴍᴛǁ.__self__ = f"""lambda f, *xyz: f'{{f}}({{", ".join(map(str, xyz))}})'"""
        ǁꜰᴍᴛǁ.format = ǁꜰᴍᴛǁ
        return ǁꜰᴍᴛǁ
    elif (op.is_valid_identifier()):
        ǁᴏᴘǁ = op.sym
        fnin = op.nin
        if (fnin == 1):  return f"{ǁᴏᴘǁ}({{0[0]}})"
        if (fnin == 2):  return f"{ǁᴏᴘǁ}({{0}}, {{1}})"
        ǁꜰᴍᴛǁ = (lambda *xyz: f"{ǁᴏᴘǁ}({', '.join(map(str, xyz))})")
        ǁꜰᴍᴛǁ.__self__ = f'(lambda *xyz: f"{ǁᴏᴘǁ}({{', '.join(map(str, xyz))}})")'
        ǁꜰᴍᴛǁ.format = ǁꜰᴍᴛǁ
        return ǁꜰᴍᴛǁ
    if (op == " if else "):  return "{1} if {0} else {2}"
    nospaces = (nargs < 2) or (op in ("[]", "()", ".", "**", "*", " + ", " - ")) or str.__contains__(op, " ")
    if (nargs == 2):
        if (op == " in ") or (op == " not in "):
            return (f"{{1}}{op}{{0}}" if nospaces else f"{{1}} {op} {{0}}")
        return (f"{{0}}{op}{{1}}" if nospaces else f"{{0}} {op} {{1}}")
    _is_attrget_op = (str.startswith(op, ".") and str.removeprefix(op, '.').isidentifier())
    if (not nargs):
        if (op != ", "):  return str(op)
    elif (nargs == 1):
        if _is_attrget_op or (op in (";", "**-1")):  return f"{{0}}{op}"
        if (op == ", "):  return "({0},)"
    #elif _is_attrget_op:  return f"({', '.join(map(f'{{}}{op}', self[1:]))})"
    if (not nospaces):
        op = f' {op} '
    if (nargs == mathꓸinf):
        ǁꜰᴍᴛǁ = (lambda *xyz: ʻʻfmt_jointˮ(ǁᴏᴘǁ, *xyz))
        ǁꜰᴍᴛǁ.format = ǁꜰᴍᴛǁ
        return ǁꜰᴍᴛǁ
    fstring = _n_ary_expression_templates[(nargs+1)](op, *_curly_intsets[:nargs])
    #if (op not in ("()", ".", "[]")) and (length > 2):  return f"({fstring})"
    return fstring

@ꓸꓸinternedꓸꓸ
def should_parenthesize(prec: int, outer_prec: int=None):
    "Helper for the “ʻexpression_string()” function."
    return (outer_prec is not None) \
    and (prec > 3) \
    and ((outer_prec == 12) \
        or (prec == 13) \
        or (prec >= outer_prec))
    'if (prec == 13):  return True'
    'return (prec > 3) and (prec >= outer_prec)'



#@ꓸꓸinternedꓸꓸ
#def expression_string(item: tuple, outer_op: int=None, strf: Ⲉƒx[[...], str]=str, 
#*, mode: str=None):
#    """
#    Formats an expression such that eval(<string>) should return the same object.
#    
#    Valid entries for ‘mode’ parameter:
#        'symbolic' (default)
#            Returns a string that eval will turn back into an expression object.  Turns 
#            keyword operators into infixes (' or ' becomes '|or|', etc.) to preserve structure.
#        'literal'
#            Returns a string as close to actual python syntax as possible.  This means things 
#            like _OR_(str['x'], stry['y']) will be formatted to (x or y) and evaluate to x.
#    
#    """
#    
#    if (mode is None) or (mode == "symbolic"):
#        frefꓸget = opsyms_formatter_ref_symbolic.get
#    elif (mode == "literal"):
#        frefꓸget = opsyms_formatter_ref_literal.get
#    else:  raise ValueError("unrecognized mode: %r" % mode)
#    
#    string = _expression_string(item, outer_op, strf, frefꓸget)
#    if (outer_op is not None) and should_parenthesize(item, outer_op):  return f"({string})"
#    return string

#@lru_cacheᐩᐩ(maxsize=2048, typed=False)
#def _expression_string(item: tuple, outer_op: int, strf: Ⲉƒx[[...], str], frefꓸget: type({}.get)):
#    if isinstance(item, optupl):
#        op, *args = item
#        
#        prec = get_op_precedence(op)
#        if (strf is None):
#            strf = lambda x: _expression_string(x, prec, None, frefꓸget)
#        
#        _strf = lambda x: _expression_string(x, prec, strf, frefꓸget)
#        args = [(f"({_strf(x)})" if should_parenthesize(x, prec) else _strf(x)) for x in args]
#         
#        nargs = len(args)
#        if fmt := (op is None) or (op.nin == nargs):
#            fmt = frefꓸget(op)
#            if (fmt is None) or 1:
#                print(f'❗{op, args = }')
#            fmt = fmt.format
#        if (not fmt):
#            fmt = _expressionstring_get_op_template(op, nargs).format
#        #print(fmt.__self__)
#        string = fmt(*map(_strf, args))
#        
#    else:
#        string = (strf or str)(item)
#    
#    #    print(f"    {str.__new__(str, op) = !r}")
#    #    print(f"    {tuplify(args, item_wrapper=Sᴛʀꓸ_νᕯᒾ) = }")
#        
#    print(f"    {string = }")
#    
#    if (outer_op is not None) and should_parenthesize(item, outer_op):  return f"({string})"
#    return string

#Sᴛʀꓸ_νᕯᒾ = method(str.__new__, str)





#print("_op_data_fields_annotated =", *(_op_data_fields_annotated), sep=", ")
_op_data_fields_annotated = (
    'sunder', 'opsym', 'nin',     # ( A ))):  Symbolic implementation
    'precedence', 'formst',        # ( B ))):  String representation
    'func', 'signature',              # ( C ))):  Algebraic implementation
    'dunders', 'aliases',            # ( D ))):  Python interpreter access
    'decomposition',                # ( E ))):  Algebraic & Python structural heirarchy
    )
'''
"""
|  →  'Dunder Ref':  maps dunders to opsyms (operators/funcs/delimiters) & vice-versa
|  |  →  'Opsyms Canonical':  defining set for [↙↙] core sundermethods
|  |  |  +  'Core Symbolic Sundermethods' (no need for opstr; only sym tokens)
|  |  |  |  +  'Associated Dunder Proxies'
|  →  'Formstrs Ref(s)':  maps opsyms to format string templates
|  |  +  'Ops precedences Ref':  maps opsyms to syntax evaluation order for parenthesis
| ͱͱͱ  'Opstr Instances':  opstr(opsym: str,  value _or_func: object,  domain_specs: abstract)
"""
↖ ↗ ↘ ↙
_ꤷꤶꤷ_=dict(  sunder: '_ꤷꤶꤷ_',        opsym: '/ꤶ/',                nin: 2,
                    precedence: 6,        formst: '{2}{0}{1}',
                    func: fcꓽ.root_,       signature: Ⲉƒx[[ⲈCɴ, ⲈCɴ], Auto],ꓽꓽprec, ꓽꓽformst, ꓽꓽfunc, ꓽꓽsignature
                    dunders: [],            aliases: ['root', '_root_'],
                    decomposition: ('._mulinv_().__rpow__',),
    ),
'''


#dunder_ref = {}    # dunder: [func, nin, op, name]
#ops_dunders_ref = {}    # op: [func, nin, dunder, name]
op_data_map_complete = {k: {} for k in _op_data_fields_annotated}
#op_data_map_complete["nin"] = {inf: [], 0
canonical_ops = {}

def ʻʻfmt_jointˮ(op: str, *xyz: object):
    return (f"{op}{xyz[0]}," if (len(xyz)==1) else f"{op.join(map(str, xyz))}")
def ʻʻfmt_startupleˮ(*xyz: object): return (f"{xyz[0]}," if (len(xyz)==1) else f"{', '.join(map(str, xyz))}")
def ʻʻfmt_callˮ(f: object, *xyz: object): return f"{f}({', '.join(map(str, xyz))})"
ʻʻfmt_jointˮ.__self__ = '(ˮˮˮ)'
ʻʻfmt_startupleˮ.__self__ = '(,,,)'
ʻʻfmt_callˮ.__self__ = 'ƒ(,,,)'
ʻʻfmt_jointˮ.format = ʻʻfmt_jointˮ
ʻʻfmt_startupleˮ.format = ʻʻfmt_startupleˮ
ʻʻfmt_callˮ.format = ʻʻfmt_callˮ


opsyms_formatter_ref_literal: dict[str] = {
    ", ":    ʻʻfmt_startupleˮ, 
    "()":    ʻʻfmt_callˮ, 
    }
opsyms_formatter_ref_symbolic: dict[str] = opsyms_formatter_ref_literal.copy()

ops_precedences: dict[str, int] = opjoint._precedence_ref


#ᐠⁿ = quiktyp('ᵗᶜʰ', base=str, truediv=lambda p,q: f'{p}{q}')("\\\n    ")

_itemget_ꓼꓼsunderꓹꓼꓼopsymꓹꓼꓼninꓹꓼꓼdunders = itemgetterᐩᐩ("sunder", "opsym", "nin", "dunders")
_itemget_ꓼꓼprecꓹꓼꓼformstꓹꓼꓼfuncꓹꓼꓼsignature = itemgetterᐩᐩ("precedence", "formst", "func", "signature")

ꓼꓼsunder = ꓼꓼopsym = ꓼꓼnin = ꓼꓼdunders = ꓼꓼprec = ꓼꓼformst \
    = ꓼꓼfunc = ꓼꓼsignature = ꓼꓼaliases = ꓼꓼdecomp \
        = ꓼꓼitemsꓼꓼ = None
for ꓼꓼitemsꓼꓼ in op_data_ref_sundered.values():
    ꓼꓼsunder, ꓼꓼopsym, ꓼꓼnin, ꓼꓼdunders \
            = _itemget_ꓼꓼsunderꓹꓼꓼopsymꓹꓼꓼninꓹꓼꓼdunders(ꓼꓼitemsꓼꓼ)
    ꓼꓼprec, ꓼꓼformst, ꓼꓼfunc, ꓼꓼsignature \
            = _itemget_ꓼꓼprecꓹꓼꓼformstꓹꓼꓼfuncꓹꓼꓼsignature(ꓼꓼitemsꓼꓼ)
    ꓼꓼaliases = ꓼꓼitemsꓼꓼ["aliases"]
    ꓼꓼdecomp = ꓼꓼitemsꓼꓼ["decomposition"]
    
    
    if ("NOTIMPLEMENTED" not in ꓼꓼformst):
        #print([ꓼꓼopsym, ꓼꓼformst])
        opformst = ꓼꓼformst.format(ꓼꓼopsym, *[{i} for i in range(ꓼꓼnin)])
        opsyms_formatter_ref_symbolic[ꓼꓼopsym] = \
        opsyms_formatter_ref_literal[ꓼꓼopsym] = opformst
    
        if alias_of := (not str.isascii(ꓼꓼopsym)) \
        and [k for k in filter(op_data_ref_sundered.__contains__, ꓼꓼaliases)]:
            alias, = alias_of
            opsyms_formatter_ref_symbolic[op_data_ref_sundered[alias]['opsym']] = opformst
    
    ops_precedences.setdefault(ꓼꓼopsym, ꓼꓼprec)

del ꓼꓼsunder, ꓼꓼopsym, ꓼꓼnin, ꓼꓼdunders, ꓼꓼprec, ꓼꓼformst, ꓼꓼfunc, ꓼꓼsignature, ꓼꓼaliases, ꓼꓼdecomp
del _itemget_ꓼꓼprecꓹꓼꓼformstꓹꓼꓼfuncꓹꓼꓼsignature, _itemget_ꓼꓼsunderꓹꓼꓼopsymꓹꓼꓼninꓹꓼꓼdunders

semicanonical_ops: dict = {k:... for k in ops_precedences if (k not in canonical_ops) and (k.removeprefix('.').removesuffix("()").isidentifier())}

noncanonical_ops: dict = {k:... for k in ops_precedences if (k not in canonical_ops) and k.endswith('=')}

canonical_ops_inclusive = canonical_ops | semicanonical_ops

ꓸꓸinternꓸꓸ('canonical_ops', 'semicanonical_ops', 'canonical_ops_inclusive', 'noncanonical_ops')
ꓸꓸinternꓸꓸ('ops_precedences')





def ˉⵌꜰᴜᴛᴜʀᴇˍᴇxᴛᴇɴᴅᴇᴅˍᴏᴘꜱⵌˉ():
    
#      "sunder"⟌"opsym"⟌"nin"⟌"precedence"⟌"formst"⟌"func"⟌"signature"⟌"dunders"⟌"aliases"⟌"decomposition"
#    "_incr_"⟌"+1"⟌"1"⟌"5"⟌"{1}{0}"⟌"incr_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_ꓽᐩᐩꓽ_', '+ᐩ']"⟌"[' + ', 1]"
#    "_decr_"⟌"-1"⟌"1"⟌"5"⟌"{1}{0}"⟌"decr_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_ꓽᐨᐨꓽ_', '-ᐨ']"⟌"[' - ', 1]"
#    "_double_"⟌"*2"⟌"1"⟌"5"⟌"{1}{0}"⟌"double_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"()"⟌"['*', 2]"
#    "_halve_"⟌"/2"⟌"1"⟌"5"⟌"{1}{0}"⟌"halve_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['*.5']"⟌"['/', 2]"
#    "_sqr_"⟌"**2"⟌"1"⟌"4"⟌"{1}{0}"⟌"sqr_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_ᣔᒾꓽ_', '^ᒾ']"⟌"['**', 2]"
#    "_sqrt_"⟌"**.5"⟌"1"⟌"4"⟌"{0}{1}"⟌"sqrt_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_ꓽᒾꤶꤷ_', 'ᒾꤶ/']"⟌"[2, '/ꤶ/']"
#    "_log2_"⟌"log2"⟌"1"⟌"2"⟌"{0}({1})"⟌"log2_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"()"⟌"['log', 2]"
#    "_exp2_"⟌"2**"⟌"1"⟌"4"⟌"{0}{1}"⟌"exp2_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"()"⟌"[2, '**']"
#    "_sign_"⟌"sign"⟌"1"⟌"2"⟌"{0}({1})"⟌"sign_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"()"⟌"['()', 'fcꓽꓽsign_']"
#    "_phase_"⟌"phase"⟌"1"⟌"5"⟌"{0}({1})"⟌"phase_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_ꓽⲇⱷꓽ_', '*ⲇⱷ', '<ⱷ']"⟌"['()', 'fcꓽꓽphase_']"
#    "_conj_"⟌"conj"⟌"1"⟌"2"⟌"{0}({1})"⟌"conjugate_"⟌"[[ⲈUɴ], Auto]"⟌"['conjugate']"⟌"()"⟌"['.', 'conjugate', '()']"
#    
#    "_ꓽᐩᐩꓽ_"⟌"+ᐩ"⟌"1"⟌"5"⟌"{1}{0}"⟌"incr_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_incr_', '+1']"⟌"[' + ', 1]"
#    "_ꓽᐨᐨꓽ_"⟌"-ᐨ"⟌"1"⟌"5"⟌"{1}{0}"⟌"decr_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_prec_', '-1']"⟌"[' - ', 1]"
#    "_ᣔᒾꓽ_"⟌"^ᒾ"⟌"1"⟌"10"⟌"{1}{0}"⟌"sqr_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_sqr_', '**2']"⟌"['**', 2]"
#    "_ꓽᒾꤶꤷ_"⟌"ᒾꤶ/"⟌"1"⟌"6"⟌"{0}{1}"⟌"sqrt_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_sqrt_', '**.5']"⟌"[2, '/ꤶ/']"
#    "_ꓽⱷⲇꓽ_"⟌"<ⱷ"⟌"1"⟌"12"⟌"{1}{0}"⟌"phase_"⟌"[[ⲈUɴ], Auto]"⟌"()"⟌"['_phase_', 'phase']"⟌"['()', 'fcꓽꓽphase_']"
    #    ᱼᕀ    ᱼ1    ᕀ1    ᐨ1    ᐩ1
    #    ᱼᕀ    x-ᱼ    x-ᕀ    x+ᕀ    x-ᐨ    x+ᐩ
    #    ᱼᕀ    ᱼ-x    ᕀ-x    ᕀ+x    ᐨ-x    ᐩ+x
    #           Ⳛⲫ    ʻ͞-z
    "\
        sign    csign    phase    \
        +1    -1    *2    /2    **2    **.5    log2    2**    \
        sum    prod    min    max    mean    \
        !|    !&    !^        →    !→    ←    !←    \
        not-or    not-and    \
        .index()    .count()    \
    "
    
    #for _k, _v in canonical_ops_inclusive.items():
#    if (_k in ops_precedences):  continue
#    if _k.isidentifier():
#        ops_precedences[_k] = ops_precedences["()"]
#    elif (_k.startswith(".") and _k.removeprefix(".").isidentifier()):
#        ops_precedences[_k] = ops_precedences["."]
#    elif (_k.startswith("|") or _k.endswith("|")) and (_k.replace("|", "").isidentifier()):
#        ops_precedences[_k] = ops_precedences["|"]
#    else:
#        print(f"\n    ⟨ ! ! ! ⟩  Couldnʼt find base op for ❲ {_k!r} ❳  ⟨ ! ! ! ⟩    \n")

#del _k, _v, _w

#opsyms_formatter_ref_literal = opsyms_formatter_ref
#opsyms_formatter_ref = \
#opsyms_formatter_ref_symbolic \
#    = opsyms_formatter_ref_literal | {k: v.format for k, v in {
#          "not ":    "ɴᴏᴛ|{0}",           "bool":    "ǃǃ|{0}",  
#             "==":    "{0}|ꘌꘌ|{1}",                "!=":    "{0}|ǃꘌ|{1}",
#          " is ":    "{0} |ɪꜱ| {1}",      " is not ":    "{0} |ɪꜱ᯳ɴᴏᴛ| {1}",
#          " or ":    "{0} |ᴏʀ| {1}",         " and ":    "{0} |ᴀɴᴅ| {1}",
#          " in ":    "{1} |ɪɴ| {0}",      " not in ":    "{1} |ɴᴏᴛ᯳ɪɴ| {0}",
#     " if else ":    "{1}|ɪꜰ|{0}|ᴇʟꜱᴇ|{2}",
#}.items()}

opsyms_formatter_ref: dict[str] = opsyms_formatter_ref_symbolic

ꓸꓸinternꓸꓸ('opsyms_formatter_ref_symbolic', 'opsyms_formatter_ref_literal', )
ꓸꓸinternꓸꓸ('opsyms_formatter_ref')









class _temporary_getsethack_namespace_:
    " ⟨ ❲    Canonical Ops    ❳ ⟩ "
    
    def _sunder_op(name: str):
        data = op_data_ref_sundered[name]
        opsym, func, domsig = itemgetter("opsym", "func", "signature")(data)
        return opjoint(opsym, func, domsig)
    
    _call_ = _sunder_op("_call_")
    _getattr_ = _sunder_op("_getattr_")
    _getitem_ = _sunder_op("_getitem_")

    _ꓽͱǀ_ = _sunder_op("_ꓽͱǀ_")
    _ǀꕺǀ_ = _sunder_op("_ǀꕺǀ_")
    _ꓽⲳǀ_ = _sunder_op("_ꓽⲳǀ_")
    _ǀꔷǀ_ = _sunder_op("_ǀꔷǀ_")

    _ident_ = _sunder_op("_ident_")
    _startuple_ = _sunder_op("_startuple_")

    _invert_ = _sunder_op("_invert_")
    _pos_ = _sunder_op("_pos_")
    _neg_ = _sunder_op("_neg_")
    _mulinv_ = _sunder_op("_mulinv_")

    _in_ = _sunder_op("_in_")
    _not_in_ = _sunder_op("_not_in_")
#    _contains_ = _sunder_op("#    _contains_")
#    _not_contains_ = _sunder_op("#    _not_contains_")
    _is_ = _sunder_op("_is_")
    _is_not_ = _sunder_op("_is_not_")
    _OR_ = _sunder_op("_OR_")
    _AND_ = _sunder_op("_AND_")
    _if_else_ = _sunder_op("_if_else_")

    _eq_ = _sunder_op("_eq_")
    _ne_ = _sunder_op("_ne_")
    _lt_ = _sunder_op("_lt_")
    _gt_ = _sunder_op("_gt_")
    _le_ = _sunder_op("_le_")
    _ge_ = _sunder_op("_ge_")

    _or_ = _sunder_op("_or_")
    _and_ = _sunder_op("_and_")
    _xor_ = _sunder_op("_xor_")
    _lshift_ = _sunder_op("_lshift_")
    _rshift_ = _sunder_op("_rshift_")
    _matmul_ = _sunder_op("_matmul_")
    _floordiv_ = _sunder_op("_floordiv_")
    _mod_ = _sunder_op("_mod_")
    _add_ = _sunder_op("_add_")
    _sub_ = _sunder_op("_sub_")
    _mul_ = _sunder_op("_mul_")
    _truediv_ = _sunder_op("_truediv_")
    _pow_ = _sunder_op("_pow_")

    " ⟨ ❲    Semi-Canonical Ops    ❳ ⟩ "

    _get_real_ = _sunder_op("_get_real_")
    _get_imag_ = _sunder_op("_get_imag_")
    _get_numerator_ = _sunder_op("_get_numerator_")
    _get_denominator_ = _sunder_op("_get_denominator_")

    _iter_ = _sunder_op("_iter_")
    _len_ = _sunder_op("_len_")

    _bool_ = _sunder_op("_bool_")
    _not_ = _sunder_op("_not_")
    _abs_ = _sunder_op("_abs_")
    _floor_ = _sunder_op("_floor_")
    _ceil_ = _sunder_op("_ceil_")
    _trunc_ = _sunder_op("_trunc_")
    _round_ = _sunder_op("_round_")

    _exp_ = _sunder_op("_exp_")
    _ln_ = _sunder_op("_ln_")
    _root_ = _sunder_op("_root_")
    _log_ = _sunder_op("_log_")

    _sign_ = _sunder_op("_sign_")
    _phase_ = _sunder_op("_phase_")
    
    " #  ❲  ɪɴꜰɪx ᴀʟɪᴀꜱᴇꜱ ꜰᴏʀ ʙᴏᴏʟᴇᴀɴ ᴀɴᴅ ʟᴀᴢʏ ᴏᴘꜱ  ❳ # "

    _ɴᴏᴛǀ_ = _sunder_op("_ɴᴏᴛǀ_")
    _ǃǃǀ_ = _sunder_op("_ǃǃǀ_")
    _ǀɪɴǀ_ = _sunder_op("_ǀɪɴǀ_")
    _ǀɴᴏᴛ᯳ɪɴǀ_ = _sunder_op("_ǀɴᴏᴛ᯳ɪɴǀ_")
    _ǀɪꜱǀ_ = _sunder_op("_ǀɪꜱǀ_")
    _ǀɪꜱ᯳ɴᴏᴛǀ_ = _sunder_op("_ǀɪꜱ᯳ɴᴏᴛǀ_")
    _ǀᴏʀǀ_ = _sunder_op("_ǀᴏʀǀ_")
    _ǀᴀɴᴅǀ_ = _sunder_op("_ǀᴀɴᴅǀ_")
    _ǀɪꜰǀǀᴇʟꜱᴇǀ_ = _sunder_op("_ǀɪꜰǀǀᴇʟꜱᴇǀ_")
    _ǀꘌꘌǀ_ = _sunder_op("_ǀꘌꘌǀ_")
    _ǀǃꘌǀ_ = _sunder_op("_ǀǃꘌǀ_")
    _ꤷꤶꤷ_ = _sunder_op("_ꤷꤶꤷ_")
    _ꓽⲇⱷꓽ_ = _sunder_op("_ꓽⲇⱷꓽ_")
    _ꓽᐩꤷᱻꓽ_ = _sunder_op("_ꓽᐩꤷᱻꓽ_")
    _ǀꤶǀ_ = _ꤷꤶꤷ_
    
    _ge3_ = _sunder_op("_ge3_")
    _ǀꘌꘌꘌǀ_ = _sunder_op("_ǀꘌꘌꘌǀ_")
    
#    _call_ = opjoint("()", operator.call, op_data_ref_sundered["_call_"]["signature"])
#    _getattr_ = opjoint(".", builtins.getattr, op_data_ref_sundered["_getattr_"]["signature"])
#    _getitem_ = opjoint("[]", operator.getitem, op_data_ref_sundered["_getitem_"]["signature"])

#    _ꓽͱǀ_ = opjoint("ͱ|", Undefined, op_data_ref_sundered["_ꓽͱǀ_"]["signature"])
#    _ǀꕺǀ_ = opjoint("|ꕺ|", Undefined, op_data_ref_sundered["_ǀꕺǀ_"]["signature"])
#    _ꓽⲳǀ_ = opjoint("ⲳ|", Undefined, op_data_ref_sundered["_ꓽⲳǀ_"]["signature"])
#    _ǀꔷǀ_ = opjoint("|ꔷ|", Undefined, op_data_ref_sundered["_ǀꔷǀ_"]["signature"])

#    _ident_ = opjoint("", _idfunc, op_data_ref_sundered["_ident_"]["signature"])
#    _startuple_ = opjoint(", ", fc.startuple_, op_data_ref_sundered["_startuple_"]["signature"])

#    _invert_ = opjoint("~", operator.invert, op_data_ref_sundered["_invert_"]["signature"])
#    _pos_ = opjoint("+", operator.pos, op_data_ref_sundered["_pos_"]["signature"])
#    _neg_ = opjoint("-", operator.neg, op_data_ref_sundered["_neg_"]["signature"])
#    _mulinv_ = opjoint("1/", fc.mulinv_, op_data_ref_sundered["_mulinv_"]["signature"])

#    _in_ = opjoint(" in ", fc.in_, op_data_ref_sundered["_in_"]["signature"])
#    _not_in_ = opjoint(" not in ", fc.not_in_, op_data_ref_sundered["_not_in_"]["signature"])
#    _contains_ = opjoint(" in ", operator.contains, op_data_ref_sundered["#    _contains_"]["signature"])
#    _not_contains_ = opjoint(" not in ", fc.not_contains_, op_data_ref_sundered["#    _not_contains_"]["signature"])
#    _is_ = opjoint(" is ", operator.is_, op_data_ref_sundered["_is_"]["signature"])
#    _is_not_ = opjoint(" is not ", operator.is_not, op_data_ref_sundered["_is_not_"]["signature"])
#    _OR_ = opjoint(" or ", fc.OR_, op_data_ref_sundered["_OR_"]["signature"])
#    _AND_ = opjoint(" and ", fc.AND_, op_data_ref_sundered["_AND_"]["signature"])
#    _if_else_ = opjoint(" if else ", fc.if_else_, op_data_ref_sundered["_if_else_"]["signature"])

#    _eq_ = opjoint("==", operator.eq, op_data_ref_sundered["_eq_"]["signature"])
#    _ne_ = opjoint("!=", operator.ne, op_data_ref_sundered["_ne_"]["signature"])
#    _lt_ = opjoint("<", operator.lt, op_data_ref_sundered["_lt_"]["signature"])
#    _gt_ = opjoint(">", operator.gt, op_data_ref_sundered["_gt_"]["signature"])
#    _le_ = opjoint("<=", operator.le, op_data_ref_sundered["_le_"]["signature"])
#    _ge_ = opjoint(">=", operator.ge, op_data_ref_sundered["_ge_"]["signature"])

#    _or_ = opjoint("|", operator.or_, op_data_ref_sundered["_or_"]["signature"])
#    _and_ = opjoint("&", operator.and_, op_data_ref_sundered["_and_"]["signature"])
#    _xor_ = opjoint("^", operator.xor, op_data_ref_sundered["_xor_"]["signature"])
#    _lshift_ = opjoint("<<", operator.lshift, op_data_ref_sundered["_lshift_"]["signature"])
#    _rshift_ = opjoint(">>", operator.rshift, op_data_ref_sundered["_rshift_"]["signature"])
#    _matmul_ = opjoint("@", operator.matmul, op_data_ref_sundered["_matmul_"]["signature"])
#    _floordiv_ = opjoint("//", operator.floordiv, op_data_ref_sundered["_floordiv_"]["signature"])
#    _mod_ = opjoint("%", operator.mod, op_data_ref_sundered["_mod_"]["signature"])
#    _add_ = opjoint(" + ", operator.add, op_data_ref_sundered["_add_"]["signature"])
#    _sub_ = opjoint(" - ", operator.sub, op_data_ref_sundered["_sub_"]["signature"])
#    _mul_ = opjoint("*", operator.mul, op_data_ref_sundered["_mul_"]["signature"])
#    _truediv_ = opjoint("/", operator.truediv, op_data_ref_sundered["_truediv_"]["signature"])
#    _pow_ = opjoint("**", builtins.pow, op_data_ref_sundered["_pow_"]["signature"])

#    " ⟨ ❲    Semi-Canonical Ops    ❳ ⟩ "

#    _get_real_ = opjoint(".real", attrgetter('real'), op_data_ref_sundered["_get_real_"]["signature"])
#    _get_imag_ = opjoint(".imag", attrgetter('imag'), op_data_ref_sundered["_get_imag_"]["signature"])
#    _get_numerator_ = opjoint(".numerator", attrgetter('numerator'), op_data_ref_sundered["_get_numerator_"]["signature"])
#    _get_denominator_ = opjoint(".denominator", attrgetter('denominator'), op_data_ref_sundered["_get_denominator_"]["signature"])

#    _iter_ = opjoint("iter", builtins.iter, op_data_ref_sundered["_iter_"]["signature"])
#    _len_ = opjoint("len", builtins.len, op_data_ref_sundered["_len_"]["signature"])

#    _bool_ = opjoint("bool", operator.truth, op_data_ref_sundered["_bool_"]["signature"])
#    _not_ = opjoint("not ", operator.not_, op_data_ref_sundered["_not_"]["signature"])
#    _abs_ = opjoint("abs", builtins.abs, op_data_ref_sundered["_abs_"]["signature"])
#    _floor_ = opjoint("floor", math.floor, op_data_ref_sundered["_floor_"]["signature"])
#    _ceil_ = opjoint("ceil", math.ceil, op_data_ref_sundered["_ceil_"]["signature"])
#    _trunc_ = opjoint("trunc", math.trunc, op_data_ref_sundered["_trunc_"]["signature"])
#    _round_ = opjoint("round", builtins.round, op_data_ref_sundered["_round_"]["signature"])

#    _exp_ = opjoint("exp", fc.exp_, op_data_ref_sundered["_exp_"]["signature"])
#    _ln_ = opjoint("ln", fc.ln_, op_data_ref_sundered["_ln_"]["signature"])
#    _root_ = opjoint("root", fc.root_, op_data_ref_sundered["_root_"]["signature"])
#    _log_ = opjoint("log", fc.log_, op_data_ref_sundered["_log_"]["signature"])

#    " #  ❲  ɪɴꜰɪx ᴀʟɪᴀꜱᴇꜱ ꜰᴏʀ ʙᴏᴏʟᴇᴀɴ ᴀɴᴅ ʟᴀᴢʏ ᴏᴘꜱ  ❳ # "

#    _ɴᴏᴛǀ_ = opjoint("ɴᴏᴛ|", operator.not_, op_data_ref_sundered["_ɴᴏᴛǀ_"]["signature"])
#    _ǃǃǀ_ = opjoint("ǃǃ|", operator.truth, op_data_ref_sundered["_ǃǃǀ_"]["signature"])
#    _ǀɪɴǀ_ = opjoint("|ɪɴ|", fc.in_, op_data_ref_sundered["_ǀɪɴǀ_"]["signature"])
#    _ǀɴᴏᴛ᯳ɪɴǀ_ = opjoint("|ɴᴏᴛ᯳ɪɴ|", fc.not_in_, op_data_ref_sundered["_ǀɴᴏᴛ᯳ɪɴǀ_"]["signature"])
#    _ǀɪꜱǀ_ = opjoint("|ɪꜱ|", operator.is_, op_data_ref_sundered["_ǀɪꜱǀ_"]["signature"])
#    _ǀɪꜱ᯳ɴᴏᴛǀ_ = opjoint("|ɪꜱ᯳ɴᴏᴛ|", operator.is_not, op_data_ref_sundered["_ǀɪꜱ᯳ɴᴏᴛǀ_"]["signature"])
#    _ǀᴏʀǀ_ = opjoint("|ᴏʀ|", fc.OR_, op_data_ref_sundered["_ǀᴏʀǀ_"]["signature"])
#    _ǀᴀɴᴅǀ_ = opjoint("|ᴀɴᴅ|", fc.AND_, op_data_ref_sundered["_ǀᴀɴᴅǀ_"]["signature"])
#    _ǀɪꜰǀǀᴇʟꜱᴇǀ_ = opjoint("|ɪꜰ||ᴇʟꜱᴇ|", fc.if_else_, op_data_ref_sundered["_ǀɪꜰǀǀᴇʟꜱᴇǀ_"]["signature"])
#    _ǀꘌꘌǀ_ = opjoint("|ꘌꘌ|", operator.eq, op_data_ref_sundered["_ǀꘌꘌǀ_"]["signature"])
#    _ǀǃꘌǀ_ = opjoint("|ǃꘌ|", operator.ne, op_data_ref_sundered["_ǀǃꘌǀ_"]["signature"])
#    _ꤷꤶꤷ_ = opjoint("/ꤶ/", fc.root_, op_data_ref_sundered["_ꤷꤶꤷ_"]["signature"])
    
#         ":=":    ᵖʳᵒᵗᵒᐨᵒᵖˢᵗʳ(":=",         fc.assign_,                  Ⲉƒx[[ⲈCʜ, ⲈOʙ], Auto])
    _setattr_ = opjoint(".=", builtins.getattr, Ⲉƒx[[ⲈÛ, ⲈCʜ, ⲈÛ], Auto])
    _setitem_ = opjoint("[]=", operator.getitem, Ⲉƒx[[ⲈCᴛ, ⲈÛ, ⲈÛ], Auto])
    
    _ior_ = opjoint("|=", operator.ior, Ⲉƒx[[ⲈLᴛ, ⲈLᴛ], Auto])
    _iand_ = opjoint("&=", operator.iand, Ⲉƒx[[ⲈLᴛ, ⲈLᴛ], Auto])
    _ixor_ = opjoint("^=", operator.ixor, Ⲉƒx[[ⲈLᴛ, ⲈLᴛ], Auto])
    _ilshift_ = opjoint("<<=", operator.ilshift, Ⲉƒx[[ⲈVᴄ, ⲈVᴄ], Auto])
    _irshift_ = opjoint(">>=", operator.irshift, Ⲉƒx[[ⲈVᴄ, ⲈVᴄ], Auto])
    _imatmul_ = opjoint("@=", operator.imatmul, Ⲉƒx[[ⲈVᴄ, ⲈVᴄ], Auto])
    _ifloordiv_ = opjoint("//=", operator.ifloordiv, Ⲉƒx[[ⲈUɴ, ⲈUɴ], Auto])
    _imod_ = opjoint("%=", operator.imod, Ⲉƒx[[ⲈUɴ, ⲈUɴ], Auto])
    _iadd_ = opjoint("+=", operator.iadd, Ⲉƒx[[ⲈUɴ, ⲈUɴ], Auto])
    _isub_ = opjoint("-=", operator.isub, Ⲉƒx[[ⲈUɴ, ⲈUɴ], Auto])
    _imul_ = opjoint("*=", operator.imul, Ⲉƒx[[ⲈUɴ, ⲈUɴ], Auto])
    _itruediv_ = opjoint("/=", operator.itruediv, Ⲉƒx[[ⲈUɴ, ⲈUɴ], Auto])
    _ipow_ = opjoint("**=", operator.ipow, Ⲉƒx[[ⲈUɴ, ⲈUɴ], Auto])
    
#    @ꓽsymbolicmethodꓽ
#    def _get_(self: ⲈOʙ, instance: ⲈOʙ, owner: type=None):
#        if (owner is None):
#            owner = type(instance)
#        return _opjoin_(".", instance, self)
#    _get_.func.__self__ = ".ꓽ."
globals().update(opjoint._instances_named)
ꓸꓸinternꓸꓸ(*opjoint._instances_named)

del _temporary_getsethack_namespace_


@ꓸꓸinternedꓸꓸ
class ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ(ˍʙᴀꜱᴇˍᴏᴘᴇʀᴀɴᴅ):
    """
    Provides a dedicated namespace for symbolic objects to inherit symbolic sundermethods (& proxy dunders) from.
    """
    
    op_eval_priority: int = 0
    
    __symbolicmethods__: mappingproxy = mappingproxy(opjoint._instances_named)
    
    
    ##########################################
    "    (  (  (    __Dunder Access Methods__    )  )  )    "
    
    ##########################################
    
    def __call__(self, *args):  return _call_(self, *args)
    #def __getattribute__(self, name: str):  return _getattr_(self, name)
    def __getitem__(self, key: object):  return _getitem_(self, key)
    
    __ꓽͱǀ__ = proxyunarymethod((_ꓽͱǀ_))
    __ǀꕺǀ__, __rǀꕺǀ__ = proxybinopmethod((_ǀꕺǀ_))
    __ꓽⲳǀ__ = proxyunarymethod((_ꓽⲳǀ_))
    __ǀꔷǀ__, __rǀꔷǀ__ = proxybinopmethod((_ǀꔷǀ_))

#    __ꓽǀidentǀ__ = proxyunarymethod((_ident_))
#    __ǀstartupleǀ__ = proxyunarymethod((_startuple_))
    
    real = property(_get_real_.executable)
    imag = property(_get_real_.executable)
    numerator = property(_get_numerator_.executable)
    denominator = property(_get_denominator_.executable)
    
    __invert__ = proxyunarymethod((_invert_))
    __pos__ = proxyunarymethod((_pos_))
    __neg__ = proxyunarymethod((_neg_))
    __mulinv__ = proxyunarymethod((_mulinv_))

    __ǀboolǀ__ = proxyunarymethod((_bool_))
    #__ǀnotǀ__ = proxyunarymethod((_not_))

    __abs__ = proxyunarymethod((_abs_))

    __floor__ = proxyunarymethod((_floor_))
    __ceil__ = proxyunarymethod((_ceil_))
    __trunc__ = proxyunarymethod((_trunc_))

    __round__ = proxybinopmethod((_round_), include_reverse=False)
    __round__.__defaults__ = (0,)

    _contains_ = proxybinopmethod((_in_), include_reverse=True)[1]
    __contains__ = __ǀcontainsǀ__ = _contains_

#    __ǀeqǀ__ = proxybinopmethod((_eq_), include_reverse=False)
#    __ǀneǀ__ = proxybinopmethod((_ne_), include_reverse=False)

    __lt__ = proxybinopmethod((_lt_), include_reverse=False)
    __gt__ = proxybinopmethod((_gt_), include_reverse=False)
    __le__ = proxybinopmethod((_le_), include_reverse=False)
    __ge__ = proxybinopmethod((_ge_), include_reverse=False)

    #__contains__ = proxybinopmethod((_contains_), include_reverse=False)
    
#    __ǀꕺǀ__, __rǀꕺǀ__ = proxybinopmethod((_ǀꕺǀ_))
    __or__, __ror__ = proxybinopmethod((_or_))
    __and__, __rand__ = proxybinopmethod((_and_))
    __xor__, __rxor__ = proxybinopmethod((_xor_))
    __lshift__, __rlshift__ = proxybinopmethod((_lshift_))
    __rshift__, __rrshift__ = proxybinopmethod((_rshift_))
    __matmul__, __rmatmul__ = proxybinopmethod((_matmul_))
    __floordiv__, __rfloordiv__ = proxybinopmethod((_floordiv_))
    __mod__, __rmod__ = proxybinopmethod((_mod_))
    #__divmod__, __rdivmod__ = proxybinopmethod((_divmod_))
    __add__, __radd__ = proxybinopmethod((_add_))
    __sub__, __rsub__ = proxybinopmethod((_sub_))
    __mul__, __rmul__ = proxybinopmethod((_mul_))
    #__truediv__, __rtruediv__ = proxybinopmethod((_truediv_))
    #__pow__, __rpow__ = proxybinopmethod((_pow_))
    
    def __divmod__(self, other):
        if self._op_eval_check(other):  return NotImplemented
        return _floordiv_(self, other), _mod_(self, other)
    def __rdivmod__(self, other):  return _floordiv_(other, self), _mod_(other, self)
    
    def __truediv__(self, other):
        if self._op_eval_check(other):  return NotImplemented
        if operatorꓸ__is__(self.value, +1):  return _mulinv_(other)
        #return self._truediv_(other)
        return _truediv_(self, other)
    def __pow__(self, other):
        if self._op_eval_check(other):  return NotImplemented
        if operatorꓸ__is__(get_value(other), -1):  return _mulinv_(self) #self._mulinv_()
        #return self._pow_(other)
        return _pow_(self, other)

    def __rtruediv__(self, other):
        if operatorꓸ__is__(get_value(other), +1):  return _mulinv_(self)
        return _truediv_(other, self)
    def __rpow__(self, other):
        if operatorꓸ__is__(self.value, -1):  return _mulinv_(other)
        return _pow_(other, self)

#    __root__, __rroot__ = proxybinopmethod((_root_))
#    __log__, __rlog__ = proxybinopmethod((_log_))

#    __root__, __rroot__ = proxybinopmethod((_root_))
#    __log__, __rlog__ = proxybinopmethod((_log_))

'''
    #".", 
    #"[]",    "()",     #", ",ꓸ
    "",     #" ~", " +", " -", " **-1",    #"|", "&", "^", "+", "-", "*", "/", "**", "//", "%", "<<", ">>", "@", 
    #"==", "!=", "<", " > ", "<=", ">=", 
    " in ", " not in ",     " is ", " is not ",     #"not ", 
        " or ", " and ",     " if else ", 
    ":=",    ".=", "[]=",    "|=", "&=", "^=", "+=", "-=", "*=", "/=", "**=", "//=", "%=", "<<=", ">>=", "@=", 
    #"ɂ", ##"ᓒ", "ᣙ",    #"ꔧ", ##"ꕹ", "ꗬ", "ꘉ", 
    #"ͱ", ##"ⲳ", "ᐞ", "ⴰ",    #"ꕺ", ##"ꔷ", "ᛜ", "ⵙ", "ⴱ", "ⴲ", "ⵀ", "ꕕ", 
    ]
''' 

_ꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ = ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ
ꓸꓸinternꓸꓸ('_ꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ')

[type.__setattr__(ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ, k, v) for k, v in opjoint._instances_named.items()]


canonical_ops.update({k: opjoint[k] for k,v in canonical_ops.items()})
semicanonical_ops.update({k: opjoint[k] for k,v in semicanonical_ops.items()})
canonical_ops_inclusive.update({k: opjoint[k] for k,v in canonical_ops_inclusive.items()})

opsyms_formatter_ref_literal.update({k: opjoint[k] for k,v in opsyms_formatter_ref_literal.items()})




ꘌꘌ = infix((_ǀꘌꘌǀ_,))
ǃꘌ = infix((_ǀǃꘌǀ_,))

ǃǃ = infix((_ǃǃǀ_,))
ɴᴏᴛ = infix((_ɴᴏᴛǀ_,))

ɪꜱ = infix((_ǀɪꜱǀ_,))
ɪꜱ᯳ɴᴏᴛ = infix((_ǀɪꜱ᯳ɴᴏᴛǀ_,))
ɪɴ = infix((_ǀɪɴǀ_,))
ɴᴏᴛ᯳ɪɴ = infix((_ǀɴᴏᴛ᯳ɪɴǀ_,))
ᴏʀ = infix((_ǀᴏʀǀ_,))
ᴀɴᴅ = infix((_ǀᴀɴᴅǀ_,))

ꤶ = infix((_ꤷꤶꤷ_,))
ⲇⱷ = infix((_ꓽⲇⱷꓽ_,))
ᐩꤷ = infix((_ꓽᐩꤷᱻꓽ_,))    #    (ᐩꤷ-x) ==> e**((x/ⲇⱷ)*1j)

#{1}|ɪꜰ|{0}|ᴇʟꜱᴇ|{2}
_ɪꜰ = quiktyp('ɪꜰ', tuple, call=property(type), #repr=tuple.__repr__, str=object.__str__, 
                        ror=lambda r,pl: _ɪꜰ((pl,*r)), 
                        or_=lambda pl,qr: _ᴇʟꜱᴇ(pl) if (type(qr) is _ᴇʟꜱᴇ) else _ɪꜰ((qr,*pl)), 
#                        and_=lambda _,p: ɪꜰ((*_,p,)), ror=lambda p,q: ɪꜰ(p+(q,)), 
)
_ᴇʟꜱᴇ = quiktyp('ᴇʟꜱᴇ', tuple, call=property(type), #repr=object.__repr__, str=object.__str__, 
                        ror=lambda _,p: _ᴇʟꜱᴇ(p), or_=lambda p,q: _if_else_(*p, q))
ɪꜰ = _ɪꜰ()
ᴇʟꜱᴇ = _ᴇʟꜱᴇ()

ꓽꓽɪꜱ, ꓽꓽɪꜱ᯳ɴᴏᴛ, ꓽꓽɪɴ, ꓽꓽɴᴏᴛ᯳ɪɴ, ꓽꓽᴏʀ, ꓽꓽᴀɴᴅ, ꓽꓽɪꜰ, ꓽꓽᴇʟꜱᴇ \
    = \
    ɪꜱ, ɪꜱ᯳ɴᴏᴛ, ɪɴ, ɴᴏᴛ᯳ɪɴ, ᴏʀ, ᴀɴᴅ, ɪꜰ, ᴇʟꜱᴇ

ꓽꓽǃǃ = ǃǃ
ꓽꓽǃ = ꓽꓽɴᴏᴛ = ɴᴏᴛ
ꓽꓽᴇવ = ᴇવ = ꓽꓽꘌꘌ = ꘌꘌ
ꓽꓽɴᴇ = ɴᴇ = ꓽꓽǃꘌ = ǃꘌ
ꓽꓽʀᴏᴏᴛ = ʀᴏᴏᴛ = ꓽꓽꤶ = ꤶ
ꓽꓽᴘʜᴀꜱᴇ = ᴘʜᴀꜱᴇ = ꓽꓽⲇⱷ = ⲇⱷ
ꓽꓽꜱɪɢɴ = ꜱɪɢɴ = ꓽꓽᐩꤷ = ᐩꤷ

ꓸꓸinternꓸꓸ(
    'ꘌꘌ', 'ǃꘌ', 'ǃǃ', 'ɴᴏᴛ', 'ɪꜱ', 'ɪꜱ᯳ɴᴏᴛ', 'ɪɴ', 'ɴᴏᴛ᯳ɪɴ', 'ᴏʀ', 'ᴀɴᴅ', 'ɪꜰ', 'ᴇʟꜱᴇ', 'ꤶ', 'ⲇⱷ', 'ᐩꤷ', 
    'ꓽꓽꘌꘌ', 'ꓽꓽǃꘌ', 'ꓽꓽǃǃ', 'ꓽꓽɴᴏᴛ', 'ꓽꓽɪꜱ', 'ꓽꓽɪꜱ᯳ɴᴏᴛ', 'ꓽꓽɪɴ', 'ꓽꓽɴᴏᴛ᯳ɪɴ', 'ꓽꓽᴏʀ', 'ꓽꓽᴀɴᴅ', 'ꓽꓽɪꜰ', 'ꓽꓽᴇʟꜱᴇ', 'ꓽꓽꤶ', 'ꓽꓽⲇⱷ', 'ꓽꓽᐩꤷ', 
    'ꓽꓽǃ', 'ᴇવ', 'ꓽꓽᴇવ', 'ɴᴇ', 'ꓽꓽɴᴇ', 'ʀᴏᴏᴛ', 'ꓽꓽʀᴏᴏᴛ', 'ᴘʜᴀꜱᴇ', 'ꓽꓽᴘʜᴀꜱᴇ', 'ꜱɪɢɴ', 'ꓽꓽꜱɪɢɴ', 
    )



"""
opsyms_binary_infix = '@', '**', '*', '+', '-', '%', '//', '/', '<<', '>>', '&', '^', '|', '.', ',', ', ', '==', '>=', '<=', '!=', '>', '<'
l Analysis and Python Expressions specifications.

1. Operators (Ordered by Precedence: Highest to Lowest)

Operators in the same row share the same precedence level and are grouped according to their associativity. [1] (https://pynative.com/python-operator-precedence/)

Level	Operator(s)	Category / Description	Associativity	Primary Dunder(s)
1	(...), [...], {...}	Binding, tuple/list/set/dict display	N/A	—
2	x[i], x[i:j], f(...), x.attr	Subscription, slicing, call, attribute access	Left-to-right	__getitem__, __call__, __getattr__
3	await x	Await expression	N/A	__await__
4	**	Exponentiation	Right-to-left	__pow__, __rpow__
5	+x, -x, ~x	Unary plus, unary minus, bitwise NOT	Right-to-left	__pos__, __neg__, __invert__
6	*, @, /, //, %	Multiplication, matrix mult, division, floor div, modulo	Left-to-right	__mul__, __matmul__, __truediv__, __floordiv__, __mod__
7	+, -	Addition, subtraction	Left-to-right	__add__, __sub__
8	<<, >>	Bitwise left shift, right shift	Left-to-right	__lshift__, __rshift__
9	&	Bitwise AND	Left-to-right	__and__, __rand__
10	^	Bitwise XOR	Left-to-right	__xor__, __rxor__
11	|	Bitwise OR	Left-to-right	__or__, __ror__
12	in, not in, is, is not, <, <=, >, >=, !=, ==	Comparisons, membership, identity	Chained (a < b < c)	__lt__, __le__, __gt__, __ge__, __ne__, __eq__, __contains__
13	not x	Boolean NOT	Right-to-left	__bool__
14	and	Boolean AND (short-circuiting)	Left-to-right	—
15	or	Boolean OR (short-circuiting)	Left-to-right	—
16	x if cond else y	Conditional (ternary) expression	Right-to-left	—
17	lambda	Anonymous function expression	N/A	—
18	:=	Assignment expression (walrus operator)	Right-to-left	—


2. Keywords

Python has 35 hard keywords (strictly reserved identifiers) and 4 soft keywords (match, case, type, _—contextual only in pattern matching and type alias statements; type was added in Python 3.12).

Category	Keywords
Value Constants	False, None, True
Logical / Comparison	and, or, not, in, is
Control Flow	if, elif, else, for, while, break, continue, pass
Functions & Classes	def, return, yield, lambda, class
Exception Handling	try, except, finally, raise, assert
Imports & Contexts	import, from, as, with
Scope & Variables	global, nonlocal, del
Async Concurrency	async, await
Soft Keywords (Contextual)	match, case, type, _


3. Symbols, Delimiters & Special Tokens

In Python’s tokenizer (token.EXACT_TOKEN_TYPES), punctuation is split into operators, delimiters (including augmented assignments), and special lexical characters. [1] (https://ironpython-test.readthedocs.io/en/latest/reference/lexical_analysis.html), [2] (https://zetcode.com/python/lexical-structure/)

Delimiters & Structural Punctuation


Symbol	Name	Primary Roles
( )	Parentheses	Grouping expressions, function calls/defs, tuple displays, generator expressions
[ ]	Square brackets	List displays, indexing/subscription, slicing, type parameter generics
{ }	Curly braces	Dict/set displays, f-string/t-string replacement fields
,	Comma	Argument/element separator, single-element tuple constructor (x,)
:	Colon	Suite/block header, slice separator, type annotations, dict key-value separator
;	Semicolon	Statement separator on a single logical line
.	Dot / Period	Attribute access, decimal point, relative imports
...	Ellipsis	Literal singleton Ellipsis (...), placeholder body, multi-dimensional slicing
@	At sign	Decorator prefix (@dec) and matrix multiplication operator (a @ b)
->	Arrow	Function return type annotation (def f() -> int:)
=	Equals	Assignment statement, keyword argument binding, default parameter value


Augmented Assignment Delimiters (In-Place Operations)


Symbol	Operation	Dunder	Symbol	Operation	Dunder
+=	Add & assign	__iadd__	&=	Bitwise AND & assign	__iand__
-=	Subtract & assign	__isub__	|=	Bitwise OR & assign	__ior__
*=	Multiply & assign	__imul__	^=	Bitwise XOR & assign	__ixor__
@=	Matrix mult & assign	__imatmul__	<<=	Left shift & assign	__ilshift__
/=	True divide & assign	__itruediv__	>>=	Right shift & assign	__irshift__
//=	Floor divide & assign	__ifloordiv__	**=	Power & assign	__ipow__
%=	Modulo & assign	__imod__			


Other Lexical Characters


Symbol	Role in Python Source
#	Single-line comment start (until end of physical line)
\\	Explicit line continuation outside brackets; escape sequence prefix inside strings
' "	Single-quoted and double-quoted string/bytes delimiters (tripled for multi-line)
_	Valid identifier start/continue character; digit separator in numeric literals (1_000)
!	Only valid inside != or as conversion flag prefix in f-strings ({val!r})
$ ? `	Unused / SyntaxError outside string literals and comments

If you'd like this formatted for programmatic use, let me know:
• Output format (CSV, JSON, or Python dictionary/script)
• Additional metadata columns (such as operator module function names, AST node classes, or token IDs)
I can generate a ready-to-use dataset for you.
Hide Code
python
import keyword, token, operator

print("Keywords:", len(keyword.kwlist), keyword.kwlist)
print("Soft keywords:", len(keyword.softkwlist), keyword.softkwlist)
print("Exact tokens:", len(token.EXACT_TOKEN_TYPES), sorted(token.EXACT_TOKEN_TYPES.items(), key=lambda x: (len(x[0]), x[0])))
Use code with caution.

"""

"""
dunder_ref = {
    "__getattribute__":  [builtinsꓽ.getattr, 2, '.', 'getattr'],
    "__getattr__":  [Auto.ꓽ.__getattr__, 2, '.__getattr__()', 'getattr_'],
    "__setattr__":  [builtinsꓽ.setattr, 3, '.=', 'setattr'],
    "__delattr__":  [builtinsꓽ.delattr, 2, 'del .', 'delattr'],
    
    "__get__":  [Auto.ꓽ.__get__, 3, '', 'get_'],
    "__set__":  [Auto.ꓽ.__set__, 2, ':=', 'set_'],
    "__delete__":  [Auto.ꓽ.__delete__, 1, 'del ', 'delete'],
    "__set_name__":  [property.__set_name__, 3, '.__set_name__()', '__set_name__'],
    
    "__getitem__":  [operatorꓽ.getitem, 2, '[]', 'getitem'],
    "__setitem__":  [operatorꓽ.setitem, 3, '[]=', 'setitem'],
    "__delitem__":  [operatorꓽ.delitem, 2, 'del []', 'delitem'],
    
    "__class_getitem__":  [operatorꓽ.getitem, 2, '[T]', 'class_getitem'],
    
    "__instancecheck__":  [builtinsꓽ.isinstance, 2, 'isinstance', '__instancecheck__'],
    "__subclasscheck__":  [builtinsꓽ.issubclass, 2, 'issubclass', '__subclasscheck__'],
    
    "__call__":  [operatorꓽ.call, inf, '()', 'call'],
    
    "__contains__":  [operatorꓽ.contains, 1, ' in ', 'contains'],
    "__len__":  [builtinsꓽ.len, 1, 'len', 'len'],
    "__iter__":  [builtinsꓽ.iter, 1, 'iter', 'iter'],
    "__reversed__":  [builtinsꓽ.reversed, 1, 'reversed', 'reversed'],
    "__length_hint__":  [operatorꓽ.length_hint, 1, 'operator.length_hint', 'length_hint'],
    
    "__enter__":  [Auto.ꓽ.__enter__, 1, ' with ', '__enter__'],
    "__exit__":  [Auto.ꓽ.__exit__, 4, '.__exit__()', '__exit__'],
    
    "__str__":  [builtinsꓽ.str, 1, 'str', 'str'],
    "__repr__":  [builtinsꓽ.repr, 1, 'repr', 'repr'],
    "__format__":  [builtinsꓽ.format, 2, 'format', 'format'],
    "__bytes__":  [builtinsꓽ.bytes, 1, 'bytes', 'bytes'],
    "__index__":  [operatorꓽ.index, 1, 'operator.index', '__index__'],
    
    "__bool__":  [builtinsꓽ.bool, 1, 'bool', 'bool'],
    "__int__":  [builtinsꓽ.int, 1, 'int', 'int'],
    "__float__":  [builtinsꓽ.float, 1, 'float', 'float'],
    "__complex__":  [builtinsꓽ.complex, 1, 'complex', 'complex'],
    
    "__invert__":  [operatorꓽ.invert, 1, '~', 'invert'],
    "__pos__":  [operatorꓽ.pos, 1, '+', 'pos'],
    "__neg__":  [operatorꓽ.neg, 1, '-', 'neg'],
"__mulinv__":  [fcꓽ.mulinv_, 1, '1/', 'mulinv'],
    "__abs__":  [builtinsꓽ.abs, 1, 'abs', 'abs'],
    "__floor__":  [mathꓽ.floor, 1, 'floor', 'floor'],
    "__ceil__":  [mathꓽ.ceil, 1, 'ceil', 'ceil'],
    "__trunc__":  [mathꓽ.trunc, 1, 'trunc', 'trunc'],
    "__round__":  [builtinsꓽ.round, 2, 'round', 'round'],
    
    "__eq__":  [operatorꓽ.eq, 2, '==', 'eq'],
    "__ne__":  [operatorꓽ.ne, 2, '!=', 'ne'],
    "__lt__":  [operatorꓽ.lt, 2, '<', 'lt'],
    "__gt__":  [operatorꓽ.gt, 2, '>', 'gt'],
    "__le__":  [operatorꓽ.le, 2, '<=', 'le'],
    "__ge__":  [operatorꓽ.ge, 2, '>=', 'ge'],
    
    "__or__":  [operatorꓽ.or_, 2, '|', 'or_'],
    "__and__":  [operatorꓽ.and_, 2, '&', 'and_'],
    "__xor__":  [operatorꓽ.xor, 2, '^', 'xor'],
    "__lshift__":  [operatorꓽ.lshift, 2, '<<', 'lshift'],
    "__rshift__":  [operatorꓽ.rshift, 2, '>>', 'rshift'],
    "__matmul__":  [operatorꓽ.matmul, 2, '@', 'matmul'],
    "__add__":  [operatorꓽ.add, 2, ' + ', 'add'],
    "__sub__":  [operatorꓽ.sub, 2, ' - ', 'sub'],
    "__mul__":  [operatorꓽ.mul, 2, '*', 'mul'],
    "__truediv__":  [operatorꓽ.truediv, 2, '/', 'truediv'],
    "__pow__":  [operatorꓽ.pow, 2, '**', 'pow'],
    "__floordiv__":  [operatorꓽ.floordiv, 2, '//', 'floordiv'],
    "__mod__":  [operatorꓽ.mod, 2, '%', 'mod'],
    "__divmod__":  [builtinsꓽ.divmod, 2, 'divmod', 'divmod'],

    "__ror__":  [fcꓽ.ror_, 2, 'r\\|', 'ror'],
    "__rand__":  [fcꓽ.rand_, 2, 'r\\&', 'rand'],
    "__rxor__":  [fcꓽ.rxor_, 2, 'r\\^', 'rxor'],
    "__rlshift__":  [fcꓽ.rlshift_, 2, 'r\\<<', 'rlshift'],
    "__rrshift__":  [fcꓽ.rrshift_, 2, 'r\\>>', 'rrshift'],
    "__rmatmul__":  [fcꓽ.rmatmul_, 2, 'r\\@', 'rmatmul'],
    "__radd__":  [fcꓽ.radd_, 2, 'r\\+', 'radd'],
    "__rsub__":  [fcꓽ.rsub_, 2, 'r\\-', 'rsub'],
    "__rmul__":  [fcꓽ.rmul_, 2, 'r\\*', 'rmul'],
    "__rtruediv__":  [fcꓽ.rtruediv_, 2, 'r\\/', 'rtruediv'],
    "__rpow__":  [fcꓽ.rpow_, 2, 'r\\**', 'rpow'],
    "__rfloordiv__":  [fcꓽ.rfloordiv_, 2, 'r\\//', 'rfloordiv'],
    "__rmod__":  [fcꓽ.rmod_, 2, 'r\\%', 'rmod'],
    "__rdivmod__":  [fcꓽ.rdivmod_, 2, 'r\\divmod', 'rdivmod'],
    
    
    "real":  [fcꓽ._get_real, 1, '.real', 'real'],
    "imag":  [fcꓽ._get_imag, 1, '.imag', 'imag'],
    "numerator":  [fcꓽ._get_numerator, 1, '.numerator', 'numerator'],
    "denominator":  [fcꓽ._get_denominator, 1, '.denominator', 'denominator'],
    
    "conjugate":  [complex.conjugate, 1, '.conjugate()', 'conjugate'],
    "bit_length":  [int.bit_length, 1, '.bit_length()', 'bit_length'],
    "is_integer":  [float.is_integer, 1, '.is_integer()', 'is_integer'],
    "as_integer_ratio":  [float.as_integer_ratio, 1, '.as_integer_ratio()', 'as_integer_ratio'],
    
    "index":  [operatorꓽ.indexOf, 4, '.index(value[, start[, stop]])', 'index'],
    "count":  [operatorꓽ.countOf, 2, '.count(value)', 'count'],
    
    "isdisjoint":  [Auto.ꓽ.isdisjoint, 2, '.isdisjoint(other)', 'isdisjoint'],
    "issubset":  [Auto.ꓽ.issubset, 2, '.issubset(other)', 'issubset'],
    "issuperset":  [Auto.ꓽ.issuperset, 2, '.issuperset(other)', 'issuperset'],
    
    "difference":  [Auto.ꓽ.difference, inf, '.difference(*others)', 'difference'],
    "union":  [Auto.ꓽ.union, inf, '.union(*others)', 'union'],
    "intersection":  [Auto.ꓽ.intersection, inf, '.intersection(*others)', 'intersection'],
    "symmetric_difference":  [Auto.ꓽ.symmetric_difference, 2, '.symmetric_difference(other)', 'symmetric_difference'],
    
    "get":  [dict.get, 3, '.get(key[, default])', 'get'],
}

dunder_ref_mutable = {k: dunder_ref.pop(k) for k in [
    "__setattr__", "__delattr__", 
    "__set__", "__delete__", "__set_name__", 
    "__setitem__", "__delitem__", 
    ]} | {
    "__ior__":  [operatorꓽ.ior, 2, '|=', 'ior'],
    "__iand__":  [operatorꓽ.iand, 2, '&=', 'iand'],
    "__ixor__":  [operatorꓽ.ixor, 2, '^=', 'ixor'],
    "__ilshift__":  [operatorꓽ.ilshift, 2, '<<=', 'ilshift'],
    "__irshift__":  [operatorꓽ.irshift, 2, '>>=', 'irshift'],
    "__imatmul__":  [operatorꓽ.imatmul, 2, '@=', 'imatmul'],
    "__iadd__":  [operatorꓽ.iadd, 2, '+=', 'iadd'],
    "__isub__":  [operatorꓽ.isub, 2, '-=', 'isub'],
    "__imul__":  [operatorꓽ.imul, 2, '*=', 'imul'],
    "__itruediv__":  [operatorꓽ.itruediv, 2, '/=', 'itruediv'],
    "__ipow__":  [operatorꓽ.ipow, 2, '**=', 'ipow'],
    "__ifloordiv__":  [operatorꓽ.ifloordiv, 2, '//=', 'ifloordiv'],
    "__imod__":  [operatorꓽ.imod, 2, '%=', 'imod'],
    
    "difference_update":  [set.difference_update, inf, '.difference_update(*others)', 'difference_update'],
    "update":  [Auto.ꓽ.update, 2, '.update(...)', 'update'],
    "intersection_update":  [set.intersection_update, inf, '.intersection_update(*others)', 'intersection_update'],
    "symmetric_difference_update":  [set.symmetric_difference_update, 2, '.symmetric_difference_update(other)', 'symmetric_difference_update'],
    
    "append":  [Auto.ꓽ.append, 2, '.append(object)', 'append'],
    "extend":  [Auto.ꓽ.extend, 2, '.extend(iterable)', 'extend'],
    "insert":  [Auto.ꓽ.insert, 3, '.insert(index, object)', 'insert'],
    "reverse":  [Auto.ꓽ.reverse, 1, '.reverse()', 'reverse'],
    "sort":  [Auto.ꓽ.sort, 3, '.sort([key][, reverse])', 'sort'],
    "add":  [set.add, 2, '.add(object)', 'add'],
    "setdefault":  [dict.setdefault, 3, '.setdefault(key[, default])', 'setdefault'],
    "discard":  [set.discard, 2, '.discard(object)', 'discard'],
    "pop":  [Auto.ꓽ.pop, 2, '.pop([index])', 'pop'],
    "popitem":  [dict.popitem, 1, '.popitem()', 'popitem'],
    "remove":  [Auto.ꓽ.remove, 2, '.remove(value)', 'remove'],
    "clear":  [Auto.ꓽ.clear, 1, '.clear()', 'clear'],
    
    "__next__":  [builtinsꓽ.next, 2, 'next', 'next'],
}
"""
