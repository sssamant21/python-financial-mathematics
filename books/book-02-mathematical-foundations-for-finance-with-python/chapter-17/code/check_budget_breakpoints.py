from section_17_05 import solve_vertices,certificate
# For fixed resource 10: 5x+4y is bounded by 5B, 3B+10 and 40
# using duals (5,0), (3,1), (0,4). The displayed allocations attain the minimum.
for B,x,y in [(4.75,4.75,0),(5,5,0),(5.25,4.75,.5),
              (9.75,.25,9.5),(10,0,10),(10.25,0,10)]:
    s=solve_vertices(B,10)
    assert s['allocation']==(x,y) and s['benefit']==min(5*B,3*B+10,40)
    for obj,u,v in ((5*B,5,0),(3*B+10,3,1),(40,0,4)):
        if obj==s['benefit']:
            assert certificate(x,y,u,v,B,10,0)['certified_by_residuals']
print('six exact primal values; both adjacent dual certificates passed at each breakpoint')

# Fix B=8 instead. Dual bounds are 40, 24+R, and 4R.
for R,x,y in [(7.75,0,7.75),(8,0,8),(8.25,.25,7.75),
              (15.75,7.75,.25),(16,8,0),(16.25,8,0)]:
    s=solve_vertices(8,R)
    optimum=min(40,24+R,4*R)
    assert s['allocation']==(x,y) and s['benefit']==optimum
    for obj,u,v in ((40,5,0),(24+R,3,1),(4*R,0,4)):
        if obj==optimum:
            assert certificate(x,y,u,v,8,R,0)['certified_by_residuals']
print('resource slopes 4, 1, 0; both adjacent certificates pass at 8 and 16')

# Follow B=4+t, R=10-t. R=2B at t=2/3 and R=B at t=3.
# The three dual certificates bound the objective along this line by
# 20+5t, 22+2t, and 40-4t. Listed feasible allocations attain the least bound.
for t, allocation, dual, value in [
        (0,(4,0),(5,0),20), (1,(4,1),(3,1),24),
        (3,(0,7),(3,1),28), (4,(0,6),(0,4),24)]:
    B,R=4+t,10-t
    result=solve_vertices(B,R)
    assert result['allocation']==allocation
    assert result['benefit']==value==min(20+5*t,22+2*t,40-4*t)
    assert certificate(*allocation,*dual,B,R,0)['certified_by_residuals']
print('joint perturbation crossed both boundaries; attained values 20, 24, 28, 24')

# At B=5,R=10, x=5,y=0 forces u+2v=5; dual feasibility
# u+v>=4 and v>=0 restrict v to [0,1]. Test an interior point and
# two equal-objective impostors outside the feasible segment.
for v,expected in [(-.25,False),(0,True),(.5,True),(1,True),(1.25,False)]:
    u=5-2*v
    assert 5*u+10*v==25
    assert certificate(5,0,u,v,5,10,0)['certified_by_residuals']==expected
print('breakpoint dual segment: three certificates and two infeasible controls')

# On R=2B, (B,0) attains the upper bound 5B. Every supporting
# price pair satisfies u+2v=5, so its tangent prediction is 5*dB.
for delta in (-1.25, .75):
    budget=5+delta
    result=solve_vertices(budget,2*budget)
    assert result['allocation']==(budget,0)
    for v in (0,.5,1):
        u=5-2*v
        assert result['benefit']-25==5*delta==u*delta+v*(2*delta)
        assert certificate(budget,0,u,v,budget,2*budget,0)['certified_by_residuals']
print('both tangent directions: endpoint and interior duals predict exact benefit changes')
