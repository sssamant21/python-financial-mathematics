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
