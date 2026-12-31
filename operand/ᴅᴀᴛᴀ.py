
from thodic import abcd
from thodic.abcd import Ⲉƒx 
from thodic.futilities.aliases import *
from thodic.futilities.miscellaneous_debris import _ꜱᴛʀ, rename_function
from thodic.futilities import functions, syntax_tricks as sytx
from thodic.futilities.syntax_tricks import _itemget_ǀ0ꓽᐨ1ꓹᐨ1ǀ

from thodic.operand.ᴋᴇʀɴ import (
    get_name, get_name_ext, 
    itemgetterᐩᐩ, attrgetterᐩᐩ, 
    Unknown, Undefined, 
    inf, 
    )
from keyword import kwlist, iskeyword
from collections import namedtuple
import _typing, operator, builtins, math, cmath
import csv 

_operator = operator
fc = functions






#class proxymodule:
#    __slots__ = ("name", "referent",)
#    name: str
#    referent: module
#    
#    __dict__: dict = property(attrgetterᐩᐩ("referent.__dict__"))
#    
#    _instances: dict[str, object] = {}
#    def __new__(cls, referent: module, name: str=None):
#        if (name is None):
#            name = get_name_ext(referent)
#        if existing := cls._instances.get(name):  return existing
#        self = object.__new__(cls)
#        object.__setattr__(self, "name", name)
#        object.__setattr__(self, "referent", referent)
#        #print("vars():", *vars().items(), sep="\n    ")
#        type.__setattr__(cls, name, self)
#        cls._instances[name] = self
#        return self
#    
#    def __repr__(self):  return self.name
#    
#    def __call__(self, *args, **kwargs):
#        referent = object.__getattribute__(self, "referent")
#        #print("vars():", *vars().items(), sep="\n    ")
#        return referent(*args, **kwargs)
#    
#    def __getattribute__(self, name: str):
#        if (name == 'referent') or (name == 'name'):  return object.__getattribute__(self, name)
#        if value := (object,__getattribute__(self, "__dict__").get(name)):
#        value = getattr(object.__getattribute__(self, "referent"), name, None)
#        if (value is not None):
#            return proxymodule(value, name=f'{str(self)}.{name}')
#        try:
#            value = object.__getattribute__(self, name)
#        except AttributeError:  raise
#        else:  return value
#    
#    @classmethod
#    def find_member(cls, item: object, name: str=None, retrieve_item: bool=False):
#        if (name is None):
#            name = get_name_ext(item)
#        for _kname, _vinstance in cls._instances.items():
#            if (item is _vinstance.referent) or (item == _vinstance.referent):
#                return _vinstance if retrieve_item else _kname
#            _vitem = getattr(_vinstance, name, None)
#            referent = _vitem.referent if isinstance(_vitem, proxymodule) else _vitem
#            if (referent is item) or (item == referent):
#                if retrieve_item:  return _vitem
#                return f'{_kname}.{name}'
#        else:  raise AttributeError(f"found jack shit as far as '{name}' is concerned")



#def get_namespace(ob):
#    if ns := getattr(ob, '__dict__', None):  return ns
#    return qdct([ob])

#def __init__(self, value: object, **kwargs):
#    dict.__init__(self, **kwargs)
#    self.x = value
#qdct = sytx.quiktyp("qdct", base=dict, __slots__=('x',), 
#x=sytx._tuplegetter(0,'referent'), 
#    getitem=property(attrgetterᐩᐩ("x.__getattribute__")), 
#    __init__=__init__)


#_typingꓽ = proxymodule(_typing, '_typingꓽ')
#builtinsꓽ = proxymodule(builtins, 'builtinsꓽ')
#operatorꓽ = proxymodule(operator, 'operatorꓽ')
#cmathꓽ = proxymodule(cmath, 'cmathꓽ')
#mathꓽ = proxymodule(math, 'mathꓽ')
#fcꓽ = proxymodule(fc, 'fcꓽ')
#_operator = operator
#_operatorꓽ = operatorꓽ
#functions = fc
#functionsꓽ = fcꓽ

fcꓽꓽcall_ = fc.call_;
fcꓽꓽgetattr_ = fc.getattr_;    fcꓽꓽgetitem_ = fc.getitem_;
fcꓽꓽident_ = fc.ident_;    fcꓽꓽstartuple_ = fc.startuple_;
fcꓽꓽinvert_ = fc.invert_;    fcꓽꓽpos_ = fc.pos_;    fcꓽꓽneg_ = fc.neg_;    fcꓽꓽmulinv_ = fc.mulinv_;
fcꓽꓽreal_ = fc.real_;    fcꓽꓽimag_ = fc.imag_;
fcꓽꓽnumerator_ = fc.numerator_;    fcꓽꓽdenominator_ = fc.denominator_;
fcꓽꓽ_get_real = fc._get_real;    fcꓽꓽ_get_imag = fc._get_imag;
fcꓽꓽ_get_numerator = fc._get_numerator;    fcꓽꓽ_get_denominator = fc._get_denominator;
fcꓽꓽiter_ = fc.iter_;    fcꓽꓽlen_ = fc.len_;
fcꓽꓽTRU_ = fc.TRU_;    fcꓽꓽNOT_ = fc.NOT_;
fcꓽꓽabs_ = fc.abs_;    fcꓽꓽfloor_ = fc.floor_;    fcꓽꓽceil_ = fc.ceil_;    fcꓽꓽtrunc_ = fc.trunc_;
fcꓽꓽround_ = fc.round_;
fcꓽꓽexp_ = fc.exp_;    fcꓽꓽln_ = fc.ln_;
fcꓽꓽincr_ = fc.incr_;    fcꓽꓽdecr_ = fc.decr_;    fcꓽꓽdouble_ = fc.double_;    fcꓽꓽhalve_ = fc.halve_; 
fcꓽꓽsqr_ = fc.sqr_;    fcꓽꓽsqrt_ = fc.sqrt_;    fcꓽꓽlog2_ = fc.log2_;    fcꓽꓽexp2_ = fc.exp2_; 
fcꓽꓽphase_ = fc.phase_;    fcꓽꓽconjugate_ = fc.conjugate_;
fcꓽꓽsign_ = fc.csign_;
fcꓽꓽcontains_ = fc.contains_;    fcꓽꓽnot_contains_ = fc.not_contains_;
fcꓽꓽis_ = fc.is_;    fcꓽꓽis_not_ = fc.is_not_;
fcꓽꓽOR_ = fc.OR_;    fcꓽꓽAND_ = fc.AND_;    fcꓽꓽif_else_ = fc.if_else_;
fcꓽꓽeq_ = fc.eq_;    fcꓽꓽne_ = fc.ne_;    fcꓽꓽlt_ = fc.lt_;    fcꓽꓽgt_ = fc.gt_;    fcꓽꓽle_ = fc.le_;    fcꓽꓽge_ = fc.ge_;
fcꓽꓽor_ = fc.or_;    fcꓽꓽand_ = fc.and_;    fcꓽꓽxor_ = fc.xor_;
fcꓽꓽlshift_ = fc.lshift_;    fcꓽꓽrshift_ = fc.rshift_;    fcꓽꓽmatmul_ = fc.matmul_;
fcꓽꓽfloordiv_ = fc.floordiv_;    fcꓽꓽmod_ = fc.mod_;
fcꓽꓽadd_ = fc.add_;    fcꓽꓽsub_ = fc.sub_;    fcꓽꓽmul_ = fc.mul_;    fcꓽꓽtruediv_ = fc.truediv_;
fcꓽꓽpow_ = fc.pow_;    fcꓽꓽroot_ = fc.root_;    fcꓽꓽlog_ = fc.log_;
fcꓽꓽin_ = fc.in_;    fcꓽꓽnot_in_ = fc.not_in_;    fcꓽꓽis_ = fc.is_;    fcꓽꓽis_not_ = fc.is_not_;
fcꓽꓽOR_ = fc.OR_;    fcꓽꓽAND_ = fc.AND_;    fcꓽꓽif_else_ = fc.if_else_;
fcꓽꓽgetattr_ = fc.getattr_;    fcꓽꓽgetitem_ = fc.getitem_;
fcꓽꓽior_ = fc.ior_;    fcꓽꓽiand_ = fc.iand_;    fcꓽꓽixor_ = fc.ixor_;
fcꓽꓽilshift_ = fc.ilshift_;    fcꓽꓽirshift_ = fc.irshift_;    fcꓽꓽimatmul_ = fc.imatmul_;
fcꓽꓽifloordiv_ = fc.ifloordiv_;    fcꓽꓽimod_ = fc.imod_;
fcꓽꓽiadd_ = fc.iadd_;    fcꓽꓽisub_ = fc.isub_;    fcꓽꓽimul_ = fc.imul_;    fcꓽꓽitruediv_ = fc.itruediv_;
fcꓽꓽipow_ = fc.ipow_;


#ꓽꓽꜰᴜɴᴄꜱꓽꓽ = {k: rename_function(v, k) for k, v in globals().items() if ('ꓽꓽ' in k)}
ꓽꓽꜰᴜɴᴄꜱꓽꓽ = {k: v for k, v in globals().items() if ('ꓽꓽ' in k)}

ꓽꓽꜰᴜɴᴄꜱꓽꓽ["Unknown"] = Unknown
ꓽꓽꜰᴜɴᴄꜱꓽꓽ["Undefined"] = Undefined

ꓽꓽꜰᴜɴᴄꜱꓽꓽ.update({get_name(v): v for v in ꓽꓽꜰᴜɴᴄꜱꓽꓽ.values()})
ꓽꓽꜰᴜɴᴄꜱꓽꓽ.update({k.removeprefix("fcꓽꓽ"): v for k,v in ꓽꓽꜰᴜɴᴄꜱꓽꓽ.items()})
ꓽꓽꜰᴜɴᴄꜱꓽꓽᴠᴋꓽꓽ = {v: k for k, v in ꓽꓽꜰᴜɴᴄꜱꓽꓽ.items()}
ꓽꓽꜰᴜɴᴄꜱꓽꓽᴠᴋꓽꓽ = ꓽꓽꜰᴜɴᴄꜱꓽꓽ = (ꓽꓽꜰᴜɴᴄꜱꓽꓽ|ꓽꓽꜰᴜɴᴄꜱꓽꓽᴠᴋꓽꓽ)



class opdatalect(csv.Dialect):
    #delimiter = "`" #"\t"        #    ? ` $ #  \\ 
    delimiter = "⟌"
    quotechar = '"'
    escapechar = None
    doublequote = True
    skipinitialspace = False
    lineterminator = '\r\n'
    #quoting = csv.QUOTE_MINIMAL
    quoting = csv.QUOTE_ALL
    #quoting = csv.QUOTE_NONNUMERIC
    #quoting = csv.QUOTE_STRINGS
    #quoting = csv.QUOTE_NOTNULL
    #quoting = csv.QUOTE_NONE

"SETTINGS:                                                                                                       "'''
* Qᵤₒₜₑcₕₐᵣ ₋ ₛₚₑcᵢꜰᵢₑₛ ₐ ₒₙₑ₋cₕₐᵣₐcₜₑᵣ ₛₜᵣᵢₙg ₜₒ ᵤₛₑ ₐₛ ₜₕₑ qᵤₒₜᵢₙg cₕₐᵣₐcₜₑᵣ.  Iₜ dₑfₐᵤₗₜₛ ₜₒ '"'.
* ᴅₑₗᵢₘᵢₜₑᵣ ₋ ₛₚₑcᵢꜰᵢₑₛ ₐ ₒₙₑ₋cₕₐᵣₐcₜₑᵣ ₛₜᵣᵢₙg ₜₒ ᵤₛₑ ₐₛ ₜₕₑ fᵢₑₗd ₛₑₚₐᵣₐₜₒᵣ.  Iₜ dₑfₐᵤₗₜₛ ₜₒ ','.
* ꜱₖᵢₚᵢₙᵢₜᵢₐₗₛₚₐcₑ ₋ ₛₚₑcᵢfᵢₑₛ ₕₒw ₜₒ ᵢₙₜₑᵣₚᵣₑₜ ₛₚₐcₑₛ wₕᵢcₕ ᵢₘₘₑdᵢₐₜₑₗy fₒₗₗₒw ₐ dₑₗᵢₘᵢₜₑᵣ.  Iₜ dₑfₐᵤₗₜₛ ₜₒ Fₐₗₛₑ, wₕᵢcₕ ₘₑₐₙₛ ₜₕₐₜ ₛₚₐcₑₛ ᵢₘₘₑdᵢₐₜₑₗy fₒₗₗₒwᵢₙg ₐ dₑₗᵢₘᵢₜₑᵣ ᵢₛ ₚₐᵣₜ ₒf ₜₕₑ fₒₗₗₒwᵢₙg fᵢₑₗd.
* ʟᵢₙₑₜₑᵣₘᵢₙₐₜₒᵣ ₋ ₛₚₑcᵢfᵢₑₛ ₜₕₑ cₕₐᵣₐcₜₑᵣ ₛₑqᵤₑₙcₑ wₕᵢcₕ ₛₕₒᵤₗd ₜₑᵣₘᵢₙₐₜₑ ᵣₒwₛ.
* Qᵤₒₜᵢₙɢ ₋ cₒₙₜᵣₒₗₛ wₕₑₙ qᵤₒₜₑₛ ₛₕₒᵤₗd bₑ gₑₙₑᵣₐₜₑd by ₜₕₑ wᵣᵢₜₑᵣ. Iₜ cₐₙ ₜₐₖₑ ₒₙ ₐₙy ₒf ₜₕₑ fₒₗₗₒwᵢₙg ₘₒdᵤₗₑ cₒₙₛₜₐₙₜₛ:
    cₛᵥ.QUOTE_MINIMAL ₘₑₐₙₛ ₒₙₗy wₕₑₙ ᵣₑqᵤᵢᵣₑd, fₒᵣ ₑₓₐₘₚₗₑ, wₕₑₙ ₐ fᵢₑₗd cₒzₙₜₐᵢₙₛ ₑᵢₜₕₑᵣ ₜₕₑ qᵤₒₜₑcₕₐᵣ ₒᵣ ₜₕₑ dₑₗᵢₘᵢₜₑᵣ
    cₛᵥ.QUOTE_ALL ₘₑₐₙₛ ₜₕₐₜ qᵤₒₜₑₛ ₐᵣₑ ₐₗwₐyₛ ₚₗₐcₑd ₐᵣₒᵤₙd fᵢₑₗdₛ.
    cₛᵥ.QUOTE_NONNUMERIC ₘₑₐₙₛ ₜₕₐₜ qᵤₒₜₑₛ ₐᵣₑ ₐₗwₐyₛ ₚₗₐcₑd ₐᵣₒᵤₙd fᵢₑₗdₛ wₕᵢcₕ dₒ ₙₒₜ ₚₐᵣₛₑ ₐₛ ᵢₙₜₑgₑᵣₛ ₒᵣ fₗₒₐₜᵢₙg₋ₚₒᵢₙₜ ₙᵤₘbₑᵣₛ.
    cₛᵥ.QUOTE_STRINGS ₘₑₐₙₛ ₜₕₐₜ qᵤₒₜₑₛ ₐᵣₑ ₐₗwₐyₛ ₚₗₐcₑd ₐᵣₒᵤₙd fᵢₑₗdₛ wₕᵢcₕ ₐᵣₑ ₛₜᵣᵢₙgₛ.  Nₒₜₑ ₜₕₐₜ ₜₕₑ Pyₜₕₒₙ ᵥₐₗᵤₑ Nₒₙₑ ᵢₛ ₙₒₜ ₐ ₛₜᵣᵢₙg.
    cₛᵥ.QUOTE_NOTNULL ₘₑₐₙₛ ₜₕₐₜ qᵤₒₜₑₛ ₐᵣₑ ₒₙₗy ₚₗₐcₑd ₐᵣₒᵤₙd fᵢₑₗdₛ ₜₕₐₜ ₐᵣₑ ₙₒₜ ₜₕₑ Pyₜₕₒₙ ᵥₐₗᵤₑ Nₒₙₑ.
    cₛᵥ.QUOTE_NONE ₘₑₐₙₛ ₜₕₐₜ qᵤₒₜₑₛ ₐᵣₑ ₙₑᵥₑᵣ ₚₗₐcₑd ₐᵣₒᵤₙd fᵢₑₗdₛ.
* ₑₛcₐₚₑcₕₐᵣ ₋ ₛₚₑcᵢfᵢₑₛ ₐ ₒₙₑ₋cₕₐᵣₐcₜₑᵣ ₛₜᵣᵢₙg ᵤₛₑd ₜₒ ₑₛcₐₚₑ ₜₕₑ dₑₗᵢₘᵢₜₑᵣ wₕₑₙ qᵤₒₜᵢₙg ᵢₛ ₛₑₜ ₜₒ ȴQUOTEˍNONE.
* dₒᵤbₗₑqᵤₒₜₑ ₋ cₒₙₜᵣₒₗₛ ₜₕₑ ₕₐₙdₗᵢₙg ₒf qᵤₒₜₑₛ ᵢₙₛᵢdₑ fᵢₑₗdₛ.  Wₕₑₙ  Tᵣᵤₑ, ʽˮₜwₒ cₒₙₛₑcᵤₜᵢᵥₑ qᵤₒₜₑₛ ₐᵣₑ ᵢₙₜₑᵣₚᵣₑₜₑd ₐₛ ₒₙₑ dᵤᵣᵢₙg ᵣₑₐd,  ₐₙd wₕₑₙ wᵣᵢₜᵢₙg, ₑₐcₕ qᵤₒₜₑ cₕₐᵣₐcₜₑᵣ ₑₘbₑdꓼ;,dₑd ᵢₙ ₜₕₑ dₐₜₐ ᵢₛ  'wᵣᵢₜₜₑₙ ₐₛ ₜwₒ qᵤₒₜₑₛ.
'''
csv.register_dialect('opdatalect')

#help(csv.DictReader)





"	|⠀|¶|⨟|❟|❡"


_op_data_fields_annotated = {
    'sunder': str, 'opsym': str, 
    'nin': int|float, 'precedence': int, 'formst': str|Ⲉƒx, 
    'func': Ⲉƒx, 'signature': tuple[tuple[type],type], 
    'dunders': list[str], 'aliases': list[str], 
    'decomposition': tuple[str], 
}

#ʽᱻʽ = sytx.quiktyp(mul=sytx._ꓹᯬ>(lambda x: (print(x) or x)))
#_list2tupl_tabl = "".maketrans('[]', '()')
#_tupl2list_tabl = "".maketrans('()', '[]')

_op_data_field_parsers = {
    str: str,     int: int,     (str|Ⲉƒx): str, #
    (int|float): (lambda x: (int(x) if str.isnumeric(x) else float('inf'))), 
    Ⲉƒx: (lambda x: ꓽꓽꜰᴜɴᴄꜱꓽꓽᴠᴋꓽꓽ[x]),
    (_op_data_fields_annotated['signature']): (lambda x: eval(f"Ⲉƒx{x}", abcd.__dict__)), 
    (list[str]): (lambda x: [str(c).strip('"\'') for c in x.strip('[()]').split(', ') if c] if x else []), 
    (tuple[str]): (lambda x: tuple(str(c).strip('"\'') for c in x.strip('[()]').split(', ') if c) if x else ()), 
}

_op_data_field_unparsers = {
    str: _typing._idfunc,     int: _typing._idfunc,     (str|Ⲉƒx): lambda x: getattr(x, "__self__", x), #
    (int|float): _typing._idfunc, 
    Ⲉƒx: (lambda x: ꓽꓽꜰᴜɴᴄꜱꓽꓽᴠᴋꓽꓽ[x]), 
    (_op_data_fields_annotated['signature']): (lambda x: [list(x.__args__[:-1]), x.__args__[-1]]), 
    (list[str]): (lambda x: [c for c in x] if x else ()), 
    (tuple[str]): (lambda x: [c for c in x] if x else ()), 
}


#help(namedtuple("ᴏᴘᴅᴀᴛᴀ", _op_data_fields_annotated))
def get_op_data_constructor(field_annotations: dict[str, type]):
    argstr = ', '.join(f"{k!s}: {get_name(v)!s}" for k,v in field_annotations.items())
    defstr = f"def __new__(cls, {argstr}):  return tuple.__new__(cls, ({', '.join(field_annotations)}))"
    ns = {}
    exec(defstr, ns, globals())
    class ᴏᴘᴅᴀᴛᴀ(tuple):
        _fields: tuple[str] = tuple(field_annotations)
        __new__ = ns['__new__']
    
    tupletype = namedtuple("", field_annotations)
    


def op_data_parse_fields(datarow: dict):
    "Converts a row of input strings from a .csv into the appropriate field types."
    for fieldname, typage in _op_data_fields_annotated.items():
        datarow[fieldname] = _op_data_field_parsers[typage](datarow[fieldname])
    if (datarow['opsym'] in ("()", ", ")):
        datarow["formst"] = datarow["opsym"] + "NOTIMPLEMENTEDHERE"
    return datarow

def op_data_unparse_fields(datarow: dict):
    "Converts a row of input strings to a .csv-appropriate format."
    for fieldname, typage in _op_data_fields_annotated.items():
        datarow[fieldname] = _op_data_field_unparsers[typage](datarow[fieldname])
    return datarow


def op_data_space_for_csv(_mapping: dict=None, /, *, hashkey: str='sunder', **dataspace: dict):
    "Accepts a mapping object or kwargs of the form {sundername: (opsym, nin, precedence, formatter, func), and returns a list of rows to be fed to an active csv.DictWriter instance via the .writecrows() method."
    if (_mapping is not None):
        _mapping.update(dataspace)
        dataspace = _mapping
    data = [op_data_unparse_fields(({hashkey: k} | (v))) for k,v in dataspace.items()]
    return data



def op_data_space_from_csv(filepath: str, /, *, hashkey: str='sunder')->dict[dict]:
    "Opens a .csv file located at 'filepath', extracts the iterable of rows written there, and returns it as a dict of opdata instances with sundername keys."
    data = {}
    with open(filepath, 'r') as rf:
        reader = csv.DictReader(rf, dialect=opdatalect)
        for kwg in reader:
            kwg.pop('','')
            op_data_parse_fields(kwg)
            key = kwg[hashkey]
            data[key] = (kwg)
            func = kwg['func']
    return data

def opdataspace_create_csv(filepath: str, _mapping: list[dict]=None, /, **dataspace):
    "Accepts a .csv file address 'filepath' and writes onto it from an iterable of rows generated by the op_data_space_for_csv() function."
    if (_mapping is not None):
        _mapping.update(dataspace)
        dataspace.update(_mapping)
    _dataspace = op_data_space_for_csv(dataspace)
    
    with open(filepath, 'w') as wf:
        writer = csv.DictWriter(wf, fieldnames=_op_data_fields_annotated, dialect=opdatalect)
        writer.writeheader()
#        for kwg in _dataspace:
#            if None in kwg:
#                print(_dataspace)
        writer.writerows(_dataspace)
    return dataspace

op_data_space_for_csv.__kwdefaults__ = op_data_space_from_csv.__kwdefaults__


csvfile = __file__.removesuffix('ᴅᴀᴛᴀ.py') + 'op_data_ref.csv'

op_data_ref_sundered: dict[str, tuple] = {}

def op_data_refꓽdictꓽꓽappend(op_data: dict, hashkey: str="sunder"):
    global op_data_ref_sundered
    op_data = op_data_parse_fields(op_data)
    op_data_ref_sundered[op_data[hashkey]] = op_data

def op_data_refꓸcsvꓽꓽLOAD():
    global op_data_ref_sundered
    op_data_ref_sundered.clear()
    op_data_ref_sundered.update(op_data_space_from_csv(csvfile))
    return op_data_ref_sundered

def op_data_refꓸcsvꓽꓽSAVE():
    global op_data_ref_sundered
    _ref = opdataspace_create_csv(csvfile, **op_data_ref_sundered)
    op_data_ref_sundered.clear()
    op_data_ref_sundered.update(_ref)
    return op_data_ref_sundered


op_data_refꓸcsvꓽꓽLOAD()
op_data_refꓸcsvꓽꓽSAVE()


__all__ = [
    "op_data_ref_sundered", "_op_data_fields_annotated",
    "op_data_refꓸcsvꓽꓽLOAD", "op_data_refꓸcsvꓽꓽSAVE", 
    "op_data_refꓽdictꓽꓽappend", 
    ]



def dictform(ref: dict, maxdepth=1, eqsign: str=": ", ends: tuple[str,str]=("dict(",")"), 
_d: int=0):
    sep = f", \n{('    '*_d)}" if (_d < maxdepth) else ", "
    return sep.join(_dictform(ref, maxdepth, eqsign, ends, _d=_d))
def _dictform(ref: dict, maxdepth=1, eqsign: str=": ", ends: tuple[str,str]=("dict(",")"), 
_d: int=0):
    gap = ('    '*_d)
    yield ends[0]
    for k,v in ref.items():
        if isinstance(v, dict):
            gen = _dictform(v, maxdepth, eqsign, ends, _d=_d+1)
            #print(gen)
            yield f"{gap}{k!s}{eqsign}{next(gen)}"
            yield from gen
        else:  yield f"{gap}{k!s}{eqsign}{v!r}"
    yield f"\n{gap}{ends[1]}"

def _test_opdata_printouts():
    print("op_data_ref_sundered =", dictform(op_data_ref_sundered), sep="\n")


#_test_opdata_printouts()
