
from more_itertools import unique_everseen
from . import _abcd_, _collections_abcd_, _numbers_abcd_, _mathdomains_abcd_, sorting
from ._abcd_ import *
from ._numbers_abcd_ import *
from ._collections_abcd_ import *
from ._mathdomains_abcd_ import *
from .sorting import *

g_modulefuncfuncs = _abcd_.g_modulefuncfuncs


__doc__ = _abcd_.__doc__


__all__ = [
        # module
    "_abcd_", "_collections_abcd_", "_numbers_abcd_", "_mathdomains_abcd_", 
        # function
    "get_name", "get_nameᐩ", "_check_methods", "get_cache_token", 
    "abstractmethod", "update_abstractmethods", 
    "ɪꜱᱻɪɴᴠᴇʀᴛᴇᴅᱻ", "_is_param_expr", "_type_repr", 
    "type2domain_register", 
    "deduce_domain", "get_annotations", "_get_opdomains_from_annotations", "deduce_opdomains", 
    "typecheck_isinstance", "typecheck_issubclass", "_GenericAlias_typage_typecheck", 
        # ABCDMeta
    "Auto", 
    "Object", "Oblivion", "Type", "NonFinite", 
    "Callable", "Hashable", 
    "Lattice", "Bool", 
    "Number", "Complex", "Real", "Rational", "Integral", "Natural", 
    "Awaitable", "Coroutine", "AsyncIterable", "AsyncIterator", "AsyncGenerator", 
    "Iterable", "Iterator", "Reversible", "Generator", "Sized", "Container", "Collection", "Buffer", 
    "Set", "MutableSet", "Mapping", "MappingView", "KeysView", "ItemsView", "ValuesView", "MutableMapping", 
    "Sequence", "MutableSequence", "Stringlike", "Vector", "BitVector", 
    "ⲈXx", "ⲈOʙ", "ⲈOᴠ", "ⲈFᴄ", 
    "ⲈIᴛ", "ⲈCᴛ", "ⲈSᴘ", "ⲈMᴘ", "ⲈSવ", "ⲈCʜ", "ⲈVᴄ", "ⲈVʙ", 
    "ⲈUɴ", "ⲈCɴ", "ⲈRɴ", "ⲈQɴ", "ⲈZɴ", "ⲈNɴ", 
    "ⲈLᴛ", "ⲈBʟ", 
    "ⲈÛ", "Ⲉ_", "Ⲉƒx", "Ⲉⵁ", "Ⲉǃǃ", 
#    "ⲈIʀ", "ⲈHᴀ", 
    'dXx',    'dOb', 'dOv',     'dFc', 
    'dIt', 'dCt', 'dSp', 'dMp', 'dSq', 'dCh', 'dVc', 'dVb', 
    'dUn', 'dCn', 'dRn', 'dQn', 'dZn', 
    'dLt', 'dBl',
#    "dIr", "dHa", 
        # GenericAlias
    "FuncDomainsTypage", 
        # _ⲈƒxGenericAlias
    "PredicateTypage", "RelationTypage", "NAryRelationTypage", 
        # UnionType
    "DomainType", "TypeDescriptorTypage", "TypecheckTypage", "TypageCheckTypage", "SequenceIndexTypage", 
        # type
    "function", "method", 
    "_PʏᴛʜᴏɴꓸGᴇɴᴇʀɪᴄAʟɪᴀꜱ", "TypeUnion", "ABCDMeta", 
    "ABCD_UnionSet", "ABCD_InvertedSet", "ABCD_IntersectionSet", "_ABCD_SetStructure_Base", 
        # builtin_function_or_method
    "ꓽtypeꓸ__new__", 
        # GenericAliasMeta
    "GenericAlias", "_CallableGenericAlias", "_ⲈƒxGenericAlias", "_dFcGenericAlias", 
        # tuple
    "TypeDescriptorTypes", "DomainTypage", "MathDomainTypes", 
    "domainsymbols", "domainsymbols_ascii", 
        # mappingproxy
    "domainsymbols_ref", 
]

__all__.extend(sorting.__all__)

