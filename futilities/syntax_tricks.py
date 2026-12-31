
import sys
from _collections import _tuplegetter
from math import floor, ceil, trunc
from operator import itemgetter, attrgetter, __call__
from itertools import chain
from functools import reduce

from ..abcd import ABCDMeta, Iterable
from .aliases import function, method, mappingproxy
from .miscellaneous_debris import rename_function, copy_function


__all__ = []
def ꓸꓸinternꓸꓸ(ˍˍᴀʟʟˍˍ: list, /, *names: str):
    if names:  return ˍˍᴀʟʟˍˍ.extend(names)
    return (lambda f: (ˍˍᴀʟʟˍˍ.append(f.__name__) or f))
ꓸꓸinternꓸꓸ = method(ꓸꓸinternꓸꓸ, __all__)
ꓸꓸinternedꓸꓸ = ꓸꓸinternꓸꓸ()



@ꓸꓸinternedꓸꓸ
class AbstractOperatorHack(metaclass=ABCDMeta):
    _abc_registry: set[type|object] = set()
    @classmethod
    def __contains__(cls, item):
        if (not isinstance(item, type)):
            if (item in cls._abc_registry):  return True
            item = type(item)
        return (item in cls._abc_registry) or issubclass(item, cls)
    @classmethod
    def _op_hack_decorator(cls, subclass: type):
        cls._abc_registry.add(subclass)
        return subclass
operator_hack = AbstractOperatorHack._op_hack_decorator
ꓸꓸinternꓸꓸ('operator_hack')

opmethodnames = ['__doc__', '__getattribute__', 
    '__setattr__', '__delattr__', '__get__', '__set__', '__delete__',
    '__getitem__', '__setitem__', '__delitem__', 
    '__class_getitem__', '__call__', 
    '__contains__', '__len__', '__iter__', '__reversed__', 
    '__str__', '__repr__', '__format__', 
    '__bool__', '__int__', '__float__', '__complex__', '__bytes__', 
    '__floor__', '__ceil__', '__trunc__', '__round__', 
    '__abs__', '__invert__', '__neg__', '__pos__', '__mulinv__', 
    '__eq__', '__ne__', '__lt__', '__gt__', '__le__', '__ge__', 
    '__or__', '__and__', '__xor__', '__lshift__', '__rshift__', '__matmul__', '__add__', '__sub__', '__mul__', '__truediv__', '__pow__', '__floordiv__', '__mod__', '__divmod__', 
    '__ror__', '__rand__', '__rxor__', '__rlshift__', '__rrshift__', '__rmatmul__', '__radd__', '__rsub__', '__rmul__', '__rtruediv__', '__rpow__', '__rfloordiv__', '__rmod__', '__rdivmod__', 
    '__ior__', '__iand__', '__ixor__', '__ilshift__', '__irshift__', '__imatmul__', '__iadd__', '__isub__', '__imul__', '__itruediv__', '__ipow__', '__ifloordiv__', '__imod__', '__idivmod__', 
    ]

opmethodnames_ref = {
    'doc': '__doc__', 
    getattr: "__getattribute__", setattr: "__setattr__", delattr: "__delattr__",
    ':': "__get__", ':=': "__set__", 'del': "__delete__", 'del ': "__delete__", 
    '.': '__getattribute__', '.=': "__setattr__", 'del .': "__delattr__", 
    '[]': '__getitem__', '[]=': '__setitem__', 'del []': '__delitem__',  
    '[T]': '__class_getitem__', 'cls_getitem': '__class_getitem__', 
    '()': '__call__', 
    'in': '__contains__', ' in ': '__contains__', 
    len: "__len__", iter: "__iter__", reversed: "__reversed__", 
    str: "__str__", repr: "__repr__", format: "__format__", 
    bool: "__bool__", int: "__int__", float: "__float__", complex: "__complex__", bytes: "__bytes__", 
    floor: "__floor__", ceil: "__ceil__", trunc: "__trunc__", 
    round: "__round__", abs: "__abs__", 
    '~': '__invert__', '-': '__neg__', '+': '__pos__', '**-1': '__mulinv__', '1/': '__mulinv__', 
    '==': '__eq__', '!=': '__ne__', '<': '__lt__', '>': '__gt__', '<=': '__le__', '>=': '__ge__', 
    
    #'or_': '__or__', 'and_': '__and__', 
    }|{f"{['','r',''][ꘌ]}{ꕺ}{['','','='][ꘌ]}": f"__{['','r','i'][ꘌ]}{μ}__".replace('___', '__') \
            for ꘌ in range(3)
                for ꕺ, μ in {'|': 'or_', '&': 'and_', '^': 'xor', 
                                    '<<': 'lshift', '>>': 'rshift', '@': 'matmul', 
                                    ' + ': 'add', ' - ': 'sub', '*': 'mul', '/': 'truediv', '**': 'pow', 
                                    '//': 'floordiv', '%': 'mod', '/%/': 'divmod', }.items()
    } | {k.strip('_'): k for k in opmethodnames
    } | {k.strip('_') + ('_'): k for k in opmethodnames}
opmethodnames_ref.pop('or')
opmethodnames_ref.pop('and')
opmethodnames_ref = mappingproxy(opmethodnames_ref)
opmethodnames_ref_keys_isdisjoint = opmethodnames_ref.keys().isdisjoint
opmethodnames_ref_keys_intersect = opmethodnames_ref.keys().__and__
ꓸꓸinternꓸꓸ("opmethodnames", "opmethodnames_ref")
@ꓸꓸinternedꓸꓸ
def quiktyp(name: str="_ᴄʟꜱ", base: type=None, namespace: dict=None, 
*, bases: tuple[type]=(), metaclass: type=ABCDMeta, instantiate: bool=None, **kwargs):
    """
    Convenience definer for quick nasty types.
        name : str, optional
            The name of the type.
        base : type, optional
            The type to inherit from, if any.  Will be prepended to bases, if provided.
        namespace : dict, optional
            The namespace to be passed to metaclass(name, bases, ‘namespace’).  If any kwargs
            are provided, they will be added to the namespace with priority.
        *,
        bases: tuple[type], optional
        metaclass: type (:= abcd.ABCDMeta)
            The metaclass to be called in ‘metaclass’(name, bases, namespace).  (†)
        instantiate: bool (:= True if no base or bases, otherwise False)
            Whether to return an instance of the new class, or the class itself.
        **kwargs
            Any custom keyword arguments to be added to the namespace.  (†)
    
    (†):  How to leverage namespace key aliases ('mul'==>'__mul__', 'or_'==>'__or__', etc.):
        There is a global dictionary of shortcuts for dunder names called “opmethodnames_ref” 
    (mostly just the names stripped of underscores like in the operator module, but some other
    alias keys also exist).  Any names, symbols, or other keys found in opmethodnames_ref will 
    be converted in the namespace via:
            namespace[opmethodnames_ref[key]] = namespace.pop(key)
    Just to make the inline definitions a little cleaner and easier with the same result:
            >>> def nthroot(x, y): (y**x**-1)
            >>> def reverse_nthroot(x, y): (x**y**-1)
            >>>
            >>> t0 = quiktyp('√', int, \
            >>>                 __xor__=nthroot,     __rxor__=reverse_nthroot)
            >>> x = t0(3)
            >>> x^8, x^27
            (2.0, 3.0)
            >>>
            >>> t1 = quiktyp('√', int, \
            >>>                 xor=nthroot,     rxor=reverse_nthroot)
            >>> x = t1(3)
            >>> x^8, x^27
            (2.0, 3.0)
            >>> 
            >>> t1.xor
            AttributeError: type object '√' has no attribute 'xor'
            >>> (t0.__dict__ == t1.__dict__)
            True
    
    """
    if type(name) is not str:
        name, base, namespace = sorted([name, base, namespace], key=lambda x: 
                                                                    (isinstance(x, type) - isinstance(x, dict)))
    if (base is not None):
        bases = base if (type(base) is tuple) else (((base,)+bases) if bases else (base,))
    if (instantiate is None):
        instantiate = (not bases)
    if (namespace is None):
        namespace = (kwargs or {})
    elif kwargs:
        namespace.update(kwargs)
    if ('op_eval_priority' not in namespace):
        namespace['op_eval_priority'] = 20
    if not (bases or ꓸˮ_ns_reprstrchecker(namespace)):
        namespace['__repr__'] = lambda self: f"{name}()"
    if commonkeys := opmethodnames_ref_keys_intersect(namespace):
        namespace.update({opmethodnames_ref[k]: namespace.pop(k) for k in commonkeys})
    T = operator_hack(metaclass(name, bases, namespace))
    return T() if instantiate else T
ꓸˮ_ns_reprstrchecker = frozenset({'__repr__', '__str__', '__format__'}).intersection

@ꓸꓸinternedꓸꓸ
def rightarg_passthrough(func: function):
    """
    Convenience hack for quiktyp methods which makes a static unary function assigned to a binary operator recieve the right-hand/ʻotherʼ parameter.
        >>> ᴘǃ = quiktyp('ᴘǃ', and_=print)
        >>> ᴘǃ & ((1,2,3))
        ᴘǃ() (1, 2, 3)
        >>> ᴘǃ = quiktyp('ᴘǃ', and_=lambda _,x: print(x))
        >>> ᴘǃ & ((1,2,3))
        (1, 2, 3)
        >>> ᴘǃ = quiktyp('ᴘǃ', and_=rightarg_passthrough(print))
        >>> ᴘǃ & ((1,2,3))
        (1, 2, 3)

    There is also an operator hack called '_ꓹᯬ' that does the same thing using the (>) operator:
        >>> ᴘǃ = quiktyp('ᴘǃ', and_=_ꓹᯬ>print)
        >>> ᴘǃ & ((1,2,3))
        (1, 2, 3)
    """
    ǁꜰᴜɴᴄǁ = func
    def _passthru(_,x):  return ǁꜰᴜɴᴄǁ(x)
    _passthru.__name__ = getattr(ǁꜰᴜɴᴄǁ, '__name__', None) or str(ǁꜰᴜɴᴄǁ)
    return _passthru

#_ꓹᯬ = quiktyp("(gt_paßθru)", tuple, gt=property(itemgetter(0)), instantiate=0)((rightarg_passthrough,))
_ꓹᯬ = quiktyp("_ꓹᯬ-paßθru-type", tuple, gt=rightarg_passthrough(rightarg_passthrough), instantiate=True, doc=rightarg_passthrough.__doc__)

operator_hack(_ꓹᯬ)
ꓸꓸinternꓸꓸ("_ꓹᯬ")


@ꓸꓸinternedꓸꓸ
@operator_hack
class Slicer(tuple):
    """
    What is this, and what does it do?
        >>> ǂ
        <class 'opmath.futilities.syntax_tricks.Slicer'>
        >>> ǂ[1::-1]
        slice(1, None, -1)
        >>> ǂ[1::-1, ~0xffff, ...]
        (slice(1, None, -1), -65536, Ellipsis)
        >>> ǂ()
        ()
        >>> ǂ()[0, -1], \\
                ǂ()[0][-1], \\
                ǂ([0, -1])
        ((0, -1), (0, -1), (0, -1))
    
    What else can it do?
        >>> sli = ǂ([0, -1])    ##  OR  ǂ()[0, -1]  OR  _ǂ([0, -1])  OR  Slicer([0, -1])
        >>> sli[1]
        (0, -1, 1)
        >>> sli.ǀ1ǀ     ##  OR  sli._ǀ1ǀ
        -1
        >>> sli.ǁ[1]     ##  OR  sli._ǁ[1]
        -1
        >>> sli @ 1
        -1
        >>> sli[sli]
        (0, -1, (0, -1))
    
    Any practical uses?
        >>> tup = ('abc', '123', 'αβγ')
        >>> sli = ǂ[1::-1]
        ('123', 'abc')
        
        >>> ǂ()[0](tup)
        'abc'
        >>> ǂ()[-1](tup)
        'αβγ'
        >>> ǂ()[0, -1] | tup
        ('abc', 'αβγ')
   
    """
    op_eval_priority: int = 20
    
    def __class_getitem__(cls, key):  return key
    ǀ0ǀ, ǀ1ǀ, ǀ2ǀ, ǀ3ǀ = [_tuplegetter(i, f"subkey at index {i}.") for i in range(0,4)]
    _ǀ0ǀ, _ǀ1ǀ, _ǀ2ǀ, _ǀ3ǀ = ǀ0ǀ, ǀ1ǀ, ǀ2ǀ, ǀ3ǀ
    ǁ = property(tuple)
    _ǁ = ǁ
    def __getitem__(self, key):
        if (type(key) is not tuple):
            key = (key,)
        return ǂ(chain(self, key)) if self else ǂ(key)
    def itemgetter(self):  return itemgetter(*self)
    def __or__(self, other):  return itemgetter(*self)(other)
    def __call__(self, other):  return other[self.ǀ0ǀ] if (len(self) == 1) else other[*self]
    __matmul__ = tuple.__getitem__

_ǂ = ǂ = Slicer
ꓸꓸinternꓸꓸ('ǂ', '_ǂ')
'ʻꓼʼ'


@ꓸꓸinternedꓸꓸ
@operator_hack
class infix(tuple):
    """
    Operator hack for creating custom operators from unicode identifiers.
       >>> from math import log
       >>> ʟᴏɢ = infix((log,))
        >>> ʟᴏɢ|2
        0.6931471805599453
        >>> 25|ʟᴏɢ|5
        2.0
    
    Infixing works as above with any of these operators:    |, /
    
    And in reverse with any of these operators:    ^, -
    
    Successive currying for n-ary functions can be done using:    &, >>, <<
        >>> ᴏᴘ = infix((operator.truediv,))
        >>> a, b, c, d = map(math.exp2, range(1,5))
        >>>
        >>> a&ᴏᴘ&b&c
        (<built-in function truediv>, 2.0, 4.0, 8.0)
        >>> a>>ᴏᴘ>>b>>c
        (<built-in function truediv>, 2.0, 4.0, 8.0)
        >>> a<<ᴏᴘ<<b<<c
        (<built-in function truediv>, 8.0, 4.0, 2.0)
    
    With unary ops triggering a no-args call:    +, -. ~
        >>> ~(a&ᴏᴘ&b&c)
        0.0625
        >>> ~(a<<ᴏᴘ<<b<<c)
        1.0
    
    And can be extended by assigning  .bind_left() and .bind_right()//.call_right() 
    to the desired reverse and forward dunders:
        >>> infix.__radd__ = infix.bind_left
        >>> infix.__add__ = infix.call_right
        >>> 25+ʟᴏɢ+5
        2.0
    
    """
    op_eval_priority: int = 20
    
    def bind_left(self, left):
        if args := self[1:]:  return infix((self[0], left, *args))
        return infix((self[0], left))
    def bind_right(self, right):  return infix((*self, right))
    
    def call_right(self, right):  return __call__(*self, right)
    def call_null(self):
        try:  return __call__(*self)
        except (TypeError, ValueError):  return reduce(self[0], self[1:])
    
    __ror__ = __rtruediv__ \
    = __xor__ = __sub__ \
    = __rand__ = __rrshift__ = __rlshift__ = __lshift__ \
        = bind_left
    
    __or__ = __truediv__\
    = __rxor__ = __rsub__ \
        = call_right
    
    __and__ = __rshift__ \
        = bind_right
    
    __pos__ = __neg__ = __invert__ \
        = call_null


ǀꓽꓽǀ = ǂ[::]
ǀ1ꓽꓽǀ = ǂ[1::]
_itemget_ǀꓽꓽᐨ1ǀ = itemgetter(ǂ[::-1])
_itemget_ǀ1ꓽǀ = itemgetter(ǀ1ꓽꓽǀ)
_itemget_ǀ0ꓹ1ꓽǀ = itemgetter(*ǂ[0, 1::])
_itemget_ǀ0ꓽᐨ1ꓹᐨ1ǀ = itemgetter(*ǂ[0:-1:, -1])

ꓸꓸinternꓸꓸ("_itemget_ǀꓽꓽᐨ1ǀ", "_itemget_ǀ1ꓽǀ", "_itemget_ǀ0ꓹ1ꓽǀ", "_itemget_ǀ0ꓽᐨ1ꓹᐨ1ǀ", "ǀꓽꓽǀ", "ǀ1ꓽꓽǀ")


@ꓸꓸinternedꓸꓸ
def argsandkwargs(*args, **kwargs):
    "\n    Function that simply constructs a tuple and a dict from positional and keyword arguments."'''
        >>> argskwargs(-3, -2, -1, a=0, b=1, c=2)
        ((-3, -2, -1), {'a': 0, 'b': 1, 'c': 2})'''
    return (args, kwargs)

@ꓸꓸinternedꓸꓸ
def argskwargs(*args, **kwargs):
    "Like the “argsandkwargs()” function, but discards empty args/kwargs unless both are empty."
    if (not args):
        if kwargs:  return kwargs
    elif (not kwargs):  return args
    return (args, kwargs)

@ꓸꓸinternedꓸꓸ
def startuple(*args):  return args
@ꓸꓸinternedꓸꓸ
def kwgdict(**kwargs):  return kwargs


@ꓸꓸinternedꓸꓸ
def fprint(*strings: str, globals: dict=None, indent: int=2, sep='\n', **kwargs):
    """
    Dev tool for executing and printing string expressions for documentation examples
    of the format:
        f'{'    '*indent}>>> {string}\\n'\\
        f'{'    '*indent}{eval(string)}'
    So:
        fprint("x = 5", \\
                   "x ** 2", \\
                   "x - 2", \\
                   "del x", \\
                   indent=2)
    Should print:
        \'\'\'\\
        >>> x = 5
        >>> x ** 2
        25
        >>> x - 2
        3
        >>> del x\'\'\'
    """
    if (globals is None):
        globals = sys._getframe(1).f_back.f_globals or {}
    def _eval(string: str):
        if (string.startswith('del ') or string.startswith('def ')) \
        or ('\n' in string) or (' = ' in string): # and ꓸˮ_fprint_exec_checker(string)):
            exec(string, globals)
        else:  return eval(string, globals)
    gap = '    '*indent
    def _fpt(string: str):
        _gap = gap
        if ('>>>' in string):
            _gap, string = string.split('>>> ', 1)
        out = None
        _string = (string.split('#', 1)[0] if ('#' in string) else string)
        if (_string and (not _string.isspace())):
            out = _eval(_string)
        if ('\n' in string):
            string = string.replace('\n', f"\n{_gap}>>> ")
        if (out is None):  return f"{_gap}>>> {string}"
        return f"{_gap}>>> {string}\n{_gap}{out}"
    print(*map(_fpt, strings), sep=sep, **kwargs)
ꓸˮ_fprint_exec_checker = method(
        (lambda prefixes, string: any(map(string.__contains__, prefixes))), 
        ('\ndel ', '\ndef ', '\nclass '))

