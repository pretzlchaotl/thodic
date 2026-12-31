
from operator import attrgetter
from functools import lru_cache
from itertools import chain
from more_itertools import unique_everseen

from ._abcd_ import g_modulefuncfuncs, DomainType, ABCDMeta, ABCD_UnionSet, Auto
from ._mathdomains_abcd_ import *


__all__ = []
modulefunc, modulefuncs = g_modulefuncfuncs(__all__)


#def _get_mro(T):
#    try:  return ABCDMetaꓸmro(T)
#    except TypeError:
#        if isinstance(T, GenericAlias):  return ABCDMetaꓸmro(T.__origin__)
#        elif isinstance(T, TypeUnion):  return list(chain.from_iterable(map(_get_mro, T.__args__)))
#        raise
#@modulefunc
#def _mro_len(T):
#    return len(_get_mro(T))
#_mro_len=None



@modulefunc
def subclasses_unravel(typ: type, depth: int=-1, flat=True, out_as: type=frozenset, get_subclasses: Ⲉƒx=type.__subclasses__):
    "Iterate through a type’s subclasses up to ‘depth’ (:=-1 for no limit), flat or nested, and optionally sorted (if callable(‘sortkey’))."
    return out_as(_subclasses_unravel(typ, depth, flat, out_as, get_subclasses=get_subclasses))
def _subclasses_unravel(typ: type, depth: int, flat: bool, out_as: type, get_subclasses: Ⲉƒx, _d: int=0):
    if _d or (typ is object):  yield typ
    if (_d == depth): return 
    if subs := get_subclasses(typ):
        _subclasses_unravel_ = (lambda typ: _subclasses_unravel(typ, depth, flat, out_as,get_subclasses=get_subclasses, _d=_d+1))
        subsubs = out_as(chain.from_iterable(map(_subclasses_unravel_, subs)))
        (yield from subsubs) if flat else (yield subsubs)
@modulefunc
def superclasses_unravel(typ: type, depth: int=-1, flat=True, out_as: type=frozenset, get_superclasses: Ⲉƒx=attrgetter("__bases__")):
    "Iterate through a type’s base classes up to ‘depth’ (:=-1 for no limit), flat or nested, and optionally sorted (if callable(‘sortkey’))."
    return out_as(_superclasses_unravel(typ, depth, flat, out_as, get_superclasses=get_superclasses))
def _superclasses_unravel(typ: type, depth: int, flat: bool, out_as: type, get_superclasses: Ⲉƒx, _d: int=0):
    if _d or (typ is object): yield typ
    if (_d == depth): return 
    if sups := get_superclasses(typ):
        _superclasses_unravel_  = (lambda typ: _superclasses_unravel(typ, depth, flat, out_as, get_superclasses, _d=_d+1))
        supsups = out_as(chain.from_iterable(map(_superclasses_unravel_, sups)))
        (yield from supsups) if flat else (yield supsups)

@modulefunc
@lru_cache(typed=False)
def _get_supsub_filter(inclusions: tuple[type]=frozenset(MathDomainTypes)):
    "(Helper for 'domain_as_{...}()' funcs)"
    def supsub_filter(iterable: tuple):
        return tuple(unique_everseen(x for x in iterable \
                        if (x in inclusions) or (type(x) is tuple and x)))
    return supsub_filter
@modulefunc
@lru_cache
def domain_as_subset_union(domain: DomainType, flat=False, inclusions=frozenset(MathDomainTypes)):
    "Returns the domainʼs subsets."
    out_as = _get_supsub_filter(inclusions)
    subsets = subclasses_unravel(domain, out_as=out_as, flat=flat)
    return subsets
@modulefunc
@lru_cache
def domain_as_superset_intersection(domain: DomainType, flat=False, inclusions=frozenset(MathDomainTypes)):
    "Returns the domainʼs supersets."
    out_as = _get_supsub_filter(inclusions)
    supersets = superclasses_unravel(domain, out_as=out_as, flat=flat)
    return supersets


#UrDomains = ⲈXx, Ⲉƒx, ⲈUɴ, ⲈLᴛ, ⲈIᴛ | ⲈCᴛ
UrDomains = ⲈXx, Ⲉƒx, ⲈIᴛ | ⲈCᴛ, ⲈUɴ, ⲈLᴛ
@modulefunc
def get_ursets(domain: DomainType, *, order: tuple[type]=UrDomains, as_index: bool=True):
    "Returns the domainʼs ursets in (ⲈXx, Ⲉƒx, ⲈIᴛ, ⲈCᴛ, ⲈLᴛ, ⲈUɴ), or ⲈOʙ if None."
    if (as_index):
        ursets = [i for i,T in enumerate(order) if (domain <= T)] or [-1]
    else:
        ursets = [T for T in order if (domain <= T)] or [ⲈOʙ]
    #ursets.sort()
    return tuple(ursets)



"\
@modulefunc\
def get_nearest_urset(domain: DomainType, *, order: tuple[type]=UrDomains):"\
    "Returns the domainʼs urset in the collection provided.  Where ‘get_ursets()’ only returns supersets of ‘domain’, this function will restrict the domain to a subset where appropriate."\
    "\
    if (domain in order):  return domain\
    candidates = [T for T in order if (T <= domain) or (domain <= T)]\
"
"\
def ABCD_get_domain_hierarchy(metacls: type=ABCDMeta):\
    members = [(sortkey__gshp__(T), T) for T in metacls._instances.items()]\
    hierarchy = {}\
"


@modulefunc
def ABCD_get_generationꓹheritage(T: ABCDMeta, inclusions: tuple[type]=frozenset(MathDomainTypes)):
    from ..futilities.nestindextensions import (
    get_depth_ǀlistꓹtupleǀ as _get_depth, 
    get_size_ǀlistꓹtupleǀ as _get_size, 
    )
    supersets = domain_as_superset_intersection(T, flat=False, inclusions=inclusions)
    return _get_depth(supersets), _get_size(supersets)
@modulefunc
def ABCD_get_seniorityꓹproliferation(T: ABCDMeta, inclusions: tuple[type]=frozenset(MathDomainTypes)):
    from ..futilities.nestindextensions import (
    get_depth_ǀlistꓹtupleǀ as _get_depth, 
    get_size_ǀlistꓹtupleǀ as _get_size, 
    )
    subsets = domain_as_subset_union(T, flat=False, inclusions=inclusions)
    return _get_depth(subsets), _get_size(subsets)

ABCDMeta.generationꓹheritage = property(lru_cache(ABCD_get_generationꓹheritage))
ABCDMeta.seniorityꓹproliferation = property(lru_cache(ABCD_get_seniorityꓹproliferation))

ABCDMeta.generation = property(lambda T: T.generationꓹheritage[0])
ABCDMeta.seniority = property(lambda T: T.seniorityꓹproliferation[0])
ABCDMeta.heritage = property(lambda T: T.generationꓹheritage[1])
ABCDMeta.proliferation = property(lambda T: T.seniorityꓹproliferation[1])

#ABCDMeta.generation = property(lambda T: get_depth(domain_as_superset_intersection(T, flat=0)))
#ABCDMeta.seniority = property(lambda T: get_depth(domain_as_subset_union(T, flat=0)))
#ABCDMeta.heritage = property(lambda T: len(domain_as_superset_intersection(T, flat=True)))
#ABCDMeta.proliferation = property(lambda T: len(domain_as_subset_union(T, flat=True)))


#subsortkeys = "generation seniority heritage proliferation".split()
#get_subsortkeys = attrgetter(*subsortkeys)
@modulefunc
def sortkey__gshp__(T: ABCDMeta):
    "Sorts ABCDs by their familial hierarchy and separated by major groups according to two ratios: 'generation' vs. 'seniority', 'heritage', vs. 'proliferation', each a depth or size factor for the inputʼs set of supersets v. the set of subsets."
    if (T is ...) or (T is Auto):
        T = ⲈOʙ
    if isinstance(T, ABCD_UnionSet):
        ursets, (gens, sens), (htgs, plfs) = zip(*(sortkey__gshp__(x) for x in T.__args__))
        ursets = tuple(unique_everseen(chain.from_iterable(ursets)))
        n = len(T.__args__)
        gen, sen, htg, plf = sum(gens)/n, sum(sens)/n, sum(htgs)/n, sum(plfs)/n
    else:
        gen, htg = T.generationꓹheritage
        sen, plf = T.seniorityꓹproliferation
        ursets = get_ursets(T)
    return ursets, (gen, -sen), (htg, -plf)



