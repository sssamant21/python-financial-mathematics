"""Independent checks for Section 10.9 valuation engine."""
import math
from collections.abc import Callable
from decimal import Decimal, localcontext
from section_10_09 import Assessment
from section_10_09 import (Stream,Curve,finite,analytic_pv,numerical_pv,
                           discrete_pv,portfolio_pv,parallel_shift_derivative,assessment,exponential_integral,weighted_integral,simpson)

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def close(a: float, b: float, rel_tol: float = 1e-8, abs_tol: float = 1e-7) -> None:
    assert math.isclose(a,b,rel_tol=rel_tol,abs_tol=abs_tol),(a,b)

def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def moment(r: Decimal, slope: Decimal, power: int) -> Decimal:
    """Integrate t**power times the discount series over [0,4]."""
    previous, current = Decimal(0), Decimal(1)
    total = Decimal(0)
    for k in range(90):
        degree = k + power + 1
        total += current * 4**degree / degree
        previous, current = current, -(r*current + slope*previous)/(k+1)
    return total


def check_reference(report: Assessment) -> None:
    with localcontext() as ctx:
        ctx.prec = 100
        for portfolio, base, k in ((report["flat_numeric"], "0.05", "0"),
                                   (report["affine_numeric"], "0.03", "0.005")):
            r, slope = Decimal(base), Decimal(k)
            net = r - Decimal("0.02")
            m0, m1 = moment(r, slope, 0), moment(r, slope, 1)
            components = [1000*m0, 200*m0 + 50*m1, 150*moment(net, slope, 0)]
            lump = 500*(-2*r-2*slope).exp()
            for value, expected in zip(portfolio["continuous_components"], components, strict=True):
                close(value, float(expected), 0, 3e-11)
            close(portfolio["discrete"], float(lump), 0, 1e-12)
            total = float(sum(components, lump))
            close(portfolio["total"], total, 0, 3e-11)
            if not slope:
                close(report["flat_analytic_total"], total, 0, 2e-12)
                derivative = -(1200*m1 + 50*moment(r, slope, 2)
                               + 150*moment(net, slope, 1) + 2*lump)
                close(report["flat_parallel_rate_derivative"], float(derivative), 0, 0.0002)
            else:
                grid = report["affine_refinement"]
                error = abs(grid["fine_total"] - total)
                assert error < abs(grid["coarse_total"] - total)
                close(grid["estimated_fine_error"], error, 0, 2e-12)


def check_contracts() -> None:
    class Double(Stream):
        def rate(self, t: float) -> float:
            return 2 * super().rate(t)

    class HalfRate(Curve):
        def discount(self, t: float, shift: float = 0.0) -> float:
            return math.exp(-(self.base/2 + shift)*t)

    stream, curve = Stream("constant", 1), Curve(0)
    rejects(ValueError, numerical_pv, stream, curve, 0, 2, math.nan)
    rejects(TypeError, numerical_pv, stream, curve, 0, 2, True)
    rejects(TypeError, analytic_pv, Double("constant", 1), curve, 1)
    rejects(TypeError, analytic_pv, stream, HalfRate(0.1), 1)
    assert numerical_pv(Double("constant", 1), curve, 1) == 2
    close(numerical_pv(stream, HalfRate(0.1), 1), -math.expm1(-0.05)/0.05)
    mixed = portfolio_pv([stream], [(0, -5), (3, 100)], Curve(0.05), 0)
    assert mixed["continuous_components"] == [0.0]
    close(mixed["total"], 100*math.exp(-0.15)-5)


def run() -> None:
    check_contracts()
    close(exponential_integral(1e308,-1,2),8.646647167633874e307,rel_tol=2e-15,abs_tol=0.)
    close(exponential_integral(1e-308,1,710),2.233994766161711,rel_tol=2e-15,abs_tol=0.)
    close(exponential_integral(1e308,-1e308,1e308),1.,rel_tol=2e-15,abs_tol=0.)
    assert exponential_integral(0,1e308,1e308)==0
    close(analytic_pv(Stream("constant",1e308),Curve(1e308),1,1e308),.5,rel_tol=2e-15,abs_tol=0.)
    close(analytic_pv(Stream("exponential",1e308,-1e308),Curve(1e308),1),.5,rel_tol=2e-15,abs_tol=0.)
    close(analytic_pv(Stream("exponential",1,1e16),Curve(1e16),1,1),.6321205588285577,rel_tol=2e-15,abs_tol=0.)
    rejects(ValueError,exponential_integral,1e308,0,2)
    close(weighted_integral(1,1e308),1.,rel_tol=3e-15,abs_tol=0.)
    assert weighted_integral(1e308,1e308)==0.
    assert analytic_pv(Stream("linear",1e308,-1e308),Curve(0),2)==0.
    close(analytic_pv(Stream("linear",0,1e308),Curve(0),1e-308),5e-309,rel_tol=3e-15,abs_tol=0.)
    close(analytic_pv(Stream("linear",0,1e308),Curve(1e308),1),1e-308,rel_tol=3e-15,abs_tol=0.)
    assert analytic_pv(Stream("linear",709,-1),Curve(-1),710)==-710.
    close(Stream("linear",1e308,-1e308).rate(2),-1e308,rel_tol=3e-15,abs_tol=0.)
    close(Stream("exponential",1e-308,1).rate(710),2.233994766161711,rel_tol=3e-15,abs_tol=0.)
    assert Stream("exponential",0,1e308).rate(1e308)==0.
    assert Curve(-1e308,1e308).discount(2)==1.
    assert Curve(1e308).discount(0,1e308)==1.
    rejects(ValueError,Stream("exponential",1,1).rate,710)
    close(simpson(lambda t:1e308,1,2),1e308,rel_tol=3e-15,abs_tol=0.)
    assert simpson(lambda t:-5e307 if t==.5 else 1e308,1,2)==0.
    close(simpson(lambda t:1e308,1e-308,2),.9999999999999999,rel_tol=3e-15,abs_tol=0.)
    rejects(ValueError,simpson,lambda t:1.,5e-324,2)
    rejects(ValueError,simpson,lambda t:1.,1.,100002)
    rejects(TypeError,simpson,3,0.,2)
    close(numerical_pv(Stream("exponential",1e-308,1),Curve(1),710,2),7.1e-306,rel_tol=4e-15,abs_tol=0.)
    close(numerical_pv(Stream("exponential",1e-308,1e308),Curve(1e308),1e308,2),.9999999999999999,rel_tol=4e-15,abs_tol=0.)
    assert numerical_pv(Stream("constant",0),Curve(-1e308,-1e308),1e308,2)==0.
    close(discrete_pv([(710,1e-308)],Curve(-1)),2.233994766161711,rel_tol=4e-15,abs_tol=0.)
    assert discrete_pv([(710,1e308),(710,-1e308),(0,3)],Curve(-1))==3.
    assert discrete_pv([(0,1e308),(0,1e308),(0,-1e308)],Curve(0))==1e308
    assert discrete_pv([(1e308,0)],Curve(-1e308))==0.
    rejects(TypeError,discrete_pv,[],Curve(0),True)
    assert portfolio_pv([Stream("constant",x) for x in [1e308,1e308,-1e308]],[],Curve(0),1,2)["total"]==1e308
    assert portfolio_pv([Stream("constant",1e308),Stream("constant",1e308)],[(0,-1e308)],Curve(0),1,2)["total"]==1e308
    rejects(ValueError,portfolio_pv,[],[],Curve(0),-1,2)
    rejects(ValueError,portfolio_pv,[],[],Curve(0),1,3)
    assert parallel_shift_derivative([],[(0,1)],Curve(0),0,2,1e308)==0.
    close(parallel_shift_derivative([],[(0,-1.3e308),(1,8.5e307)],Curve(0),2,2,1),-8.5e307*math.sinh(1),rel_tol=4e-15,abs_tol=0.)
    close(parallel_shift_derivative(iter([]),iter([iter([1,1000])]),Curve(0),2,2,.0001),-1000.0000016666667,rel_tol=4e-11,abs_tol=0.)
    flat=Curve(0.05)
    zero=Curve(0)
    affine=Curve(0.03,0.005)
    streams=[Stream("constant",1000),Stream("linear",200,50),
             Stream("exponential",150,0.02)]
    close(analytic_pv(Stream("constant",1000),zero,4),4000)
    close(analytic_pv(Stream("linear",200,50),zero,4),1200)
    close(analytic_pv(Stream("exponential",150,0.05),flat,4),600)
    close(discrete_pv([(0,100),(2,500)],zero),600)
    close(discrete_pv([(2,500)],flat),500*math.exp(-0.1))
    for curve in (flat,zero,Curve(-0.02)):
        for stream in streams:
            close(analytic_pv(stream,curve,4),numerical_pv(stream,curve,4,512))
    for stream in streams:
        coarse=numerical_pv(stream,affine,4,128)
        fine=numerical_pv(stream,affine,4,256)
        finer=numerical_pv(stream,affine,4,512)
        assert abs(finer-fine)<abs(fine-coarse)+1e-10
    portfolio=portfolio_pv(streams,[(2,500)],flat,4,512)
    expected=sum(analytic_pv(s,flat,4) for s in streams)+500*math.exp(-0.1)
    close(portfolio["total"],expected)
    derivative=parallel_shift_derivative(streams,[(2,500)],flat,4,512)
    assert derivative<0
    h=0.0002
    plus=portfolio_pv(streams,[(2,500)],flat,4,512,h)["total"]
    minus=portfolio_pv(streams,[(2,500)],flat,4,512,-h)["total"]
    close(derivative,(plus-minus)/(2*h),rel_tol=1e-7)
    rejects(ValueError,analytic_pv,streams[0],affine,4)
    rejects(ValueError,numerical_pv,streams[0],flat,-1)
    rejects(ValueError,numerical_pv,streams[0],flat,4,3)
    rejects(ValueError,discrete_pv,[(-1,100)],flat)
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,finite,float("nan"),"value")
    report=assessment()
    check_reference(report)
    assert report["flat_absolute_reconciliation"]<1e-6
    assert report["simpson_panels"]==512 and report["parallel_shift_bump"]==.0001
    assert report["affine_refinement"]["coarse_panels"]==256
    assert report["affine_refinement"]["error_estimate_certified"] is False
    assert report["runtime_certified"] is False
    print("PASS: Section 10.9 independent checks")

if __name__=="__main__":
    run()
