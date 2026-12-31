
from itertools import repeat, chain
from operator import attrgetter, itemgetter, methodcaller, __eq__, is_, __contains__, countOf
import re

from ..abcd import ⲈIᴛ, Ⲉƒx
from .aliases import mappingproxy, function, method
from .miscellaneous_debris import rename_function, copy_function, sovereign, get_name
from .syntax_tricks import ǂ, ǀꓽꓽǀ, quiktyp, _ꓹᯬ



__all__ = []
def ꓸꓸinternalizeꓸꓸ(ˍˍᴀʟʟˍˍ: list, /, *names: str):
    if names:  return ˍˍᴀʟʟˍˍ.extend(names)
    return (lambda f: (ˍˍᴀʟʟˍˍ.append(get_name(f)) or f))
ꓸꓸinternꓸꓸ = method(ꓸꓸinternalizeꓸꓸ, __all__)
ꓸꓸinternedꓸꓸ = ꓸꓸinternꓸꓸ()

_attrget_ǀstartꓹstopꓹstepǀ = attrgetter("start", "stop", "step")


@ꓸꓸinternedꓸꓸ
def _get_nested_utils_typed(iterable_types: type|tuple[type]=(tuple, list), indices_type: type=list, **kwdefaults):
    "Because adding another parameter for iterable_types was not worth the overhead."
    
    if (type(iterable_types) is tuple):
        iterable_types = tuple(sorted(iterable_types, key=attrgetter("__name__")))
    
    def get_indices_b(iterable: ⲈIᴛ, *, flat=False, skip_nests=True): #, maxdepth: int=None):
        "Generate nested indices.  The '_b' suffix refers to using list[bytes] over the old list[tuple[int]]."
        return ǁɪɴᴅɪᴄᴇꜱˍᴛʏᴘᴇǁ(_get_indices_b(iterable, flat, skip_nests))#, maxdepth))
    def get_items_b(iterable: tuple, *, flat=False, skip_nests=True): #, maxdepth: int=None):
        "Generate elements of a nested tuple, including or skipping subtuples, flat or nested."
        return list(_get_items_b(iterable, flat, skip_nests))#, maxdepth))
    def get_indicesꓹitems_b(iterable: ⲈIᴛ, *, flat=False, skip_nests=True):
        "Generate elements of a nested iterable paired with their list[bytes] indices (like enumerate)."
        return list(_get_indicesꓹitems_b(iterable, flat, skip_nests))
    
    def get_indicesꓹitems_ext(iterable: ⲈIᴛ, *, skip_nests=True, 
    item_wrapper: function=None, out_as: type=list):
        "Extenxed, non-flat version of the get_indicesꓹitems_b() function."
        return out_as(_get_indicesꓹitems_ext(iterable, skip_nests, item_wrapper, out_as))
    
    get_indices_b.__kwdefaults__ = \
    get_items_b.__kwdefaults__ = \
    get_indicesꓹitems_b.__kwdefaults__ = \
    kwdefaults = dict({'flat':False,'skip_nests':True} | kwdefaults)
    
    def _get_indices_b(iterable: ⲈIᴛ, flat: bool, skip_nests: bool, _prefix: bytes=b''):
        "((helper for the get_indices_b() func))"
        for index, x in enumerate(iterable):
            if (_prefix is not None):
                index = (_prefix + index.to_bytes())
            if isinstance(x, ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ):
                if (not skip_nests):  yield index
                gen = _get_indices_b(x, flat, skip_nests, (index))
                (yield from gen) if flat else (yield ǁɪɴᴅɪᴄᴇꜱˍᴛʏᴘᴇǁ(gen))
            else:  yield index
    def _get_items_b(iterable: ⲈIᴛ, flat: bool, skip_nests: bool):
        "((helper for the get_items_b() func))"
        for item in iterable:
            if isinstance(item, ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ):
                if (not skip_nests):  yield item
                gen = _get_items_b(item, flat, skip_nests)
                (yield from gen) if flat else (yield list(gen))
            else:  yield item
    def _get_indicesꓹitems_b(iterable: ⲈIᴛ, flat: bool, skip_nests: bool, _prefix: bytes=b''):
        "((helper for the get_indicesꓹitems_b() func))"
        for index, item in enumerate(iterable):
            if (_prefix is not None):
                index = (_prefix + index.to_bytes())
            if isinstance(item, ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ):
                if (not skip_nests):  yield (index, item)
                gen = _get_indicesꓹitems_b(item, flat, skip_nests, index)
                (yield from gen) if flat else (yield list(gen))
            else:  yield (index, item)
    
    def _get_indicesꓹitems_ext(iterable: ⲈIᴛ, skip_nests: bool, 
    item_wrapper: function, out_as: type, _prefix: bytes=b''):
        "((helper for the get_indicesꓹitems_ext() func))"
        for index, item in enumerate(iterable):
            if (_prefix is not None):
                index = (_prefix + index.to_bytes())
            if isinstance(item, ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ):
                item = out_as(_get_indicesꓹitems_ext(item, skip_nests, item_wrapper, out_as, index))
                if skip_nests:  (yield item);  continue
            (yield item_wrapper(index, item) if item_wrapper else (index, item))
    
    def replace_nested(iterable: ⲈIᴛ, replacements: dict|ⲈIᴛ[tuple[object, object]]=None, 
    *, out_as: type=tuple, **kwargs):
        "Replace items in a nested iterable using a dict or sequence of pairs, wrapping the output and any subiterab6les using the ‘out_as’ parameter (:= tuple by default)."
        if (replacements is not None) and (not isinstance(replacements, dict)):
            if kwargs:
                 replacements = tuple(chain(replacements, kwargs.items()))
            #print(f"    (1) {replacements = }")
            replacer = method(_replacements_subiter, replacements)
        else:
            if (replacements is None):
                replacements = kwargs
            elif kwargs:
                replacements.update(kwargs)
            #print(f"    (2) {replacements = }")
            replacer = lambda x: replacements.get(x, x)
        return out_as(_replacenested_iter(iterable, replacer, out_as))
    def _replacenested_iter(iterable: ⲈIᴛ, replacer: Ⲉƒx[[object], object], out_as: type):
        for item in iterable:
            if isinstance(item, ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ):
                item = out_as(_replacenested_iter(item, replacer, out_as))
            yield replacer(item)
    
    def get_depth(iterable: ⲈIᴛ, *, _d=0):
        "Get the maximum depth of a nested iterable."
        if not (isinstance(iterable, ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ) and iterable):  return _d
        _d += 1
        return max(get_depth(item, _d=_d) for item in iterable)
    
    def get_size(iterable: ⲈIᴛ):
        "Returns the cumulative lengths of a nested iterable, == the number of non-iterable items."
        return (not (isinstance(iterable, ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ) and iterable) or sum(map(get_size, iterable)))
    
    def walk(iterable: ⲈIᴛ, maxdepth: int=-1, flat=True, skip_nests=True, skip_repeats=False, \
    *, _subiterables_seen: list=None):
        "Iterate through successive nested instances."
        if _subiterables_seen is None:
            _subiterables_seen = [iterable]
        if (maxdepth == 0):  yield iterable
        for item in iterable:
            if isinstance(item, ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ):
                if (not skip_nests):  yield item
                if not (skip_repeats and (item in _subiterables_seen)):
                    _subiterables_seen.append(item)
                    item = walk(item, maxdepth-1, flat=flat, \
                                        skip_nests=skip_nests, skip_repeats=skip_repeats, \
                                        _subiterables_seen=_subiterables_seen)
                    if flat:  yield from item
                    else:  yield tuple(item)
            else:  yield item
    
    vars_ = dict(vars())
     
    ǁɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱǁ = iterable_types
    ǁɪɴᴅɪᴄᴇꜱˍᴛʏᴘᴇǁ = indices_type
#    ǁᴏᴜᴛ_ᴀꜱǁ = itergetters_out_as
    
    suffix = 'ꓹ'.join(map(attrgetter("__name__"), iterable_types)) \
                if (type(iterable_types) is tuple) else iterable_types.__name__
    
    for k, f in vars_.items():
        if (type(f) is function):
            fname = f.__name__
            rename_function(f, f"{fname}_ǀ{suffix}ǀ")
            f.vars_ = mappingproxy(vars_)
            f.copy = method(copy_function, f)
    
    return vars_


_nested_utils_vars = _get_nested_utils_typed((tuple, list))

get_indicesꓹitems_ǀlistꓹtupleǀ = _nested_utils_vars["get_indicesꓹitems_b"]
get_indices_ǀlistꓹtupleǀ = _nested_utils_vars["get_indices_b"]
get_items_ǀlistꓹtupleǀ = _nested_utils_vars["get_items_b"]

get_indicesꓹitems_ext_ǀlistꓹtupleǀ = _nested_utils_vars["get_indicesꓹitems_ext"]

replace_nested_ǀlistꓹtupleǀ = _nested_utils_vars["replace_nested"]

get_depth_ǀlistꓹtupleǀ = _nested_utils_vars["get_depth"]
get_size_ǀlistꓹtupleǀ = _nested_utils_vars["get_size"]
walk_ǀlistꓹtupleǀ = _nested_utils_vars["walk"]

ꓸꓸinternꓸꓸ('get_indices_ǀlistꓹtupleǀ', 'get_items_ǀlistꓹtupleǀ', 'get_indicesꓹitems_ǀlistꓹtupleǀ', 'get_indicesꓹitems_ext_ǀlistꓹtupleǀ', 'replace_nested_ǀlistꓹtupleǀ', 'get_depth_ǀlistꓹtupleǀ', 'get_size_ǀlistꓹtupleǀ', 'walk_ǀlistꓹtupleǀ')


@ꓸꓸinternedꓸꓸ
def tuplify(iterable: ⲈIᴛ, *, iterable_types: type|tuple[type]=(tuple, list), tuplify_as: type=tuple, item_wrapper: Ⲉƒx=None):
    "Convert nested iterables into tuples (or whatever ‘tuplify_as’ is set to)."
    return tuplify_as(_tuplify(iterable, iterable_types, tuplify_as, item_wrapper))
def _tuplify(iterable: ⲈIᴛ, iterable_types: type|tuple[type], tuplify_as: type, item_wrapper: Ⲉƒx):
    for item in iterable:
        if not isinstance(item, iterable_types):
            yield item if (item_wrapper is None) else item_wrapper(item)
        else:  yield tuplify_as(_tuplify(item, iterable_types, tuplify_as, item_wrapper))


@ꓸꓸinternedꓸꓸ
def replace(ob, old, new):
    try:  return ob.replace(old, new)
    except (AttributeError, TypeError):  pass
    if (old == ob):  return new
    return ob

@ꓸꓸinternedꓸꓸ
def replaceitems(iterable: ⲈIᴛ, replacements: dict|ⲈIᴛ[tuple[object, object]]=None, out_as: type=tuple, 
**kwargs):
    "Replace items in a flat iterable using a dict or sequence of pairs, wrapping the output using the ‘out_as’ parameter (:= tuple by default)."
    if (replacements is None):
        replacements = kwargs
    elif isinstance(replacements, dict):
        if kwargs:
            replacements.update(kwargs)
    else:
        if kwargs:
            replacements = chain(replacements, kwargs.items())
        return out_as(map(method(_replacements_subiter, tuple(replacements)), iterable))
    return out_as(replacements.get(x, x) for x in iterable)

def _replacements_subiter(replacements: tuple[tuple[object, object]], item: object):
    print(replacements)
    for old, new in replacements:
        if (old == item):  return new
    else:  return item


"""
#int.from_bytes($type, /, bytes, byteorder='big', *, signed=False)
#int.to_bytes($self, /, length=1, byteorder='big', *, signed=False)
@ꓸꓸinternedꓸꓸ
@sovereign(base=bytes, ignore_from_cls_namespace=True)
class byteslice(bytes):
    start: int = property(itemgetter(0), "outermost coordinate")
    stop: int = property(itemgetter(1), "bottom coordinate")
    step: int = property(itemgetter(2), "increment")
    @classmethod
    def from_slice(cls, item: slice, /):  return bytes.__new__(cls, item.indices(256))
    def __new__(cls, start: int, stop: int=0xff, step: int=0x01, /):
        if (stop == 0xff) and (step == 0x01) and (type(start) is cls):  return start
        self = bytes.__new__(cls, (start, stop, step))
        return self
    def __str__(self):  return r'"\\{0:_x}\\{1:_x}\\{2:_x}"'.format(*self)
"""




@ꓸꓸinternedꓸꓸ
class nested_iterable(ⲈIᴛ):
    "Simple mixin for creating nested sequences.  The utilities created by the “_get_nested_utils_typed()” factory (get_depth(), get_indices(), get_items(), get_indicesꓹitems(), get_size(), & walk()) are, as the name suggests, bound to a type or tuple of types at definition.  The ones here (suffixed with +'ǀlistꓹtupleǀ') are so typed for convinient subclassing with either tuple or list, though this class mostly serves as a template and abstract base class internally."
    
    depth: int = property(get_depth_ǀlistꓹtupleǀ, \
                            doc="The depth of the most nested subtuple.")
    indices: list[bytes] = property(get_indices_ǀlistꓹtupleǀ, \
                            doc="Standard nested indices such that  self[indices] would reconstruct self.")
    items: list = property(get_items_ǀlistꓹtupleǀ, \
                            doc="Nested items as a list, not including subnests.")
    indicesꓹitems: list = property(get_indicesꓹitems_ǀlistꓹtupleǀ, \
                            doc="Nested (index, item) pairs like enumerate.")
    size: int = property(get_size_ǀlistꓹtupleǀ, \
                            doc="Number of all non-iterable objects within.")
    
    _kwdefs = {'flat':True,'skip_nests':False}
    get_indices: function = get_indices_ǀlistꓹtupleǀ.copy(kwdefaults=_kwdefs)
    get_items: function = get_items_ǀlistꓹtupleǀ.copy(kwdefaults=_kwdefs)
    get_indicesꓹitems: function = get_indicesꓹitems_ǀlistꓹtupleǀ.copy(kwdefaults=_kwdefs)
    walk: function = walk_ǀlistꓹtupleǀ.copy(kwdefaults=walk_ǀlistꓹtupleǀ.__kwdefaults__|_kwdefs)
    del _kwdefs
    
    _basetype: type = None
    _basetypeꓸ__getitem__: Ⲉƒx = None
    _basetypeꓸ__contains__: Ⲉƒx = None
    
    def __new__(cls, iterable: ⲈIᴛ):
        if (type(iterable) is cls):  return iterable
        bases = cls.__bases__
        return super().__new__(cls, ((cls(x) if isinstance(x, bases) else x) for x in iterable))
    
    def __init_subclass__(cls, *args, **kwargs):
        #print(f"{cls.__name__}.__init_subclass__(*{args}, **{kwargs})")
        if (cls._basetype is None):
            for basetype in cls.__bases__:
                if (basetype is nested_iterable):  continue
                if hasattr(basetype, "__getitem__"): break
            else:  raise TypeError("no base class found with inheritable __getitem__")
            type.__setattr__(cls, '_basetype', basetype)
            type.__setattr__(cls, '_basetypeꓸ__getitem__', basetype.__getitem__)
            type.__setattr__(cls, '_basetypeꓸ__contains__', basetype.__contains__)
    
    def __getitem__(self, indices: int|slice|bytes|tuple):
        if (indices is None) or (indices == ǀꓽꓽǀ):  return self
        T = type(indices)
        if T in (slice, int):
            try:
                item = self._basetypeꓸ__getitem__(indices)
            except IndexError as exc:
                if (T is int) and (indices >= 128):
                    item = self._basetypeꓸ__getitem__(indices - 256)
                else:  raise IndexError(exc.args + f"({indices=})")
            if isinstance(self, type(item)):  return type(self)(item)
            return item
        elif (T is bytes):
            item = self
            for index in indices:
                try:
                    item = item[index]
                except IndexError:
                    if (index < 128):  raise
                    else:
                        item = item[index - 256]
                if (not isinstance(item, nested_iterable)):  break
            return item
        elif (T is tuple):
            item = self
            for index in (indices):
                if (type(index) is slice):
                    indices_remaining = tuple(indices)
                    item = tuple(item[l][indices_remaining] for l in range(*index.indices(len(item))))
                    break
                item = item[index]
                if (not isinstance(item, nested_iterable)):  break
            return item
        elif (T in (list, nested_indices)):
            if indices and (indices[-1] is None):
                if ni := indices.index(None):
                    indices = indices[:ni]
            return type(self)(map(self.__getitem__, indices))
        elif (indices is None):  return self
        elif (indices is ...):  return type(self)((self,))
        return NotImplemented
    
    def __contains__(self, other):
        "Returns True if ‘other’ can be found anywhere nested in the instance."
        if self._basetypeꓸ__contains__(other):  return True
        _ɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱ = (list, tuple)
        for item in self:
            if isinstance(item, _ɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱ) and (other in item):  return True
        else:  return False
    
    def count(self, other):
        "Returns the how many occurrences of ‘other’ can be found nested in the instance."
        n = countOf(self, other)
        _ɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱ = (list, tuple)
        return sum(((isinstance(item, _ɪᴛᴇʀᴀʙʟᴇ_ᴛʏᴘᴇꜱ) and item.count(other)) for item in self), n)
    
    def index(self, other, count: int=0):
        if (other == self):  return b'' #None
        gen = (i for i, x in self.get_indicesꓹitems(flat=True, skip_nests=False) if (other==x))
        index = next(gen, NotImplemented)
        for _ in range(count):
            index = next(gen, NotImplemented)
        return index
        #return indexes[count] if indexes else NotImplemented
    '''
    def index(self, value, /, eq_func: function=operator.__eq__, **kwargs):
        "Returns the first nested index where ‘value’ can be found."
        try:  return next(self._indexes(memmethod(eq_func, value), **kwargs))
        except StopIteration:  raise IndexError("%r not found in %r" % (value, self))
    def _index(self, eq_method: method, flat=True, skip_nests=False, **kwargs):
        if eq_method(self):  yield None
        gen = get_indicesꓹitems(self, flat, skip_nests, **kwargs)
        for index, item in gen:
            if eq_method(item):  yield index
    '''
    def indexes(self, value, /, eq_func: Ⲉƒx=__eq__, **kwargs):
        "Generates all nested indices where ‘value’ can be found."
        #eq_method = method(eq_func, value)
        #return list(self._indexes(eq_method, **kwargs))
        return list(self._indexes(value, eq_func, **kwargs))
#    def _indexes(self, eq_method: method, flat=True, skip_nests=False, **kwargs):
    def _indexes(self, value, eq_func: Ⲉƒx=__eq__, flat=True, skip_nests=False, **kwargs):
        eq_method = method(eq_func, value)
        if eq_method(self):  yield b'' #None
        gen = self.get_indicesꓹitems(flat, skip_nests, **kwargs)
        for index, item in gen:
            if eq_method(item):  yield index
    
    replace_nested: function = replace_nested_ǀlistꓹtupleǀ
    
    def commutate(self):
        "Transform expression (X ꕺ Y) ==> (Y ꕺ X) via nested indexing."
        if (len(self) == 3):  return self[Commutate_indices]
        raise ValueError(f"Can only commutate binary (p ꕺ q) expressions; {self = };   {tuple(self) = }")
    def associate_left(self):
        "Transform expression (X ꕺ (Y ꕺ Z)) ==> ((X ꕺ Y) ꕺ Z)) via nested indexing."
        if (self[CanAssociateLeft_indices] == self):  return self[AssociateLeft_indices]
        raise ValueError("Expression must match (X ꕺ (Y ꕺ Z)) in shape.")
    def associate_right(self):
        "Transform expression ((X ꕺ Y) ꕺ Z) ==> (X ꕺ (Y ꕺ Z)) via nested indexing."
        if (self[CanAssociateRight_indices] == self):  return self[AssociateRight_indices]
        raise ValueError("Expression must match ((X ꕺ Y) ꕺ Z) in shape.")
    
    def distribute_ambi(self):
        "Transform expression (X ꕺ (Y ꔷ Z)) ==> ((X ꔷ Y) ꕺ (X ꔷ Z)) or "\
                                                 "((X ꔷ Y) ꕺ Z) ==> ((X ꔷ Z) ꕺ (Y ꔷ Z)) via nested indexing."
        if (self[CanDistributeLeft_indices] == self):  return self[DistributeLeft_indices]
        if (self[CanDistributeRight_indices] == self):  return self[DistributeRight_indices]
        raise ValueError("Expression must match (X ꕺ (Y ꔷ Z)) or ((X ꔷ Y) ꕺ Z) in shape.")
    def distribute_left(self):
        "Transform expression (X ꕺ (Y ꔷ Z)) ==> ((X ꔷ Y) ꕺ (X ꔷ Z)) via nested indexing."
        if (self[CanDistributeLeft_indices] == self):  return self[DistributeLeft_indices]
        raise ValueError("Expression must match (X ꕺ (Y ꔷ Z)) in shape.")
    def distribute_right(self):
        "Transform expression ((X ꔷ Y) ꕺ Z) ==> ((X ꔷ Z) ꕺ (Y ꔷ Z)) via nested indexing."
        if (self[CanDistributeRight_indices] == self):  return self[DistributeRight_indices]
        raise ValueError("Expression must match ((X ꔷ Y) ꕺ Z) in shape.")
    def un_distribute_ambi(self):
        "Transform expression ((X ꔷ Y) ꕺ (X ꔷ Z)) ==> (X ꕺ (Y ꔷ Z)) or "\
                                                 "((X ꔷ Z) ꕺ (Y ꔷ Z)) ==> ((X ꔷ Y) ꕺ Z) via nested indexing."
        if (self[CanUnDistributeLeft_indices] == self):  return self[UnDistributeLeft_indices]
        if (self[CanUnDistributeRight_indices] == self):  return self[UnDistributeRight_indices]
        raise ValueError("Expression must match (X ꕺ (Y ꔷ Z)) or ((X ꔷ Y) ꕺ Z) in shape.")
    def un_distribute_left(self):
        "Transform expression ((X ꔷ Y) ꕺ (X ꔷ Z)) ==> (X ꕺ (Y ꔷ Z)) via nested indexing."
        if (self[CanUnDistributeLeft_indices] == self):  return self[UnDistributeLeft_indices]
        raise ValueError("Expression must match ((X ꔷ Y) ꕺ (X ꔷ Z)) in shape.")
    def un_distribute_right(self):
        "Transform expression ((X ꔷ Z) ꕺ (Y ꔷ Z)) ==> ((X ꔷ Y) ꕺ Z) via nested indexing."
        if (self[CanUnDistributeRight_indices] == self):  return self[UnDistributeRight_indices]
        raise ValueError("Expression must match ((X ꔷ Z) ꕺ (Y ꔷ Z)) in shape.")






IndexwiseCopy_indices = (None)
CanCommutate_indices = ([0, 1, 2])
Commutate_indices = ([0, 2, 1])

CanAssociateLeft_indices = ([0, 1, [0,(2,1),(2,2)]])
AssociateLeft_indices = ([(2,0),[0,1,(2,1)],(2,2)])
CanAssociateRight_indices = ([0, [0,(1,1),(1,2)], 2])
AssociateRight_indices = ([(1,0),(1,1),[0,(1,2),2]])

CanDistributeLeft_indices = ([0, 1, [(2,0),(2,1),(2,2)]])
DistributeLeft_indices = ([(2,0), [0,1,(2,1)], [0,1,(2,2)]])
CanUnDistributeLeft_indices = ([0, [(1,0),(1,1),(1,2)], [(1,0),(1,1),(2,2)]])
UnDistributeLeft_indices = ([(1,0), (1,1), [0,(1,2),(2,2)]])

CanDistributeRight_indices = ([0, [(1,0),(1,1),(1,2)], 2])
DistributeRight_indices = ([(1,0), [0,(1,1),2], [0,(1,2),2]])
CanUnDistributeRight_indices = ([0, [(1,0),(1,1),(1,2)], [(1,0),(2,1),(1,2)]])
UnDistributeRight_indices = ([(1,0), [0,(1,1),(2,1)], (1,2)])



_attrget_ǀstartꓹstopꓹstepǀ = attrgetter("start","stop","step")
@ꓸꓸinternedꓸꓸ
def stringify_indices(indices: int|slice|bytes|tuple=ǂ, strf: Ⲉƒx=str, _d: int=0):
    if (indices is ǂ):  return (lambda idcs: stringify_indices(idcs, strf=strf, _d=_d))
    T = type(indices)
    if (T is int) or (T is bytes):  return strf(indices)
    if (T is slice):
        ιꓽηꓽε = _attrget_ǀstartꓹstopꓹstepǀ(indices)
        ι,η,ε =  [('' if (i is None) else i) for i in ιꓽηꓽε]
        ε = '' if (ε is None) or is_(ε, 1) else strf(ε)
        return f"{ι}:{η}:{ε}"
    if (T in (list, nested_indices)):
        return ", ".join(map(stringify_indices(strf=strf, _d=_d+1), indices)).join('[]')
    if (T is tuple):
        string = ", ".join(map(stringify_indices(strf=strf, _d=_d+1), indices))
        if _d:  return string.join('()')
        return string
    if (indices is ...):  return '...'
    return strf(indices)

ʽꓽ = quiktyp(sub=_ꓹᯬ>stringify_indices)

_digitcharsplit = method(re.split, re.compile(r"(\d+)(?=\w)"))
_digitcharsplit = method(re.split, re.compile(r"(\D?)(\d+)(\w?)"))


@ꓸꓸinternedꓸꓸ
class nested_indices(tuple):
    "Immutable, hashable version of the list[bytes|tuple[int]] format of nested indices.  Fully compatable with nested __getitem__ as long as the type check is updated."
    
    depth: int = property(get_depth_ǀlistꓹtupleǀ, \
                            doc="The depth of the most nested subtuple.")
    indices: list[bytes] = property(get_indices_ǀlistꓹtupleǀ, \
                            doc="The meta-indices of an indices object.  "\
                                    "For idcs := [(0,0),(2,1,2),(2,1,1)], idcs.indices ==> "\
                                    "[[(0,0),(0,1)], [(1,0),(1,1),(1,2)], [(2,0),(2,1),(2,2)]].")
    items: list = property(get_items_ǀlistꓹtupleǀ, \
                            doc="Nested subindexes as a list, not including subnests.")
    indicesꓹitems: list = property(get_indicesꓹitems_ǀlistꓹtupleǀ, \
                            doc="Nested (meta-indice, subindex) pairs like enumerate.")
    size: int = property(get_size_ǀlistꓹtupleǀ, \
                            doc="Number of all non-iterable objects within.")
    
    #@classmethod
#    def _from_list_standard(cls, indices: list[bytes|tuple[int]]):
#        for index in indices:
#            T = type(index)
#            if (T is tuple):  yield bytes(index)
#            if (T in (list, nested_indices)):  yield tuple.__new__(cls, cls._from_list_standard(index))
#            else:  yield index
    
    def __new__(cls, indices: list):
        if (type(indices) is cls):  return indices
        return tuple.__new__(cls, [(cls(x) if isinstance(x, (list)) else x) for x in indices])
#        return tuplify(indices, \
#                                  iterable_types=list, \
#                                  item_wrapper=_idfunc, \
#                                  tuplify_as=method(list.__new__, cls))
    
    def __repr__(self):
        return ", ".join(map(stringify_indices(strf=repr), self)).join('[]')
    def __format__(self, fspec: str=''):
        """
            >>> x = nested_indices([b'\0\1\3'])
            >>> f'{x:,1x}'
            [00,01,03]
            >>> f'{x:(,1x)}'
            [(00,01,03)]
        """
        strf = str
        try:
            obra, sep, bytespersep, encoding, clobra = _digitcharsplit(fspec)
        except ValueError:  pass
        else:
            if (encoding == 'x'):
                strf = methodcaller("hex", sep, int(bytespersep))
            if (obra or clobra):
                _strf = strf
                strf = lambda x: f"{obra}{_strf(x)}{clobra}"
        return ", ".join(map(stringify_indices(strf=strf), self)).join("[]")
    
    def __hash__(self):
        return hash((nested_indices, tuple(self)))
    
    def __eq__(self, other):
        if isinstance(other, (list, nested_indices)):
            for indcs, jndcs in zip(self, other):
                TI = type(indcs)
                TJ = type(jndcs)
                if (TI == TJ):
                    if (indcs == jndcs):  continue
                    return False
                if (TI in (bytes, tuple)):
                    if (TJ in (bytes, tuple)):
                        if (indcs == TI(jndcs)):  continue
                    return False
                if (TI in (list, nested_indices)):
                    if (TJ in (list, nested_indices)):
                        if (indcs == TI(jndcs)):  continue
                    return False
                if (indcs != jndcs):  return False
            else:  return True
        return False
    def __ne__(self, other):  return (not self.__eq__(other))
    
    def __getitem__(self, indices: int|slice|bytes|tuple):
        if (indices is None) or (indices == ǀꓽꓽǀ):  return self
        T = type(indices)
        if T in (slice, int):
            item = tuple.__getitem__(self, indices)
            if (type(item) is tuple):  return nested_indices(item)
            return item
        elif (T in (bytes, tuple)):
            item = self
            for index in (indices):
                item = item[index]
            return item
        elif (T in (list, nested_indices)):
            if (indices[-1] is None):
                if ni := indices.index(None):
                    indices = indices[:ni]
            return nested_indices(map(self.__getitem__, indices))
        elif (indices is ...):  return nested_indices([self])
        return NotImplemented
    
    replace_nested: function = nested_iterable.replace_nested




@ꓸꓸinternedꓸꓸ
@sovereign(base=list, nullify_mutable_methods=True, ignore_from_cls_namespace=True)
class nested_list(list):
    "List subclass compatible with nested indexing."
    
    def __new__(cls, iterable: list=(), *, iterable_types: tuple[type]=list):
        if (type(iterable) is cls):  return iterable
        return list.__new__(cls)
    def __init__(self, iterable: list=(), *, iterable_types: tuple[type]=(list, nested_iterable)):
        cls = type(self)
        list.__setitem__(self, ǀꓽꓽǀ, [(cls(x, iterable_types=iterable_types) \
                                                    if isinstance(x, (iterable_types)) else x) for x in iterable])
    __new__.__kwdefaults__ = __init__.__kwdefaults__
    #def __repr__(self):  return ", ".join(map(repr, self)).join([])
    
    def __eq__(self, other):
        if isinstance(other, tuple):  return all((p == q) for p, q in zip(self, other))
        return list.__eq__(self, other)
    def __ne__(self, other):  return not self.__eq__(other)
    
    def __getitem__(self, indices: int|slice|bytes|tuple):
        if (indices is None) or (indices == ǀꓽꓽǀ):  return self
        T = type(indices)
        if T in (slice, int):
            item = list.__getitem__(self, indices)
            #print(f"\n>>> {ʽꓽ-indices = !s}\n>>> {item = }")
            if (type(item) is list):  return nested_list(item)
            return item
        elif (T in (bytes, tuple)):
            item = self
            for index in (indices):
                item = item[index]
            #print(f"\n>>> {ʽꓽ-indices = !s}\n>>> {item = }")
            return item
        elif (T in (list, nested_indices)):
            if (indices[-1] is None):
                if ni := indices.index(None):
                    indices = indices[:ni]
            item = nested_list(map(self.__getitem__, indices))
            #print(f"\n>>> {ʽꓽ-indices = !s}\n>>> {item = }")
            return item
        elif (indices is ...):  return nested_list([self])
        return NotImplemented
    
    def __setitem__(self, index: int|slice|bytes|tuple, value: object):
        if (index is None) or (index is ...):
            index = ǀꓽꓽǀ
        T = type(index)
        if T in (slice, int):  return list.__setitem__(self, index, value) or value
        elif (T in (bytes, tuple)):
            item = self
            for idx in (index[:-1]):
                item = item[idx]
            return list.__setitem__(item, index[-1], value) or value
        elif (T in (list, nested_indices, nested_list)):
            if (index[-1] is None):
                if ni := indices.index(None):
                    index = index[:ni]
            if (not isinstance(value, (list, tuple))) or (len(value) != len(index)):
                value = repeat(value)
            return list(map(self.__setitem__, index, value))
        raise TypeError('unkrecognized index: %s (%r)' % (index, T))
    
    def tuplify(self, item_wrapper: Ⲉƒx=None, tuplify_as: type=tuple):
        return tuplify(self, iterable_types=list, item_wrapper=item_wrapper, tuplify_as=tuplify_as)


nested_iterable.register(nested_indices)
nested_iterable.register(nested_list)


def _test_nested_list():
    from operator import methodcaller
    ʽ = quiktyp(truediv=_ꓹᯬ>"\\\n    {0}".format)
    bʻ = quiktyp(mul=_ꓹᯬ>bytes, truediv=_ꓹᯬ>int.to_bytes)
    ls = nested_list([bʻ/0, bʻ/1, [bʻ*(2,0), [bʻ*(2,1,0), bʻ*(2,1,1)], bʻ*(2,2)], bʻ/3])
    ls = tuplify(ls, iterable_types=list, 
                        item_wrapper=methodcaller('translate', b''.maketrans(bʻ*range(10), b'0123456789')), 
                        tuplify_as=nested_list)
    print(f"\n{ls = }\n{ls[b'\x02'] = }\n")
    i = ǂ[2,1,::]
    j = ǂ[2,1,::-1]
    ʻi = stringify_indices(i)
    ʻj = stringify_indices(j)
    print(f"ls[{ʻi}] = ls[{ʻj}]\n(ls[{ʻi}]={ls[i]}, \nls[{ʻj}]={ls[j]})")
    ls[i] = ls[j]
    print(f"{ls = }\n")
    


if __name__ == "__main__":
    
    ⲉꓽꓽꓽꓽⰵ = "ⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷⲷ"
    ǁꓽǂꓽǀͰꔷ = method(print, f"\n ⟋⌿ ⧸  ⌠ͱⱶ{ⲉꓽꓽꓽꓽⰵ*2}ͱⱶ⌡  ⧹ ⍀⟍")
    Ⱶꔷǀꓽǂꓽǁ = method(print, f" ⟍⍀ ⧹  ⌠ͱⱶ{ⲉꓽꓽꓽꓽⰵ*2}ͱⱶ⌡  ⧸ ⌿⟋ \n")
    
    print("\n\n\n")
    
    ǁꓽǂꓽǀͰꔷ()
    _test_nested_list()
    Ⱶꔷǀꓽǂꓽǁ()
    
    print("\n\n")
    exit()

