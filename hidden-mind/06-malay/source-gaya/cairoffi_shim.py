import ctypes as T,numpy as np
L=T.CDLL('libcairo.so.2'); D=T.c_double; P=T.c_void_p; I=T.c_int
def F(n,r,*a): f=getattr(L,'cairo_'+n); f.restype=r; f.argtypes=a; return f
_n={k:F(k,None,P,*a) for k,a in dict(save=(),restore=(),new_path=(),close_path=(),fill=(),fill_preserve=(),stroke=(),clip=(),clip_preserve=(),paint=(),move_to=(D,D),line_to=(D,D),curve_to=(D,)*6,arc=(D,)*5,translate=(D,D),scale=(D,D),rotate=(D,),rectangle=(D,)*4,set_line_width=(D,),set_line_cap=(I,),set_line_join=(I,),set_source_rgba=(D,)*4,paint_with_alpha=(D,)).items()}
_isc=F('image_surface_create',P,I,I,I); _isd=F('image_surface_create_for_data',P,P,I,I,I,I); _cr=F('create',P,P); _gd=F('image_surface_get_data',P,P); _gs=F('image_surface_get_stride',I,P); _fl=F('surface_flush',None,P); _sd=F('surface_destroy',None,P); _cd=F('destroy',None,P)
_lg=F('pattern_create_linear',P,D,D,D,D); _rg=F('pattern_create_radial',P,D,D,D,D,D,D); _st=F('pattern_add_color_stop_rgba',None,P,D,D,D,D,D); _pd=F('pattern_destroy',None,P); _ss=F('set_source',None,P,P); _sss=F('set_source_surface',None,P,P,D,D)
FORMAT_ARGB32=0; LINE_CAP_ROUND=1; LINE_JOIN_ROUND=1
class ImageSurface:
    def __init__(s,f,w,h): s.w,s.h=w,h; s.p=_isc(f,w,h)
    @classmethod
    def create_for_data(c,a,f,w,h,st): o=c.__new__(c); o.a=a; o.w,o.h=w,h; o.p=_isd(a.ctypes.data,f,w,h,st); return o
    def flush(s): _fl(s.p)
    def get_stride(s): return _gs(s.p)
    def get_data(s): return (T.c_ubyte*(s.get_stride()*s.h)).from_address(_gd(s.p))
    def __del__(s): _sd(s.p)
class _G:
    def add_color_stop_rgba(s,*a): _st(s.p,*a)
    def __del__(s): _pd(s.p)
class LinearGradient(_G):
    def __init__(s,*a): s.p=_lg(*a)
class RadialGradient(_G):
    def __init__(s,*a): s.p=_rg(*a)
class Context:
    def __init__(s,sf): s.sf=sf; s.p=_cr(sf.p)
    def set_source(s,g): _ss(s.p,g.p)
    def set_source_surface(s,q,x,y): _sss(s.p,q.p,x,y); s.k=q
    def __del__(s): _cd(s.p)
for k,f in _n.items(): setattr(Context,k,(lambda f:lambda s,*a:f(s.p,*a))(f))
_scale0=Context.scale
def _safe(s,a,b): _scale0(s,a if abs(a)>1e-4 else 1e-4,b if abs(b)>1e-4 else 1e-4)  # a zero scale would stop all later drawing
Context.scale=_safe
_stt=F('status',I,P)
Context.status=lambda s:_stt(s.p)
