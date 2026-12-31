
import sys
from _typing import _idfunc
from _collections import _tuplegetter, defaultdict
from functools import reduce as functoolsꓸreduce
from itertools import filterfalse, chain
from more_itertools import ilen, unique_everseen, is_sorted
import builtins, operator, math, cmath
from operator import attrgetter, itemgetter

from ..abcd import *
from ..futilities.aliases import method, function, cell
from ..futilities.miscellaneous_debris import (
    _ꜱᴛʀ, _ʟɪꜱᴛ, 
    copy_function, edit_function, rename_function, 
    hashproperty, classproperty, 
    )
from ..futilities.nestindextensions import (
    _get_nested_utils_typed, 
    nested_iterable, nested_indices, 
    tuplify, replaceitems, 
    )
from ..futilities.syntax_tricks import ǂ, infix, quiktyp, fprint, argskwargs
from ..futilities import functions as fc
from . import ᴋᴇʀɴ, ᴛᴘʟ, ᴏᴘꜱ
from .ᴋᴇʀɴ import *
from .ᴛᴘʟ import *
from .ᴏᴘꜱ import *


__all__ = [] + ᴋᴇʀɴ.__all__ + ᴛᴘʟ.__all__ + ᴏᴘꜱ.__all__
ꓸꓸinternꓸꓸ = method(ᴋᴇʀɴ.ꓸꓸinternalizeꓸꓸ, __all__)
ꓸꓸinternedꓸꓸ = ꓸꓸinternꓸꓸ()


ꓽprint = print

ꓽtupleꓸ__new__ = tuple.__new__
ꓽtupleꓸ__getitem__ = tuple.__getitem__
ꓽtupleꓸ__contains__ = tuple.__contains__

ꓽstrꓸisidentifier = str.isidentifier
ꓽstrꓸ__getitem__ = str.__getitem__

ǀꓽꓽǀ = ǂ[::]
ǀ1ꓽꓽǀ = ǂ[1::]


mathꓸinf = math.inf


@ꓸꓸinternedꓸꓸ
def replace(ob, old, new):
    if (old == ob):  return new
    if isinstance(ob, optupl):
        replacer = (lambda x: replace(x, old, new))
        return _opjoin_(*map(replacer, ob))
    return ob
#    if replfunc ꓽ= getattr(ob, 'replace') and (ob not in ⲈCʜ):
#        return ob.replace(old, new)
#    if (old == ob):  return new
#    return ob

@ꓸꓸinternedꓸꓸ
def match(p, q, *, _matched: dict=None):
    try:  return p.match(q, _matched=_matched)
    except AttributeError:  return _match(p, q, _matched)

def _match(p, q, _matched: dict):
    if (_matched is None):
        _matched = {}
    else:
        try:  return (_matched[p] == q)
        except KeyError:  pass
    
    v0 = get_value(p, True)
    v1 = get_value(q, True)
    if (v0 is Unknown):
        d0 = get_domain(p)
        d1 = get_domain(q)
        matches = (d0 >= d1) or ((not isunfinite(v1)) and (v1 in d0))
        if matches and (d1 <= Ⲉƒx):
            matches = (d0 <= Ⲉƒx)
    else:
        matches = (v0 is v1) or (v0 ==  v1)
    
    if (matches is True):
        try:  return (_matched[p] == q)
        except KeyError:
            _matched[p] = q
            return True
    return False

@ꓸꓸinternedꓸꓸ
def evaluate(ob, *args, **kwargs):
    return ob.evaluate(*args, **kwargs) if isinstance(ob, optupl) else _evaluate(ob)
def _evaluate(ob):
    try:  return ob._evaluate()
    except AttributeError:  return get_value(ob, allow_unfinites=False)



del tʼpl.__getitem__

#def superǁitemgetter(*indices, baseꓸ__getitem__: type=ꓽtupleꓸ__getitem__):
#    

hashify = lambda x: (tuplify(x, item_wrapper=str) if isinstance(x, (tuple)) else str(x))



@ꓸꓸinternedꓸꓸ
class optupl(ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ, tʼpl, ):
    "Reasonably optimized nested expression tuple.  Intended for tokenization, pattern matching, and subclassing handled external to the class itself."
    
    op: str = _tuplegetter(0, "operator or function")
    left: object = _tuplegetter(1, "first operand")
    right: object = _tuplegetter(2, "second operand")
    
    args: tuple = property(lambda self: ꓽtupleꓸ__getitem__(self, ǀ1ꓽꓽǀ), doc="operands or subterms")
    opꓹargs: tuple = property(attrgetter("op", "args"), doc="(op, *args) => (op, (*args,))")
    
    _value_ref: dict[tuple, object] = defaultdict(lambda: Unknown)
    _domain_ref: dict[tuple, type] = defaultdict(lambda: Auto)
    
    _value: object = hashproperty(_value_ref, False, False)
    _domain: ⲈSᴘ = hashproperty(_domain_ref, True, True)
    @property
    def domain(self):
        domain = self._domain
        if (domain is Auto):
            op = self.op
            if op.is_op(True):
                domain = op.codomain
                if (domain is Auto):
                    domain = op.argdomains[0]
                    #Auto[op.argdomains]
                self._domain_ref[self] = domain
        return domain
    value: object = _value
    
    def get_operators(self, unique: bool=False, nin: int=None):
        "List of the expression’s operators in order of occurrence."
        gen = self.get_indicesꓹitems(flat=True, skip_nests=True)
        return [x for i,x in (unique_everseen(gen, key=itemgetter(1)) if unique else gen) \
                    if ((not i) or ((type(i) is bytes) and (i.endswith(b'\0')))) \
                    and isinstance(x, opjoint) and ((nin is None) or (nin == x.nin))]
    def get_operands(self, unique: bool=False, strict: bool=False):
        "List of the expression’s operands in order of occurrence."
        gen = self.get_items(flat=True, skip_nests=True)
        return [x for x in (unique_everseen(gen) if unique else gen) \
                    if (not isinstance(x, opjoint))]
#                    if (not isinstance(x, (opstr, opjoint))) or (not x.is_op())]
    def get_constants(self, unique: bool=True):
        "List of the expression’s non-variable operands in order of occurrence."
        gen = self.get_items(flat=True, skip_nests=True)
        return [x for x in (unique_everseen(gen) if unique else gen) \
                    if (not isinstance(x, (opstr)) or (x.is_const()))]
    
    def _get_variables(self, unique: bool=True):
        "List of the expression’s variables operands in order of occurrence."
        gen = self.get_items(flat=True, skip_nests=True)
        return [x for x in (unique_everseen(gen) if unique else gen) \
                     if isinstance(x, opstr) and x.is_var()]
    
    _varorder_ref = defaultdict(lambda: None)
    _varorder: list = hashproperty(_varorder_ref, setter=True, deleter=True)
    def get_variables(self):
        variables = self._varorder
        if (variables is None):
            self._varorder = variables = _varlist(self._get_variables())
        return variables
    def set_variables(self, new_order: list[str]):
        "(<opterm>.variables is mutable to facilitate the .parametrize method)"
        variables = self.get_variables()
        #self._varorder.sort(key=lambda x: (get_argindex(x), new_order.index(x)))
        variables.reorder(new_order)
    
    operators: tuple[ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ] = property(get_operators)
    operands: tuple[ⲈOʙ] = property(get_operands)
    constants: tuple[ⲈOʙ] = property(get_constants)
    variables: list[ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ] = property(get_variables, set_variables, \
                            doc="The expression’s named unknown variables or parameters in-order as a mutable list.  Can be sorted or updated using the assignment (=) operator.")
    
    nargs: int = property(lambda self: len(self.variables), \
                            doc="The number of unique unknown variables in the nested expression.")
    
    def is_formula(self, strict: bool=False):
        "A formula is defined by its joining operator having a boolean codomain.  "\
        "If ʻstrictʼ, union domains like (Auto|Ⲉǃǃ) donʼt count."
        return self.op.is_bool_relation(strict)
    def is_endomorphism(self):
        "Returns True if the input and output domains for all nested ops are the same or Auto."
        opdomains = frozenset(chain.from_iterable(op.opdomains for op in self.operators))
        return (len(opdomains.difference({Auto})) <= 1)
    def is_exomorphism(self):
        "Returns True if the expression is not endomorphic."
        return (not self.is_endomorphic())
    
    @classmethod
    def from_iterable(cls, iterable: tuple):  return cls(*iterable)
    
    equation: type = None
    
    _instances: dict[tuple, tʼpl] = saferef({})
    __class_getitem__ = staticmethod(_instances.get)
    def __new__(cls, op: str, *args, **kwg):
        op = (opjoint[op] or op)
        key = (op, *args)
        if self := cls[key]:  return self
        self = ꓽtupleꓸ__new__(cls, (key))
        #ꓽprint('\n', getframeinfo(currentframe().f_back))
        #ꓽprint(f'optupl(\n    {op=}, \n    {args=})    ==>    ꓽtupleꓸ__new__(cls, {key})')
        cls._instances[key] = self
        return self
    
    def __bool__(self):  return True
    """
    def __format__(self, fspec: str=''):
        strf = str
        if mode := (fspec.endswith("/ƒ") or None):
            strf = (lambda x, fsp=fspec: format(x, (fsp if isinstance(x, optupl) else fsp[:-2])))
            fspec = fspec[:-2]
        string = expression_string(self, outer_op=None, strf=strf, mode=mode)
        return format(string, fspec) if fspec else string
    def __repr__(self):  return expression_string(self, outer_op=None, strf=get_name)#_ext)
    def __str__(self):  return expression_string(self, outer_op=None, strf=str)
    """
    def __repr__(self):  return opjoint.format(*self)
    
    def __getitem__(self, indices: int|slice|bytes|tuple):
        T = type(indices)
        if (T is slice) or (T is int):
            item = ꓽtupleꓸ__getitem__(self, indices)
        elif (T is bytes):
            item = self
            for index in indices:
                item = item[index]
            return item
        elif (T is tuple):
            item = self
            for index in indices:
                ᴛ = type(index)
                if (ᴛ is slice):
                    indices_remaining = tuple(indices)
                    item = tuple(item[l][indices_remaining] for l in range(*index.indices(len(item))))
                    break
                item = item[index]
            return item
        elif issubclass(T, list) or (T is nested_indices):
            if (indices[-1] is None):
                if ni := indices.index(None):
                    indices = indices[:ni]
            item = tuple(map(self.__getitem__, indices))
        elif (indices is None) or (indices == ǀꓽꓽǀ):  return self
        elif (issubclass(T, ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ)):  return _getitem_(self, indices)
        elif (indices is ...):  return ꓽtupleꓸ__new__(optupl, (self,))
        elif (indices is NotImplemented):  return NotImplemented
        else:  raise TypeError(f"unrecognized indices typage ({get_name(T)}):  {indices = }")
        
        if (type(item) is tuple):
            if existing := optupl[*item]:  return existing
            if op := item and item[0]:
                if ((type(op) is opjoint)):  return _opjoin_(*item)
                #if (nin is None) or ((len(item) - 1) >= nin):  return ꓸꓽᴏᴘᴊᴏɪɴꓽꓸ(*item) 
        return item
    
#    def replace(self, old, new):
#        if (old == self):  return new
#        op = self.op
#        _args = args = self.args
#        if _op := (old == op):
#            op = new
#        args = tuple(replace(x, old, new) for x in args)
#        if (not _op) and (_args == args):  return self
#        return _opjoin_(op, *args)
    
    def replace(self, old, new):
        if (old == self):  return new
        replacer = (lambda x: replace(x, old, new))
        return _opjoin_(*map(replacer, self))
    
    replace_nested: function = replace_nested
    
    def match(self, other, *, _matched: dict=None):
        if (not isinstance(other, tʼpl)):  return False
        if (_matched is None):
            _matched = {}
        elif (self in _matched):  return (_matched[self] == other)
        for x, y in zip(self, other):
            matches = match(x, y, _matched=_matched)
            if (not matches):  return False
        else:  return True
    
    def restrict_domains(self, codomain: type=None):
        if (codomain is not None) and (codomain is not Auto):
            if not (self.domain <= codomain):
                raise ValueError(f"joint '{self.op}' cannot be aligned to {codomain}")
        argdomains = self.op.argdomains
        args = [(x[dom] if isinstance(x, opstr) else x.restrict_domains(dom) if isinstance(x, optupl) else x) \
                    for x, dom in zip(self.args, argdomains)]
        return self.op(*args)
        
    
    def parametrize(self, *args, **kwargs):
        "Replace variables with inputs.  If positional args are provided, they will map to the .variables property, the order of which can be edited using the assignment operator (x.variables = <new_order-or-sortkey>), or using the .set_varorder() method.  Keyword arguments are also supported."
        out_as = method(ꓽtupleꓸ__new__, type(self))
        #out_as = self.from_iterable
        if args:
            if (type(args[0]) is tuple):
                return replace_nested(self, args, out_as=out_as)
            return replace_nested(self, dict(zip(self.variables, args)), out_as=out_as)
        if kwargs:  return replace_nested(self, kwargs, out_as=out_as)
        return self
        
        if args:
            kwargs.update(zip(self.variables, args))
        if kwargs:  return apply_rewrites_replacements(kwargs)(self)
        return self
    
    def replacements(self, *args, mapping: dict=None, **kwargs):
        "Replace operands with inputs.  If positional args are provided, they will map to the .operands property.  Keyword arguments are also supported."
        out_as = method(ꓽtupleꓸ__new__, type(self))
        #out_as = self.from_iterable
        if args:
            if (type(args[0]) is tuple):  return replace_nested(self, args, out_as=out_as)
            return replace_nested(self, dict(zip(self.operands, args)), out_as=out_as)
        if (mapping is not None):
            if (not kwargs):  return replace_nested(self, mapping, out_as=out_as)
            kwargs.update(mapping)
        if kwargs:  return replace_nested(self, kwargs, out_as=out_as)
        return self
    
    def evaluate(self, *args, **kwargs):
        """
        Evaluate self as an expression, optionally replacing unknown variables with positional and/or keyword parameters (see the .parametrize() method).
            >>> expr = (x - y)**(1 + 1)
            >>> expr.evaluate()
            (x - y)**2
            >>> expr.evaluate(6, 3)
            9
            >>> expr.evaluate(6)
            (x - 3)**2
        """
        return _evaluate(self.parametrize(*args, **kwargs))
    def _evaluate(self):
        op = self.op
        args = tuple(map(_evaluate, self.args))
        try:  return op.value(*args)
        except (TypeError, ArithmeticError):
            #print('❗', op, args)
            return _opjoin_(op, *args, domain=self.domain)
    
    _function_ref: dict[tuple, function] = defaultdict(lambda: None)
    _f: function = hashproperty(_function_ref, False, False, doc="expression as callable")
    def as_function(self, mode="literal"):
        """
        Returns self as a function, ƒλ(), compiled to be optimized over the .evaluate()
    method.  For example:
            >>> expr = (x - y)**2
            >>> ƒλ = expr.as_function()
            >>> ƒλ(6, 3)
            9
        
        The ‘mode’ parameter is the same as it is for the “expression_string()” function.
        
        Once this method has been called once by an instance, the function can be accessed
    via the ._f property.
    """
        if f := self._f:  return f
        
        variables = self.variables
        
        op = self.op
        
        argstr = ", ".join(map(str, variables))
        #execstr = expression_string(self, strf=None, mode=mode)
        execstr = str(self)
        fstr = f"lambda {argstr}: ({execstr})"
        
        if (f is None):
            f = eval(fstr, globals(), locals()|{str(x): x for x in self.operands if opjoint.is_valid_identifier(str(x))})
        
            _funcstr = self._get_funcstr()
        
            rename_function(f, name=_funcstr)#, qualprefix=f.__qualname__.removesuffix('<lambda>'))
        f.__defaults__ = tuple(variables)
        f.__self__ = self
        f._litstr = execstr
        f.fstr = fstr
        
        self._function_ref[self] = f
        return f
    #    ᰨ ᰩ ᰪ
    def _get_funcstr(self):
        argstr = 'ꓹ'.join(x._get_funcstr() if isinstance(x, optupl) else str(x) for x in self.args)
        fname = get_name(self.op.value)
        return f"ꓽᰩ{fname}ᰨ{argstr}ᰪ"




optupl.equation = optupl




@ꓸꓸinternedꓸꓸ
class opstr(ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ, _ꜱᴛʀ):
    __slots__ = ("_referent", "_domspec")
    _referent: object
    _domspec: ⲈSᴘ
    
    symbol: ⲈCʜ = property(method(str.__new__, str), doc=\
                    "The bare symbol.  The identifying tag/name/token as an instance of str.")
    referent: ⲈOʙ = property(attrgetter("_referent"), doc=\
                    "The symbol’s referent.  A value/piece-of-data, or an indicator like Unknown.")
    domspec: ⲈSᴘ = property(attrgetter("_domspec"), doc=\
                    "The domain specs.  A predicate-defined set asserted/deduced to contain the referent.")
    
    sym: ⲈCʜ = symbol;    value: ⲈOʙ = referent;    domain: ⲈSᴘ = domspec;
    depth: int = 0;    indices: list[tuple[int]] = ();    items: list = ();    size: int = 1;
    
    operands: tuple[ˍʙᴀꜱᴇˍᴏᴘᴇʀᴀɴᴅ] = property(lambda x: (x,) if x.is_arg() else ())
    variables: tuple[ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ] = property(lambda x: [x] if (x.is_var() and x.is_arg()) else [])
    constants: tuple[ⲈOʙ] = property(lambda x: (x,) if (x.is_const() and x.is_arg()) else ())
    operators: tuple[Ⲉƒx] = property(lambda x: (x,) if x.is_op() else ())
    
    op: str = ""
    args: tuple[ˍʙᴀꜱᴇˍᴏᴘᴇʀᴀɴᴅ] = operands
    
    opdomains: tuple[tuple, ⲈSᴘ] = property(attrgetter("_domspec.__args__"))
    codomain: ⲈSᴘ = property(lambda self: self.opdomains[-1] if self.is_op(True) else self.domain)
    argdomains: ⲈSᴘ = property(lambda self: self.opdomains[:-1] if self.is_op(True) \
                                                                            else ((self.domain,) if self.is_var() else ()))
    
    is_valid_identifier = opjoint.is_valid_identifier
    def is_op(self, strict: bool=False):
        "Returns True if the symbol is an operator rather than an operand.  \n"\
        "If ‘strict’, only instances whose .domain is a _ⲈƒxGenericAlias object will return True."
        return False
        if (self in canonical_ops):  return True
        if (self in canonical_ops_inclusive) or (self.domain <= Ⲉƒx):
            if strict:  return (type(self.domain) is _ⲈƒxGenericAlias)
            return True
        return False
    def is_bool_relation(self, strict: bool=False):
        "Returns True if .is_op() and has a boolean codomain.  "\
        "If ʻstrictʼ, union domains like (Auto|Ⲉǃǃ) donʼt count."
        return False
        if self.is_op(strict=True):
            codomain = self.codomain
            if (not strict) and isinstance(codomain, ABCD_UnionSet):
                return (Ⲉǃǃ <= codomain)
            return (codomain <= Ⲉǃǃ)
        return False
    
    def is_arg(self):
        "Returns True if the symbol is a non-operator operand."
        return (not self.is_op())
    def is_var(self):
        "Returns True if the symbolʼs referent is Unknown."
        return (self.value is Unknown)
    def is_const(self):
        "Returns True if the symbolʼs referent is not unfinite."
        return (not isunfinite(self.value))
    
    def get_nin(self):
        "Returns the arity of an operator symbol, or for operands, returns 1 for vars and 0 for consts."
        if (not self.is_op(False)):  return int(self.is_var())
        domain = self.domain
        if (type(domain) is not _ⲈƒxGenericAlias):  return mathꓸinf
        argdomains = self.argdomains
        return mathꓸinf if (... in argdomains) else len(argdomains)
    nin: int = property(lru_cacheᐩᐩ(get_nin))
    
    _op_decomposition_ref: dict = {}
    op_decompositiion: tuple|None = property(_op_decomposition_ref.get,  doc=\
                "The base operator and bound operands that compose a compound op.")
    
    @classmethod
    def _get_opjoints(cls, strict: bool=False): #, no_tuplekeys: bool=True):
        return {k: v for k,v in cls._instances.items() if v.is_op(strict)}
    
    _instances: dict[tuple, str] = {}
    __class_getitem__ = staticmethod(_instances.get)
    def __new__(cls, symbol: str, value: object=Unknown, domain: DomainType=Auto, 
    *, _cache: bool=True, _check_syntax: bool=True):
        nodomain = (domain is Auto)
        if _cache:
            if existing := cls[symbol]:
                if nodomain:  return existing
        
        S = type(symbol)
        if (S is not str):
            if (value is Unknown):
                value = get_value(symbol)
            symbol = get_name(symbol)
        if nodomain:
            domain = Object if (value is Unknown) else get_domain(value)
        elif nodomain := (not isinstance(domain, DomainTypage)):
            domain = deduce_domain(domain)
        
        if _check_syntax \
        and (value is Unknown) and (not cls.is_valid_identifier(symbol)):
            raise SyntaxWarning(\
            "unknown variables should only be given identifier names (%r)" % symbol)
        
        if _cache:
            key = (symbol, domain)
            if nodomain:
                if self := cls[key]:  return self
         
        self = str.__new__(cls, symbol)
        self._referent = value
        self._domspec = domain
        
        if _cache:
            cls._instances[key] = self
            if (existing is None):
                cls._instances[symbol] = self
        return self
    
    def __repr__(self):
        sym = self.sym
        var0 = self.__class_getitem__(sym)
        if (var0 is self) or (var0.domain is ⲈOᴠ):
            if self.is_valid_identifier():  return sym
            return f"opstr[{sym!r}]"
        return f"opstr[{sym!r}][{self.domain}]"
    __str__ = str.__str__
    
    __hash__ = str.__hash__
    
    def __iter__(self):  yield self.symbol
    def __len__(self):  return 1
    
    def __contains__(self, other):  return (self == other)
    
    def __bool__(self):  return True
    '''
    def __getattribute__(self, name: str):
        try:  return object.__getattribute__(self, name)
        except AttributeError:
            if (type(name) is str):
                if (len(name) >= 4):    raise
            elif (not isinstance(name, str)):  raise
            return self._getattr_(name)'''
    
    def __getitem__(self, key):
        if (key is None) or (key == 0) or (key == ǀꓽꓽǀ):  return self
        if (key is NotImplemented):  return NotImplemented
        T = type(key)
        if (T not in (list, bytes, int, slice)):
            if issubclass(T, DomainTypage):  return opstr(self.sym, self.value, key)
            if isinstance(key, dict):  return self.replacements(key)
        if (T is list):
            key = nested_indices(key)
        return self._getitem_(key)
    
    def __call__(self, *args):  return _opjoin_('()', self, args)
    
    __call__ = _opjoin_
    #property(attrgetter("_opjoin_")) 
   
    def match(self, other, *, _matched: dict=None):
        if (_matched is None):
            _matched = {}
        elif (self in _matched):  return (_matched[self] == other)
        v0 = get_value(self, True)
        v1 = get_value(other, True)
        #####################
        if (self.is_op(strict=not False)):
            if (isinstance(other, (opstr, opjoint)) and other.is_op(strict=not False)):
                if (v0 is Unknown) or (v0 is Undefined):
                    if matches := (self.nin == other.nin):
#                        d0 = self.domain
#                        d1 = other.domain
#                        matches = (d0.__origin__ >= d1.__origin__) \
#                                    and all((p is ...) or (... is q) or (p >= q) \
#                                            for p, q in zip(d0.__args__, d1.__args__))
                        d0 = self.codomain
                        d1 = other.codomain
                        matches = ((d0 is Auto) or (d1 is Auto) or (d0 is Object) or (d0 >= d1))\
                                    and all((p is ...) or (... is q) or (p >= q) \
                                            for p, q in zip(self.argdomains, other.argdomains))
                else:
                    matches = (self == other)
            else:
                matches = (v0 is v1) or (v0 ==  v1)
            #####################
        elif (v0 is Unknown):
            d0 = self.domain
            d1 = get_domain(other)
            matches = ((d0 >= d1) \
                                or ((not isunfinite(v1)) and (v1 in d0))) \
                       and ((not (d1 <= Ⲉƒx)) or (d0 <= Ⲉƒx))
        else:
            matches = (v0 is v1) or (v0 ==  v1)
        
        if (matches is True):
            _matched[self] = other
        return matches
    
    def replace(self, old, new):
#        if (not isinstance(new, ˍʙᴀꜱᴇˍᴏᴘᴇʀᴀɴᴅ)):
#            new = opstr(new)
        if (self == old):  return new
        return self
    
    @lru_cacheᐩᐩ
    def as_function(self, mode: str="literal"):
        return _ident_(self).as_function(mode=mode)
    _f: function = property(as_function)
    
    opjoint.match = match
    opjoint.replace = replace
    opjoint.as_function = as_function




#_opjoin_ = ᴏᴘꜱ._opjoin_ = opjoint._opjoin_ = opjoint.__call__ = _opjoin_
#    = copy_function(_opjoin_, closure=(cell(optupl),))
_opjoin_.__globals__['optupl'] = optupl
ᴏᴘꜱ.optupl = optupl



[ᴏᴘꜱ.canonical_ops.__setitem__(k, opjoint[k]) for k in canonical_ops]
[ᴏᴘꜱ.semicanonical_ops.__setitem__(k, opjoint[k]) for k in semicanonical_ops]
[ᴏᴘꜱ.canonical_ops_inclusive.__setitem__(k, opjoint[k]) for k in canonical_ops_inclusive]
[ᴏᴘꜱ.noncanonical_ops.__setitem__(k, opjoint[k]) for k in noncanonical_ops]

#print("opstr._instances:", *opstr._instances.items(), '', f'{len(opstr._instances) = }', sep='\n    ')
#print("ᴏᴘꜱ.globals():", *ᴏᴘꜱ.__dict__.items(), sep='\n    ')

opstr.op = opjoint[opstr.op]


@ꓸꓸinternedꓸꓸ
def assign_symbolicmethod(op: opstr, sundername: str, dundername: str=None, include_reverse: bool=False, inheritance: opstr='log'):
    sunder = _sunder_op(op)
    sunder.__set_name__(ˍꜱʏᴍʙᴏʟɪᴄᴛᴇʀᴍ, sundername)
    nin = op.nin
    if (nin == 2):
        __op__ = ᴏᴘꜱ.proxybinopmethod(sunder, \
                            dundername=dundername, include_reverse=include_reverse)
        if include_reverse:
            __op__, __rop__ = __op__
    else:
        __op__ = ᴏᴘꜱ.proxyunarymethod(sunder, \
                            dundername=dundername, n_ary=(nin != 1))
    ops_precedences[op.sym] = ops_precedences[inheritance]
    #opsyms_formatter_ref_symbolic[op.sym] = opsyms_formatter_ref_symbolic[inheritance]
    _sunder_op.finalize()
    ꓸ
    return dict(vars())




# ⧸  ⌠ͱⱶⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷͱⱶ⌡  ⧹ 
'    ________________ Results: ________________    \
        tester_A [t0]:  107.83378  (t0/t0) = 1.00000    \
        tester_B [t1]:  116.70831  (t1/t0) = 1.08230    \
        \
    ________________ Results: ________________    \
        tester_B [t0]:  87.04841  (t0/t0) = 1.00000    \
        tester_A [t1]:  108.03525  (t1/t0) = 1.24109    \
'
"    After changing from _getitem_iter to nested_iterable.__getitem__:"
'    ________________ Results: ________________    \
        tester_B [t0]:  51.76438  (t0/t0) = 1.00000    \
        tester_A [t1]:  112.29796  (t1/t0) = 2.16941    \
'
"    Since restructuring:"
'______________________________ MetaResults: ______________________________\
        tester_B [t0]:  101.22530  (t0/t0) = 1.00678    \
        tester_A [t1]:  111.08434  (t1/t0) = 1.10798    \
___________________________________________________________________________\
'
#'  ⧹  ⌠ͱⱶⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷͱⱶ⌡  ⧸ 

def _test():
    global ꓽprint, ʟᴏɢ, Ꞌ
    #ꓽprint = print
    
    ʟᴏɢ = infix((opjoint['log'],))
    Ꞌ = quiktyp(base=int, rsub=lambda b,a: (a**-b), radd=lambda b,a: (a**+b), instantiate=False)(1)
    
    _test_0()
    
    #ꓽprint = argskwargs
    return _test_optimization()



def _test_optimization():
    from time import perf_counter_ns as pfc
    from itertools import cycle, product, starmap
    sys.path.append('/storage/emulated/0/Documents/Pydroid3/packaging/projects/opmath-project/')
#    from pythonstuff.__ꕺ__.clutter.ᴀʙꜱᴛʀᴀᴄᴛɪᴏɴꜱ import opstr as opstr_a, optupl as optupl_a
    from opmath.ᴀʙꜱᴛʀᴀᴄᴛ import opstr as opstr_a, optupl as optupl_a
    opstr_a.__name__ = 'opstr_a'
    optupl_a.__name__ = 'optupl_a'
    
    def g_tester(func: function, argslist: tuple, tag: str|int=None):
        if (tag is None):
            #tag = get_name(func) + '_' + 
            tag = get_name(type(argslist[0][0]))
        getargs = cycle(argslist).__next__
        def _tf(n: int):
            for _ in range(n):
                args = getargs()
                t0, out, t1 = pfc(), func(*args), pfc()
                _tfꓸ_outputs.append((args, out))
                yield (t1 - t0) / 1_000
        rename_function(_tf, f"tester_{tag}")
        _tf._outputs = _tfꓸ_outputs = []
        return _tf
    
    generator = type(lambda: (yield from ())())
    
    def stats(times: generator):
        times = tuple(times)
        avg = sum(times) / len(times)
        return times, avg
    
    def run_tests(*testers: Ⲉƒx, ncycles: int=1<<16):
        data = [(tf, *stats(tf(ncycles))) for tf in testers]
        data.sort(key=itemgetter(-1), reverse=False)
        best = data[0]
        tf_best, _, avg_best = best
        output = {}
        print("    ________________ Results: ________________")
        for i, (tf, tls, avg) in enumerate(data):
            ratio = avg/avg_best
            print(f"{tf.__name__:>16} [t{i}]:  {avg:.5f}  (t{i}/t0) = {ratio:.5f}")
            output[tf] = (i, avg, ratio)
        return output
    
   

    ʟᴏɢ = infix((opjoint['log'],))
    Ꞌ = quiktyp(base=int, rsub=lambda b,a: (a**-b), radd=lambda b,a: (a**+b), instantiate=False)(1)
    
    varnames = "abcdefghijklmnopqrstuvwxyz"
    
    argslist_a = [opstr_a(ch) for ch in varnames]
    argslist_b = [opstr(ch) for ch in varnames]
    
    argslist_a = tuple(product(argslist_a, repeat=3))
    argslist_b = tuple(product(argslist_b, repeat=3))
    
    
    def tfunc(a, b, c):
        x = (((-a + b) * (1/c))-Ꞌ)|ʟᴏɢ|2
        return x[x.indices]
    
    tfunc_a = g_tester(tfunc, argslist_a, tag='A')
    tfunc_b = g_tester(tfunc, argslist_b, tag='B')
    
    scoresheet = {k: [v] for k, v in run_tests(tfunc_a, tfunc_b, ncycles=(1<<12)).items()}
    for _ in range(7):
        tfunc_a, tfunc_b = tfunc_b, tfunc_a
        scores = run_tests(tfunc_a, tfunc_b, ncycles=(1<<12))
        for k, v in scores.items():
            scoresheet[k].append(v)
    
    print("___________________________________________________________________________")
    print("______________________________ MetaResults: ______________________________")
    for k, v in list(scoresheet.items()):
        totals = [0, 0, 0]
        ranks = []
        for rank, avg, ratio in v:
            ranks.append(rank)
            totals[1] += avg
            totals[2] += ratio
#            totals[0][0].append()
        leng = len(v)
        totals[1] /= leng
        totals[2] /= leng
        _, tot_avg, tot_ratio = totals
        scoresheet[k] = (tot_avg, tot_ratio)
        #assert (len(set(ranks)) == 1), ranks
    scoresheet = sorted(scoresheet.items(), key=lambda kv: (kv[1][1]))
    for i, (tf, (tot_avg, tot_ratio)) in enumerate(scoresheet):
        print(f"{tf.__name__:>16} [t{i}]:  {tot_avg:.5f}  (t{i}/t0) = {tot_ratio:.5f}")



def _test_0():
    import functools, operator
    from itertools import cycle
    
        
    def eprint(string: str):
        print(string)
        string = string.split(' = ')[1]
        try:  return print(f"eval({string!r}) = \\\n    {eval(string)!r}")
        except Exception as exc:  return print(f"eval({string!r}) = \\\n    {exc!r}")
    
    a, b, c = map(opstr, "abc")
    f, g, h = map(opstr, "fgh")
    x, y, z = map(opstr, "xyz")
    
    
    varlist = a, b, c, x, y, z
    _sum = lambda *args:  functools.reduce(operator.__add__, args, 0)
    
    optupl.__str__ = optupl.__repr__
    optupl.__format__ = lambda self, fspec='': str(tuplify(self, tuplify_as=tuple)) if (fspec=='ᴛ') else str(self)
    
    
    from math import ceil,trunc,floor
        
    zprint = print
    print()
    print(f"\n{(a**-1 + b**2)   =   !s}")
    print(f"{(a**-1 + b**2)   =   :ᴛ}")
    print(f"\n{(a**-1 + b**2)[[1, 2]]   =   !s}")
    print(f"{(a**-1 + b**2)[[1, 2]]   =   }")
    print(f"\n{_log_(ceil(a)-Ꞌ, b.imag**2)   =   !s}")
    print(f"{_log_(ceil(a)-Ꞌ, b.imag**2)   =   :ᴛ}")
    print(f"\n{f(x)[a*b, 2 - g(z, 2/y)]   =   !s}")
    print(f"{f(x)[a*b, 2 - g(z, 2/y)]   =   :ᴛ}")
    print(f"\n{(ceil(a)-Ꞌ|ʟᴏɢ|b.imag**2)   =   !s}")
    print(f"{(ceil(a)-Ꞌ|ʟᴏɢ|b.imag**2)   =   :ᴛ}")
    print()





if __name__ == '__main__':
    
    ⲉꓽꓽꓽꓽⰵ = "ⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷ"
    ǁꓽǂꓽʜꓽꓽᴇꓽꓽᴀꓽꓽᴅꓽꓽᴇꓽꓽʀꓽǂꓽͱ = f"\n ⟋⌿ ⧸  ⌠ͱⱶ{ⲉꓽꓽꓽꓽⰵ*2}ͱⱶ⌡  ⧹ ⍀⟍"
    ⱶꓽǂꓽꜰꓽꓽᴏꓽꓽᴏꓽꓽᴛꓽꓽᴇꓽꓽʀꓽǂꓽǁ = f" ⟍⍀ ⧹  ⌠ͱⱶ{ⲉꓽꓽꓽꓽⰵ*2}ͱⱶ⌡  ⧸ ⌿⟋ \n"
    ǁꓽǂꓽǀͰꔷ = method(print, ǁꓽǂꓽʜꓽꓽᴇꓽꓽᴀꓽꓽᴅꓽꓽᴇꓽꓽʀꓽǂꓽͱ)
    Ⱶꔷǀꓽǂꓽǁ = method(print, ⱶꓽǂꓽꜰꓽꓽᴏꓽꓽᴏꓽꓽᴛꓽꓽᴇꓽꓽʀꓽǂꓽǁ)
    
    print('\n\n\n')
    
    ǁꓽǂꓽǀͰꔷ()
    _test()
    Ⱶꔷǀꓽǂꓽǁ()
    
    print("\n\n")
    exit()
